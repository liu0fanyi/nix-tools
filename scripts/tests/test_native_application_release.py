import importlib.util
from pathlib import Path
import re
import tempfile
import sys
import unittest
from unittest.mock import Mock, patch

# These pure checks also run without an active service or access to user data.
sys.path.insert(0, str(Path(__file__).parents[1]))
import native_application_release as release
from native_application_release import replace_command, command_line


class BookCoverBinding(unittest.TestCase):
    def test_only_the_fixed_cover_settings_change(self):
        original = 'lan = true\n[[shared_roots]]\nid = "documents"\n'
        baseline = release.tomllib.loads(original)
        for scope, change in (
            ('pc', {'book_cover_origins': {'nuc': 'http://nuc.local:5006'}}),
            ('nuc', {'book_cover_sources': ['http://127.0.0.1:5006']}),
        ):
            content = release.book_cover_binding(original, scope)
            self.assertEqual(release.tomllib.loads(content), {**baseline, **change})
            with self.assertRaisesRegex(ValueError, 'already configured'):
                release.book_cover_binding(content, scope)


class CommandBoundary(unittest.TestCase):
    def setUp(self):
        self.old = '/nix/store/' + 'a' * 32 + '-tag-all-workspace-native-0.1.0/bin/tag-all-core'
        self.front = '/nix/store/' + 'b' * 32 + '-frontend'
        self.new = Path('/nix/store/' + 'c' * 32 + '-tag-all-workspace-native-0.1.0')
        self.new_front = Path('/nix/store/' + 'd' * 32 + '-frontend')

    def test_only_program_and_frontend_change(self):
        old = self.old + " --state-dir '/private/state' --workspace-entry-read-only true --addr 127.0.0.1:18182 --workspace-entry-frontend " + self.front
        result, previous = replace_command(old, self.new, self.new_front)
        self.assertIn("--state-dir '/private/state'", result)
        self.assertIn('--workspace-entry-read-only true --addr 127.0.0.1:18182', result)
        self.assertEqual(result.replace(str(self.new / 'bin/tag-all-core'), self.old).replace(str(self.new_front), self.front), old)
        self.assertEqual(previous, [str(Path(self.old).parent.parent), self.front])

    def test_unknown_program_and_repeated_frontend_are_rejected(self):
        with self.assertRaises(ValueError): replace_command('/bin/sh --workspace-entry-frontend ' + self.front, self.new, self.new_front)
        with self.assertRaises(ValueError): replace_command(self.old + ' --workspace-entry-frontend ' + self.front + ' --workspace-entry-frontend ' + self.front, self.new, self.new_front)

    def test_reset_is_accepted_multiple_process_commands_are_refused(self):
        self.assertEqual(command_line('[Service]\nExecStart=\nExecStart='+self.old+'\n'), self.old)
        with self.assertRaises(ValueError): command_line('ExecStart=/first\nExecStart=/second\n')


class PcReleaseBoundary(unittest.TestCase):
    def setUp(self):
        self.scope = release.Scope('pc', ('tag-all-core.service',), (), (), (),
                                   Path('/releases'), Path('/units'), release.PC_STACK)

    def test_write_actions_dispatch_to_host_and_propagate_exit_status(self):
        for action in ('--apply', '--rollback'):
            with (self.subTest(action=action),
                  patch.object(sys, 'argv', ['manager', '--scope', 'pc', action, 'candidate', '--editors-saved']),
                  patch.object(release, 'fixed_scope', return_value=self.scope),
                  patch.object(release.subprocess, 'run') as run,
                  patch.object(release.Manager, 'change') as change):
                run.return_value.returncode = 23
                self.assertEqual(release.main(), 23)
                command = run.call_args.args[0]
                self.assertEqual(command[0], '/run/current-system/sw/bin/systemd-run')
                for option in ('--user', '--wait', '--pipe', '--collect'):
                    self.assertIn(option, command)
                self.assertEqual(command[-6:], [
                    '--scope', 'pc', action, str(Path('candidate').absolute()),
                    '--editors-saved', '--host-worker',
                ])
                change.assert_not_called()

    def test_unconfirmed_action_never_reaches_host_or_transaction(self):
        with (patch.object(sys, 'argv', ['manager', '--scope', 'pc', '--apply', 'candidate']),
              patch.object(release, 'fixed_scope', return_value=self.scope),
              patch.object(release, 'run_pc_change_on_host') as dispatch,
              patch.object(release.Manager, 'change') as change,
              patch('sys.stderr')):
            with self.assertRaises(SystemExit) as error:
                release.main()
            self.assertEqual(error.exception.code, 2)
            dispatch.assert_not_called()
            change.assert_not_called()

    def test_preflight_refuses_the_old_dependency_before_checking_the_program(self):
        manager = release.Manager(self.scope, run=lambda _: 'tag-all-core.service tag-native-workspace.service\n')
        with patch.object(manager, 'live_program') as live:
            for rollback in (False, True):
                with self.assertRaisesRegex(ValueError, 'still starts the retired TLS listener'):
                    manager.check_pc_release_environment({}, rollback)
            live.assert_not_called()

    def test_preflight_checks_old_binary_on_apply_and_allows_stopped_rollback(self):
        manager = release.Manager(self.scope, run=lambda _: 'tag-all-core.service tag-native-files.service\n')
        package = Path('/nix/store/current-tag-all-workspace-native-0.1.0')
        plan = {'units': {'tag-all-core.service': {'command': str(package / 'bin/tag-all-core')}}}
        with (patch.object(manager, 'properties', return_value={'MainPID': '123'}) as properties,
              patch.object(manager, 'live_program', return_value=False) as live):
            manager.check_pc_release_environment(plan, rollback=True)
            live.assert_not_called()
            with self.assertRaisesRegex(ValueError, 'before stopping it'):
                manager.check_pc_release_environment(plan, rollback=False)
            properties.assert_called_once_with('tag-all-core.service')
            live.assert_called_once_with({'MainPID': '123'}, package)
            live.return_value = True
            manager.check_pc_release_environment(plan, rollback=False)


class ProcessingGuard(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name).resolve()
        self.state = self.root / 'state'
        self.package = self.root / 'package'
        self.marker = self.package / 'share/tag-all/native-processors'
        self.marker.parent.mkdir(parents=True)
        self.launcher = str(self.package / 'bin/tag-all-core')
        matcher = patch.object(release, 'APPLICATION_LAUNCHER', re.escape(self.launcher))
        matcher.start()
        self.addCleanup(matcher.stop)
        self.unit = 'test-core.service'
        self.connection = 'unix://' + str(self.root / 'tools.sock')
        self.run = Mock(return_value='[]')
        scope = release.Scope('fixture', (self.unit,), (self.state,), (self.connection,), (),
                              self.root / 'releases', self.root / 'units')
        self.manager = release.Manager(scope, run=self.run)
        self.core = {'ActiveState': 'active', 'MainPID': '101', 'Requires': '', 'BindsTo': ''}
        self.tool = {'ActiveState': 'inactive'}
        self.manager.properties = Mock(side_effect=lambda unit: self.core if unit == self.unit else self.tool)
        self.manager.unit_input = Mock(return_value={'command': self.launcher})
        self.manager.native_service_processes = Mock(return_value={101, 102})
        self.manager.native_processing_status = Mock(return_value=(102, True))

    def test_legacy_package_requires_its_service_even_with_an_inactive_socket_unit(self):
        self.manager.tasks_idle()
        self.run.assert_called_once_with(
            ['podman', '--remote', '--url', self.connection, 'ps', '--format', 'json']
        )
        self.manager.native_processing_status.assert_not_called()
        self.run.return_value = '[{}]'
        with self.assertRaisesRegex(ValueError, 'containers active'):
            self.manager.tasks_idle()

    def test_native_package_checks_workers_and_queue_after_legacy_unit_retirement(self):
        self.marker.write_text('nix-v1\n')
        self.manager.tasks_idle()
        self.run.assert_not_called()
        self.manager.native_service_processes.assert_called_once_with(self.core)
        self.manager.native_processing_status.assert_called_once_with([self.launcher], self.package)

    def test_busy_native_queue_and_extra_process_block_the_release(self):
        self.marker.write_text('nix-v1\n')
        self.manager.native_processing_status.return_value = (102, False)
        with self.assertRaisesRegex(ValueError, 'Native processing queue active'):
            self.manager.tasks_idle()
        self.manager.native_processing_status.return_value = (102, True)
        self.manager.native_service_processes.return_value = {101, 102, 103}
        with self.assertRaisesRegex(ValueError, 'Native processing workers active'):
            self.manager.tasks_idle()

    def test_transitional_units_check_both_processing_families(self):
        self.marker.write_text('nix-v1\n')
        for active, dependency in [('active', ''), ('failed', ''), ('inactive', 'test-tools.service')]:
            with self.subTest(active=active, dependency=dependency):
                self.tool['ActiveState'] = active
                self.core['BindsTo'] = dependency
                self.run.reset_mock()
                self.manager.native_processing_status.reset_mock()
                self.manager.tasks_idle()
                self.run.assert_called_once()
                self.manager.native_processing_status.assert_called_once()

    def test_offline_checks_persistent_queue_and_native_journal(self):
        self.marker.write_text('nix-v1\n')
        self.core.update(ActiveState='inactive', MainPID='0')
        self.manager.tasks_idle()
        self.manager.native_processing_status.assert_not_called()
        self.run.assert_not_called()
        queue = self.state / 'metadata/transcriptions/jobs'
        queue.mkdir(parents=True)
        record = queue / 'task.json'
        record.write_text('{"status": "queued"}')
        with self.assertRaisesRegex(ValueError, 'Processing queue active'):
            self.manager.tasks_idle()
        record.write_text('{"status": "done"}')
        journal = self.state / 'native-executors-v1/audio-video/publication'
        journal.mkdir(mode=0o700, parents=True)
        (journal / 'owner.json').touch()
        self.manager.tasks_idle()
        (journal / 'task.json').touch()
        with self.assertRaisesRegex(ValueError, 'journal has unfinished work'):
            self.manager.tasks_idle()

    def test_native_guard_refuses_unknown_profile_and_symlinked_journal(self):
        self.marker.write_text('nix-v2\n')
        with self.assertRaisesRegex(ValueError, 'Unknown packaged processing profile'):
            self.manager.tasks_idle()
        self.marker.write_text('nix-v1\n')
        self.state.mkdir()
        (self.state / 'native-executors-v1').symlink_to(self.root)
        with self.assertRaisesRegex(ValueError, 'Unsafe native processing journal'):
            self.manager.tasks_idle()



class SharedAdmin(unittest.TestCase):
    before = 'lan=true\n[[applications]]\nname="devices"\nroot="/apps/devices"\n[[shared_roots]]\nprefix="art"\n'

    def test_one_field_only(self):
        after = release.shared_admin_binding(self.before, 'test"account')
        self.assertEqual(release.tomllib.loads(after), dict(release.tomllib.loads(self.before),
                                                           shared_permissions_admin='test"account'))
        self.assertTrue(after.endswith(self.before))
        for text, user in [(after, "changed"), ("lan=true", "owner"), (self.before, ""),
                           (self.before, "a:b"), (self.before, "bad\nname")]:
            with self.assertRaises(ValueError):
                release.shared_admin_binding(text, user)

    def test_recheck_pinned_identity_before_switch(self):
        from tempfile import TemporaryDirectory
        from dataclasses import replace
        with TemporaryDirectory() as temp:
            root = Path(temp)
            config = root / "private/config"
            config.mkdir(mode=0o700, parents=True)
            auth = config / "basic.entries"
            pin = root / "control"
            auth.write_text("owner synthetic")
            auth.chmod(0o600)
            pin.write_text(release.json.dumps({"files": {str(auth): release.digest(auth)}}))
            pin.chmod(0o600)
            scope = release.Scope("nuc", ("tag-nuc-private-core.service",), (root / "private/state",),
                                  (), (), root, root, startup_control=pin)
            command = (f"--workspace-entry-auth-file {auth} --workspace-entry-read-only false "
                       f"--workspace-entry-config {config / 'application-entry.toml'}")
            prepared = release.owner_web_binding(self.before, scope, command)
            self.assertNotIn("synthetic", prepared)
            self.assertEqual(prepared, release.shared_admin_binding(self.before, "owner"))
            for bad_scope, cmd in [(replace(scope, name="pc"), command),
                                   (scope, command.replace("false", "true")),
                                   (scope, command.replace("private", "readonly")),
                                   (scope, command + " --workspace-entry-auth-file=/other")]:
                with self.assertRaises(ValueError):
                    release.owner_web_binding(self.before, bad_scope, cmd)
            auth.write_text("changed synthetic")
            with self.assertRaisesRegex(ValueError, "changed"):
                release.owner_web_binding(self.before, scope, command)

class LearningRegistration(unittest.TestCase):
    def test_preserves_other_settings_and_rejects_duplicate_registration(self):
        import tomllib
        from native_application_release import learning_map_binding
        before='lan=true\nauthorities=["nuc.local:5006"]\n[[applications]]\nname="quick-note"\nroot="/apps/quick-note"\n'
        after=learning_map_binding(before,Path('/apps/learning-map'))
        a,b=tomllib.loads(before),tomllib.loads(after)
        self.assertEqual(b['applications'][:-1],a['applications'])
        self.assertEqual(b['applications'][-1],{'name':'learning-map','root':'/apps/learning-map'})
        self.assertEqual(b['authorities'],a['authorities'])
        with self.assertRaises(ValueError):learning_map_binding(after,Path('/apps/learning-map'))

    def test_registration_config_is_an_owned_transaction_target_and_rolls_back(self):
        import tempfile,os
        from native_application_release import Manager,Scope,learning_map_binding
        from application_entry_transaction import ConfigurationTransaction,digest
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp);config=root/'private/config/application-entry.toml'
            config.parent.mkdir(parents=True)
            original='lan=true\n'
            config.write_text(original);config.chmod(0o600)
            source=root/'prepared.toml';source.write_text(learning_map_binding(original,root/'private/apps/learning-map'));source.chmod(0o600)
            scope=Scope('nuc',('private.service','readonly.service'),(root/'private/state',root/'readonly/state'),(),(),root/'releases',root/'units')
            manager=Manager(scope);plan={'application_registration':{'target':str(config)}}
            targets=manager.targets(plan)
            self.assertIn(config,targets);self.assertNotIn(root/'readonly/config/application-entry.toml',targets)
            transaction=ConfigurationTransaction(root/'transaction',{config})
            transaction.create({config:{'kind':'file','source':str(source),'sha256':digest(source)}})
            transaction.verify_before();transaction.install();transaction.verify_after()
            self.assertIn('learning-map',config.read_text())
            transaction.install(rollback=True);transaction.verify_before()
            self.assertEqual(config.read_text(),original);self.assertEqual(config.stat().st_mode&0o777,0o600)

class StartupRegistration(unittest.TestCase):
    def test_rebinds_only_existing_entry_and_refuses_wrong_original_hash(self):
        import json
        from native_application_release import learning_startup_binding
        target=Path('/fixed/application-entry.toml')
        original={'root':'/fixed','files':{str(target):'a'*64,'/other':'b'*64},'compose':['podman','compose']}
        after=json.loads(learning_startup_binding(json.dumps(original),target,'a'*64,'c'*64))
        expected=json.loads(json.dumps(original));expected['files'][str(target)]='c'*64
        self.assertEqual(after,expected)
        with self.assertRaises(ValueError):learning_startup_binding(json.dumps(original),target,'d'*64,'c'*64)
        with self.assertRaises(ValueError):learning_startup_binding(json.dumps(original),Path('/unknown'),'a'*64,'c'*64)
