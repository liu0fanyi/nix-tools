import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from native_application_release import Scope
from native_iroh_retirement import InstalledTransport, load_control
from application_entry_startup import runtime_file


class InstalledScope(unittest.TestCase):
    def prepare(self, name):
        temporary = tempfile.TemporaryDirectory(prefix='native-iroh-scope-')
        self.addCleanup(temporary.cleanup)
        root = Path(temporary.name)
        (root / 'units').mkdir()
        state = root / ('private/state' if name == 'nuc' else 'state')
        scope = Scope(name, ('fixture-core.service',), (state,), (), (),
                      root / 'releases', root / 'units', startup_control=root / 'control.json')
        commands = []
        policy = 'unless-stopped'

        def run(argv):
            nonlocal policy
            commands.append(argv)
            if argv[:2] == ['podman', 'inspect']:
                container = argv[-1]
                return json.dumps([{'Name': container, 'Id': 'existing-id', 'State': {'Running': container.endswith('caddy_1')},
                                    'Image': 'sha256:fixed-image', 'HostConfig': {'RestartPolicy': {'Name': policy}}}])
            if argv[:2] == ['podman', 'update']:
                policy = argv[2].split('=', 1)[1]
            return ''

        runtime = InstalledTransport(scope, root, run=run)
        runtime.original_discovery = runtime.inspect_discovery()
        return root, runtime, commands

    def test_pc_only_manages_legacy_gateway_and_core(self):
        root, runtime, commands = self.prepare('pc')
        runtime.pause()
        runtime.configure(retired=True)
        self.assertTrue(runtime.barrier.is_file())
        self.assertTrue(runtime.retired.is_file())
        self.assertEqual(sorted(p.parent.name for p in (root / 'units').glob('*/*.conf')),
                         ['fixture-core.service.d', 'tag-native-workspace.service.d'])
        runtime.configure(retired=False)
        runtime.start(retired=False)
        self.assertFalse(runtime.barrier.exists())
        self.assertFalse(runtime.retired.exists())
        self.assertEqual(list((root / 'units').glob('*/*.conf')), [])
        self.assertIn(['podman', 'update', '--restart=no', 'dufs-plus-pc_peer-discovery_1'], commands)
        self.assertIn(['podman', 'update', '--restart=unless-stopped', 'dufs-plus-pc_peer-discovery_1'], commands)
        self.assertIn(['systemctl', '--user', 'start', 'fixture-core.service', 'tag-native-workspace.service'], commands)
        self.assertFalse(any(['system', 'switch'] == command[-2:] for command in commands))

    def test_nuc_recreates_only_caddy_and_preserves_image(self):
        _, runtime, commands = self.prepare('nuc')
        control = {'compose': ['podman', 'compose', '-f', '/reviewed/tag-compose.json'],
                   'source_images': {'dufs-plus_caddy_1': 'sha256:fixed-image'}}
        with patch('native_iroh_retirement.load_control', return_value=control):
            runtime.configure(retired=True)
            runtime.configure(retired=False)
        self.assertEqual([call for call in commands if call[:2] == ['podman', 'compose']], [
            [*control['compose'], 'up', '-d', '--no-deps', '--force-recreate', 'caddy'],
            [*control['compose'], 'up', '-d', '--no-deps', '--force-recreate', 'caddy'],
        ])
        with patch('native_iroh_retirement.load_control',
                   return_value={**control, 'source_images': {'dufs-plus_caddy_1': 'sha256:other-image'}}):
            with self.assertRaisesRegex(ValueError, 'retained'):
                runtime.configure(retired=True)

    def test_nuc_uses_shared_startup_state_and_private_core_barrier(self):
        root, runtime, _ = self.prepare('nuc')
        (root / 'private').mkdir()
        lock = root / 'startup.lock'
        lock.touch(mode=0o600)
        mode = root / 'startup-mode'
        mode.touch(mode=0o600)
        mode.write_text('native\n')
        runtime.pause()
        self.assertEqual(mode.read_text(), 'transition\n')
        self.assertTrue(runtime.barrier.is_file())
        runtime.start(retired=True)
        self.assertEqual(mode.read_text(), 'native\n')
        self.assertFalse(runtime.barrier.exists())

    def test_nuc_loads_control_using_installed_readonly_gateway_contract(self):
        with patch('native_iroh_retirement.load_startup_control') as load:
            load_control(Path('/reviewed/native-nuc-control.json'))
        load.assert_called_once_with(Path('/reviewed/native-nuc-control.json'), check_runtime_file=runtime_file)
