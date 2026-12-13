#!/usr/bin/env python3
"""Hash-bound native application updates; configuration rollback never restores data."""
from contextlib import contextmanager, closing
from dataclasses import dataclass
import argparse
import hashlib
import http.client
import json
import os
from pathlib import Path
import re
import shlex
import socket
import sqlite3
import stat
import struct
import subprocess
import sys
import time
import tomllib
import uuid

from application_entry_transaction import ConfigurationTransaction, atomic, backup_state, create_lock, digest, exclusive, offline_states, private

MANAGED = '80-tag-version.conf'
HEADER = '# Managed by tag-native-release\n'
PC_STACK = 'tag-native-stack.target'
RETIRED_PC_LISTENER = 'tag-native-workspace.service'
APPLICATION_LAUNCHER = r'/nix/store/[a-z0-9]{32}-tag-all-workspace-native-0\.1\.0/bin/tag-all-core'
PROCESSING_JOURNALS = ('archive', 'archive-comic-publication', 'audio-video/workspace',
                       'audio-video/music', 'audio-video/transcription', 'audio-video/publication')


@dataclass(frozen=True)
class Scope:
    name: str
    units: tuple
    states: tuple
    connections: tuple
    probes: tuple
    release_root: Path
    unit_root: Path
    uphold_target: str | None = None
    startup_control: Path | None = None


def learning_map_binding(content, root):
    """Append one known static application, preserving every existing setting."""
    parsed = tomllib.loads(content)
    matches = [a for a in parsed.get('applications', []) if a.get('name') == 'learning-map']
    if matches:
        raise ValueError('Learning map already registered; publish its static files directly')
    addition = "\n\n[[applications]]\nname = \"learning-map\"\nroot = " + json.dumps(str(root)) + "\n"
    result = content.rstrip() + addition
    expected = dict(parsed)
    expected['applications'] = [*parsed.get('applications', []), {'name': 'learning-map', 'root': str(root)}]
    if tomllib.loads(result) != expected:
        raise ValueError('Independent registration would change other configuration')
    return result


def workspace_ai_binding(content, token_path):
    """Add the fixed AI credential path in the TOML root, before existing tables."""
    original = tomllib.loads(content)
    if 'ai_gateway_token_file' in original:
        raise ValueError('Workspace AI already registered')
    updated = 'ai_gateway_token_file = ' + json.dumps(str(token_path)) + '\n' + content
    if tomllib.loads(updated) != {**original, 'ai_gateway_token_file': str(token_path)}:
        raise ValueError('AI registration would change unrelated configuration')
    return updated


def book_cover_binding(content, scope):
    """Install only the verified PC-to-NUC web cover route in this transaction."""
    settings = {
        'pc': ('book_cover_origins', {'nuc': 'http://nuc.local:5006'}),
        'nuc': ('book_cover_sources', ['http://127.0.0.1:5006']),
    }
    key, value = settings[scope]
    parsed = tomllib.loads(content)
    if key in parsed:
        raise ValueError('Book cover route already configured')
    literal = '{ nuc = "http://nuc.local:5006" }' if scope == 'pc' else '["http://127.0.0.1:5006"]'
    result = f'{key} = {literal}\n' + content
    if tomllib.loads(result) != {**parsed, key: value}:
        raise ValueError('Unrelated application or permission change')
    return result


def shared_admin_binding(content, username):
    """Add precisely one owner-web principal. Do not create grants or credentials."""
    current = tomllib.loads(content)
    if "shared_permissions_admin" in current:
        raise ValueError("Shared permissions administrator already registered")
    if sum(a.get("name") == "devices" for a in current.get("applications", [])) != 1:
        raise ValueError("Registered device centre required")
    if (not username or len(username.encode()) > 96 or ":" in username
            or not username.isprintable() or any(c.isspace() for c in username)):
        raise ValueError("Invalid owner web account")
    updated = "shared_permissions_admin = " + json.dumps(username, ensure_ascii=False) + "\n" + content
    if tomllib.loads(updated) != {**current, "shared_permissions_admin": username}:
        raise ValueError("Unrelated entry change")
    return updated


def owner_web_binding(content, scope, command):
    if scope.name != "nuc" or not scope.startup_control or scope.units[0] != "tag-nuc-private-core.service":
        raise ValueError("Only the NUC private service may register its administrator")
    directory = private(scope.states[0].parent / "config", True)
    auth = directory / "basic.entries"
    args = shlex.split(command)
    for flag, value in (("--workspace-entry-read-only", "false"),
                        ("--workspace-entry-config", str(directory / "application-entry.toml")),
                        ("--workspace-entry-auth-file", str(auth))):
        if args.count(flag) != 1 or args[args.index(flag)+1:args.index(flag)+2] != [value] or any(
                a.startswith(flag + "=") for a in args):
            raise ValueError("Expected writable private web entry with fixed authentication")
    if private(auth).stat().st_size > 4096:
        raise ValueError("Invalid private web entry")
    data = auth.read_bytes()
    pins = json.loads(private(scope.startup_control).read_text())["files"]
    if pins.get(str(auth)) != hashlib.sha256(data).hexdigest():
        raise ValueError("Private authentication input changed")
    fields = data.split()
    if len(fields) != 2:
        raise ValueError("Expected one existing web account")
    return shared_admin_binding(content, fields[0].decode())


def learning_startup_binding(content, target, before_sha, after_sha):
    """Rebind exactly the existing entry digest; retain every other startup input."""
    control = json.loads(content)
    files = control.get('files')
    if not isinstance(files, dict) or files.get(str(target)) != before_sha:
        raise ValueError('Startup control must pin the original application configuration')
    if not re.fullmatch('[0-9a-f]{64}', after_sha):
        raise ValueError('Expected application configuration digest required')
    files[str(target)] = after_sha
    return json.dumps(control, sort_keys=True, indent=2) + '\n'


def fixed_scope(name):
    expected = {'pc': 'liu-bigpc', 'nuc': 'nuc'}
    if name not in expected or socket.gethostname() != expected[name] or os.getuid() != 1000:
        raise ValueError('Fixed host and liou user required')
    data = Path('/home/liou/.local/share/tag-all')
    unit_root = Path('/home/liou/.config/systemd/user')
    if name == 'pc':
        root = data / 'pc-native'
        return Scope(name, ('tag-all-core.service',), (root / 'data',),
                     ('unix://' + str(root / 'tools/runtime.sock'),), ((5006, '/tag-api/tags', 200),),
                     data / 'native-version-releases', unit_root, PC_STACK)
    root = data / 'nuc-native'
    return Scope(name, ('tag-nuc-private-core.service', 'tag-nuc-readonly-core.service'),
                 tuple(root / role / 'state' for role in ('private', 'readonly')),
                 tuple('unix://' + str(root / role / 'tools/runtime.sock') for role in ('private', 'readonly')),
                 ((5006, '/', 401), (5008, '/', 401)), data / 'native-version-releases', unit_root, 'tag-native-nuc.target',
                 Path('/home/liou/.local/share/dufs-plus/runtime/home/native-nuc-control.json'))


def execute(argv):
    result = subprocess.run(argv, capture_output=True, text=True, timeout=180, check=True)
    return result.stdout


def fingerprint(directory):
    directory = Path(directory)
    result = {}
    for path in sorted(directory.rglob('*')):
        if path.is_symlink(): raise ValueError('Frontend symlink refused')
        if path.is_file(): result[str(path.relative_to(directory))] = digest(path)
        elif not path.is_dir(): raise ValueError('Frontend special file refused')
    if 'index.html' not in result: raise ValueError('Frontend index required')
    return result


def command_line(text):
    starts = [line.split('=', 1)[1] for line in text.splitlines() if line.startswith('ExecStart=') and line.split('=', 1)[1]]
    if len(starts) != 1: raise ValueError('One supported ExecStart required')
    return starts[0]


def replace_command(old, package, frontend):
    arguments = shlex.split(old)
    if not arguments or not re.fullmatch(APPLICATION_LAUNCHER, arguments[0]):
        raise ValueError('Existing native application launcher required')
    key = '--workspace-entry-frontend'
    if arguments.count(key) != 1: raise ValueError('One existing frontend argument required')
    position = arguments.index(key) + 1
    if position >= len(arguments): raise ValueError('Missing frontend argument')
    previous = arguments[position]
    if not previous.startswith('/nix/store/') or old.count(previous) != 1 or old.count(arguments[0]) != 1:
        raise ValueError('Unambiguous immutable application/frontend paths required')
    changed = old.replace(arguments[0], str(package / 'bin/tag-all-core'), 1).replace(previous, str(frontend), 1)
    actual = shlex.split(changed)
    expected = arguments[:]
    expected[0] = str(package / 'bin/tag-all-core'); expected[position] = str(frontend)
    if actual != expected: raise ValueError('Unrelated command argument changed')
    return changed, [str(Path(arguments[0]).parent.parent), previous]


def namespace_package(state, package, *, required=False):
    database=private(Path(state)/'core.db')
    with closing(sqlite3.connect(database.as_uri()+'?mode=ro',uri=True)) as db:
        exists=db.execute("SELECT 1 FROM sqlite_schema WHERE name='workspace_namespace_state'").fetchone()
        row=db.execute('SELECT version FROM workspace_namespace_state WHERE singleton=1').fetchone() if exists else None
    if row is None and not required:return
    marker=Path(package)/'share/tag-all/workspace-namespace'
    entry_marker=Path(package)/'share/tag-all/workspace-namespace-entry'
    if (row is not None and row[0]!='canonical-v2') or not marker.is_file() or marker.read_text()!='canonical-v2\n' or not entry_marker.is_file() or entry_marker.read_text()!='canonical-v2\n':
        raise ValueError('Canonical namespace program required before migration or forward recovery')


class Manager:
    def __init__(self, scope, run=execute):
        self.scope, self.run = scope, run

    def properties(self, unit):
        value = self.run(['systemctl', '--user', 'show', unit, '-p', 'LoadState', '-p', 'ActiveState', '-p', 'FragmentPath', '-p', 'DropInPaths', '-p', 'MainPID', '-p', 'ControlGroup', '-p', 'Requires', '-p', 'BindsTo'])
        return dict(line.split('=', 1) for line in value.splitlines() if '=' in line)

    def unit_input(self, unit, properties=None):
        if properties is None:
            properties = self.properties(unit)
        if properties.get('LoadState') != 'loaded': raise ValueError('Current core unit unavailable')
        paths = [Path(properties['FragmentPath']), *map(Path, shlex.split(properties.get('DropInPaths', '')))]
        for path in sorted((self.scope.unit_root / (unit + '.d')).glob('*.conf')):
            if path not in paths: paths.append(path)
        command = command_line(paths[0].read_text())
        sources = []
        for index, path in enumerate(paths):
            contents = path.read_text()
            sources.append({'path': str(path), 'sha256': digest(path)})
            if index and any(line.startswith('ExecStart=') for line in contents.splitlines()):
                if path != self.scope.unit_root / (unit + '.d') / MANAGED or not contents.startswith(HEADER):
                    raise ValueError('Unmanaged ExecStart override refused')
                private(path)
                command = command_line(contents)
        return {'command': command, 'sources': sources}

    def tasks_idle(self):
        if self.scope.connections and len(self.scope.connections) != len(self.scope.units):
            raise ValueError('Tool runtime scope does not match the core units')
        for index, (unit, state) in enumerate(zip(self.scope.units, self.scope.states, strict=True)):
            properties = self.properties(unit)
            arguments = shlex.split(self.unit_input(unit, properties)['command'])
            if not arguments or not re.fullmatch(APPLICATION_LAUNCHER, arguments[0]):
                raise ValueError('Existing native application launcher required to inspect processing')
            package = Path(arguments[0]).parent.parent
            bundled = self.bundled_processing(package)
            if self.scope.connections and (not bundled or self.legacy_tools_bound(unit, properties)):
                connection = self.scope.connections[index]
                tasks = json.loads(self.run(['podman', '--remote', '--url', connection, 'ps', '--format', 'json']))
                if not isinstance(tasks, list):
                    raise ValueError('Invalid processing container status')
                if tasks:
                    raise ValueError('Processing containers active; pause uploads and wait')
            if bundled:
                if properties['ActiveState'] == 'active':
                    core, idle = self.native_processing_status(arguments, package)
                    if not idle:
                        raise ValueError('Native processing queue active; wait before update')
                    if self.native_service_processes(properties) != {int(properties['MainPID']), core}:
                        raise ValueError('Native processing workers active; wait before update')
                elif properties['ActiveState'] not in ('inactive', 'failed') or properties['MainPID'] != '0':
                    raise ValueError('Native processing service is changing state; retry after it settles')
                self.native_journals_idle(state)
            for folder in ('music-jobs', 'transcriptions/jobs'):
                directory = state / 'metadata' / folder
                if directory.resolve() != directory:
                    raise ValueError('Task directory symlink refused')
                for path in directory.glob('*.json'):
                    if path.is_symlink() or not path.is_file():
                        raise ValueError('Unsafe task record')
                    if json.loads(path.read_text()).get('status') in ('queued', 'running'):
                        raise ValueError('Processing queue active; wait before update')

    def bundled_processing(self, package):
        marker = package / 'share/tag-all/native-processors'
        if marker.is_symlink():
            raise ValueError('Unknown packaged processing profile')
        if not marker.exists():
            return False
        if marker.read_text() != 'nix-v1\n':
            raise ValueError('Unknown packaged processing profile')
        return True

    def legacy_tools_bound(self, unit, properties):
        tool = unit.removesuffix('-core.service') + '-tools.service'
        dependencies = properties['Requires'].split() + properties['BindsTo'].split()
        return tool in dependencies or self.properties(tool)['ActiveState'] != 'inactive'

    def native_service_processes(self, properties):
        group = properties['ControlGroup']
        if not group.startswith('/') or group == '/' or '..' in Path(group).parts:
            raise ValueError('Cannot verify native processing service control group')
        directory = Path('/sys/fs/cgroup') / group.lstrip('/')
        processes = set(map(int, (directory / 'cgroup.procs').read_text().split()))
        for subgroup in directory.iterdir():
            if subgroup.is_dir():
                raise ValueError('Native processing service has an unexpected child control group')
        return processes

    def native_processing_status(self, arguments, package):
        option = '--workspace-entry-dufs-socket'
        if arguments.count(option) != 1 or arguments.index(option) == len(arguments) - 1:
            raise ValueError('Native processing control socket is missing from the service')
        path = Path(arguments[arguments.index(option) + 1] + '.directories')
        info = path.lstat()
        if (path.resolve() != path or not stat.S_ISSOCK(info.st_mode)
                or info.st_uid != os.getuid() or stat.S_IMODE(info.st_mode) != 0o600):
            raise ValueError('Unsafe native processing control socket')
        with socket.socket(socket.AF_UNIX, socket.SOCK_STREAM) as stream:
            stream.settimeout(3)
            stream.connect(str(path))
            # PrivateUsers may hide /proc/<pid>/exe from the release manager.
            # Bind the server's own executable report to its kernel socket PID.
            credentials = stream.getsockopt(socket.SOL_SOCKET, socket.SO_PEERCRED, struct.calcsize('3i'))
            pid, uid, _ = struct.unpack('3i', credentials)
            if uid != os.getuid() or pid <= 0:
                raise ValueError('Native processing control socket has an unexpected owner')
            stream.sendall(
                b'GET /tag-api/v1/workspace-directories/processing-status HTTP/1.1\r\n'
                b'Host: localhost\r\nConnection: close\r\n\r\n'
            )
            with http.client.HTTPResponse(stream) as response:
                response.begin()
                if response.status != 200:
                    raise ValueError('Native processing queue status is unavailable')
                status = json.loads(response.read(1025))
        if (not isinstance(status, dict) or type(status.get('schema')) is not int or status['schema'] != 1
                or type(status.get('idle')) is not bool
                or status.get('program') != str(package / 'libexec/tag-server-workspace')):
            raise ValueError('Cannot verify the current native processing program or queue')
        return pid, status['idle']

    def native_journals_idle(self, state):
        for name in PROCESSING_JOURNALS:
            directory = state / 'native-executors-v1' / name
            if directory.resolve() != directory:
                raise ValueError('Unsafe native processing journal directory')
            if directory.exists() and any(path.name not in ('lock', 'owner.json') or path.is_symlink()
                                          or not path.is_file() for path in private(directory, True).iterdir()):
                raise ValueError('Native processing journal has unfinished work; wait before update')

    def live_program(self, properties, package):
        # The entry adapter intentionally remains MainPID while its child runs
        # the Rust API. Verify the real binary among this unit's descendants.
        pending = [int(properties['MainPID'])]; seen = set()
        expected = package / 'libexec/tag-server-workspace'
        group = properties.get('ControlGroup', '')
        if not group: return False
        while pending and len(seen) < 128:
            pid = pending.pop()
            if pid <= 0 or pid in seen: continue
            seen.add(pid); process = Path('/proc') / str(pid)
            try:
                if process.stat().st_uid != os.getuid(): continue
                groups = [row.split(':', 2)[2] for row in (process / 'cgroup').read_text().splitlines()]
                if not any(value == group or value.startswith(group + '/') for value in groups): continue
                if (process / 'exe').resolve() == expected: return True
                pending.extend(map(int, (process / 'task' / str(pid) / 'children').read_text().split()))
            except (OSError, ValueError): continue
        return False

    def ready(self, package=None):
        deadline = time.monotonic() + 30
        while time.monotonic() < deadline:
            try:
                for unit in self.scope.units:
                    properties = self.properties(unit)
                    if properties['ActiveState'] != 'active': raise ValueError('Core not active')
                    if package and self.bundled_processing(package):
                        arguments = shlex.split(self.unit_input(unit, properties)['command'])
                        core, _ = self.native_processing_status(arguments, package)
                        if core not in self.native_service_processes(properties):
                            raise ValueError('Native processing control socket is outside the core unit')
                    elif package and not self.live_program(properties, package):
                        raise ValueError('Expected application binary is not running in the core unit')
                for port, path, expected in self.scope.probes:
                    connection = http.client.HTTPConnection('127.0.0.1', port, timeout=2)
                    try:
                        connection.request('GET', path)
                        response = connection.getresponse()
                        if response.status != expected: raise ValueError('Application readiness/authentication mismatch')
                        if expected == 401 and 'Basic' not in (response.getheader('WWW-Authenticate') or ''):
                            raise ValueError('Basic authentication challenge missing')
                        response.read()
                    finally: connection.close()
                return
            except (OSError, ValueError, KeyError, http.client.HTTPException): time.sleep(.2)
        raise ValueError('Native application did not become ready')

    def uphold_path(self):
        runtime = Path('/run/user/' + str(os.getuid()) + '/systemd/user.control')
        return runtime / self.scope.uphold_target

    def uphold_binding(self):
        if not self.scope.uphold_target: return None
        props = self.run(['systemctl', '--user', 'show', self.scope.uphold_target,
                          '-p', 'ActiveState', '-p', 'Upholds', '-p', 'FragmentPath', '-p', 'DropInPaths'])
        values = dict(line.split('=', 1) for line in props.splitlines() if '=' in line)
        if values['ActiveState'] != 'active': raise ValueError('Existing uphold target must be active')
        paths = [Path(values['FragmentPath']), *map(Path, shlex.split(values.get('DropInPaths', '')))]
        owned = self.uphold_path()
        sources = {str(path): digest(path) for path in paths if path != owned}
        return {'target': self.scope.uphold_target, 'fragment': values['FragmentPath'], 'sources': sources,
                'units': sorted(values.get('Upholds', '').split())}

    @contextmanager
    def suspend_upholding(self, plan, *, restore_on_error=True):
        expected = plan.get('upholding')
        if not self.scope.uphold_target:
            if expected is not None: raise ValueError('Unexpected uphold target')
            yield
            return
        if not expected or expected['target'] != self.scope.uphold_target:
            raise ValueError('Prepared uphold target binding required')
        path = self.uphold_path()
        retained = sorted(set(expected['units']) - set(self.scope.units))
        fragment = Path(expected['fragment'])
        if any(digest(Path(source)) != sha for source, sha in expected['sources'].items()):
            raise ValueError('Original uphold sources drifted')
        lines = fragment.read_text().splitlines(keepends=True)
        content = HEADER + ''.join(('Upholds=' + ' '.join(sorted(set(line.split('=', 1)[1].split()) - set(self.scope.units))) + '\n')
                                  if line.startswith('Upholds=') else line for line in lines)
        current = self.uphold_binding()
        original_sources = dict(expected['sources'])
        if current['fragment'] == str(path): original_sources.pop(str(fragment))
        elif current['fragment'] != str(fragment): raise ValueError('Unknown uphold unit override')
        if current['sources'] != original_sources or current['units'] not in (expected['units'], retained):
            raise ValueError('Uphold target drifted')
        if path.exists() or path.is_symlink():
            if private(path).read_text() != content: raise ValueError('Unknown uphold inhibition refused')
        else:
            if current['units'] != expected['units']: raise ValueError('Unowned uphold inhibition refused')
            if not path.parent.exists(): path.parent.mkdir(parents=True, mode=0o700)
            private(path.parent, True)
            atomic(path, content)
        self.run(['systemctl', '--user', 'daemon-reload'])
        finished = False
        try:
            if self.uphold_binding()['units'] != retained: raise ValueError('Core uphold inhibition failed')
            yield
            finished = True
        finally:
            if private(path).read_text() != content: raise ValueError('Uphold inhibition changed')
            if restore_on_error or finished:
                path.unlink()
                self.run(['systemctl', '--user', 'daemon-reload'])
                if self.uphold_binding() != expected: raise ValueError('Original upholding did not recover')

    def stopped(self):
        if any(self.properties(unit)['ActiveState'] not in ('inactive', 'failed') for unit in self.scope.units):
            raise ValueError('All scoped core writers must be stopped')

    def check_pc_release_environment(self, plan, rollback):
        dependencies = self.run(['systemctl', '--user', 'show', PC_STACK,
                                 '-p', 'Wants', '-p', 'Upholds', '--value'])
        if RETIRED_PC_LISTENER in dependencies.split():
            raise ValueError(
                'The PC stack still starts the retired TLS listener. '
                'Apply the updated PC configuration with rerun before changing the release.'
            )
        if not rollback:
            for unit in self.scope.units:
                launcher = Path(shlex.split(plan['units'][unit]['command'])[0])
                package = launcher.parent.parent
                properties = self.properties(unit)
                if self.bundled_processing(package):
                    arguments = shlex.split(plan['units'][unit]['command'])
                    core, _ = self.native_processing_status(arguments, package)
                    verified = core in self.native_service_processes(properties)
                else:
                    verified = self.live_program(properties, package)
                if not verified:
                    raise ValueError('Cannot verify the current PC core executable before stopping it')

    def namespace_commands(self, commands):
        for unit,state in zip(self.scope.units,self.scope.states):
            executable=Path(shlex.split(commands[unit])[0])
            if executable.name!='tag-all-core' or executable.parent.name!='bin':raise ValueError('Unexpected native command')
            namespace_package(state,executable.parent.parent)

    def plan(self, package, frontend, register_learning_map=False, register_workspace_ai=False, register_book_cover=False, register_shared_admin=False):
        package, frontend = Path(package), Path(frontend)
        for path in (package, frontend):
            if not re.fullmatch(r'/nix/store/[a-z0-9]{32}-[^/]+', str(path)) or not path.is_dir():
                raise ValueError('Existing immutable Nix output required')
        if (package / 'share/tag-all/application-entry').read_text() != 'enabled\n': raise ValueError('Application entry package required')
        self.ready(); self.tasks_idle()
        if self.scope.uphold_target and self.uphold_path().exists(): raise ValueError('Recover interrupted update before preparing another')
        upholding = self.uphold_binding()
        inputs, commands, previous = {}, {}, []
        for unit in self.scope.units:
            inputs[unit] = self.unit_input(unit)
            commands[unit], old = replace_command(inputs[unit]['command'], package, frontend)
            previous.extend(old)
        self.namespace_commands(commands)
        pointer = self.scope.release_root / 'current.json'
        if pointer.is_symlink(): raise ValueError('Version pointer symlink refused')
        plan = {'scope': self.scope.name, 'upholding': upholding, 'units': inputs, 'commands': commands, 'package': str(package),
                'binary_sha256': digest(package / 'libexec/tag-server-workspace'), 'frontend': str(frontend),
                'frontend_sha256': fingerprint(frontend), 'previous_outputs': sorted(set(previous)),
                'pointer_before': digest(private(pointer)) if pointer.exists() else None,
                'state_policy': 'reuse-current-state-never-restore-backup'}
        if sum((register_learning_map, register_workspace_ai, register_book_cover, register_shared_admin)) > 1:
            raise ValueError("Only one registration per release")
        if register_learning_map or register_workspace_ai or register_book_cover or register_shared_admin:
            if not register_book_cover and self.scope.name != 'nuc':
                raise ValueError('Application registration is scoped to NUC')
            private_root = self.scope.states[0].parent
            config = private_root / 'config/application-entry.toml'
            root = private_root / 'apps/learning-map'
            arguments = shlex.split(inputs[self.scope.units[0]]['command'])
            flag = '--workspace-entry-config'
            if arguments.count(flag) != 1 or arguments[arguments.index(flag)+1] != str(config):
                raise ValueError('Unexpected private application config')
            config_text = private(config).read_text()
            if register_learning_map:
                if root.is_symlink() or root.resolve() != root or not root.is_dir() or not (root/'index.html').is_file():
                    raise ValueError('Stage verified learning assets in the owned native root first')
                content = learning_map_binding(config_text, root)
                extra = {'root': str(root)}
            elif register_shared_admin:
                content = owner_web_binding(config_text, self.scope, commands[self.scope.units[0]])
                extra = {'kind': 'shared-admin'}
            elif register_book_cover:
                content = book_cover_binding(config_text, self.scope.name)
                extra = {'kind': 'book-cover'}
            else:
                token = private(private_root / 'config/workspace-ai-gateway-token')
                content = workspace_ai_binding(config_text, token)
                extra = {'kind': 'workspace-ai', 'token': str(token), 'token_sha256': digest(token)}
            plan['application_registration'] = {'target': str(config), **extra,
                'before_sha256': digest(config), 'content': content,
                'sha256': hashlib.sha256(content.encode()).hexdigest()}
            if self.scope.startup_control:
                control = private(self.scope.startup_control)
                before_content = control.read_text()
                for name, sha in json.loads(before_content).get('files', {}).items():
                    pinned = Path(name)
                    if pinned.is_symlink() or not pinned.is_file() or pinned.stat().st_uid != os.getuid() or pinned.stat().st_mode & 0o022:
                        raise ValueError('Unsafe pinned startup input')
                    if digest(pinned) != sha:
                        raise ValueError('Pinned startup input already drifted')
                updated = learning_startup_binding(before_content, config, digest(config),
                                                   plan['application_registration']['sha256'])
                plan['startup_registration'] = {'target': str(control), 'before_content': before_content,
                    'before_sha256': digest(control), 'content': updated,
                    'sha256': hashlib.sha256(updated.encode()).hexdigest()}
        return plan

    def prepare(self, package, frontend, register_learning_map=False, register_workspace_ai=False, register_book_cover=False, register_shared_admin=False):
        plan = self.plan(package, frontend, register_learning_map, register_workspace_ai, register_book_cover, register_shared_admin)
        root = self.scope.release_root
        if not root.exists():
            root.mkdir(mode=0o700)
            atomic(root / 'manager-version', 'native-release-v1\n')
        private(root, True)
        if private(root / 'manager-version').read_text() != 'native-release-v1\n': raise ValueError('Unknown release manager namespace')
        plan['preparation_id'] = uuid.uuid4().hex
        encoded = json.dumps(plan, sort_keys=True, indent=2) + '\n'
        identity = hashlib.sha256(encoded.encode()).hexdigest()
        release = root / identity
        if release.exists():
            if private(release / 'manifest.json').read_text() != encoded: raise ValueError('Prepared release changed')
            return release
        release.mkdir(mode=0o700)
        atomic(release / 'manifest.json', encoded)
        if 'application_registration' in plan:
            atomic(release / 'learning-map-entry.toml', plan['application_registration']['content'])
        if 'startup_registration' in plan:
            atomic(release / 'learning-map-startup.json', plan['startup_registration']['content'])
        for unit, command in plan['commands'].items():
            atomic(release / unit, HEADER + '[Service]\nExecStart=\nExecStart=' + command + '\n')
        atomic(release / 'current.json', json.dumps({'manifest': identity, 'package': plan['package'], 'frontend': plan['frontend']}) + '\n')
        for index, output in enumerate([*plan['previous_outputs'], plan['package'], plan['frontend']]):
            self.run(['nix-store', '--add-root', str(release / ('output-' + str(index))), '--indirect', '--realise', output])
        return release

    def validate(self, release, rollback=False):
        release = Path(release)
        if release.parent != self.scope.release_root or not re.fullmatch('[0-9a-f]{64}', release.name): raise ValueError('Fixed prepared release required')
        private(self.scope.release_root, True); private(release, True)
        if private(self.scope.release_root / 'manager-version').read_text() != 'native-release-v1\n': raise ValueError('Unknown release manager namespace')
        manifest = private(release / 'manifest.json')
        if digest(manifest) != release.name: raise ValueError('Manifest changed')
        plan = json.loads(manifest.read_text())
        if plan['scope'] != self.scope.name or set(plan['units']) != set(self.scope.units) or set(plan['commands']) != set(self.scope.units): raise ValueError('Release scope changed')
        if plan['state_policy'] != 'reuse-current-state-never-restore-backup': raise ValueError('Wrong rollback policy')
        package, frontend = Path(plan['package']), Path(plan['frontend'])
        if digest(package / 'libexec/tag-server-workspace') != plan['binary_sha256'] or fingerprint(frontend) != plan['frontend_sha256']: raise ValueError('Candidate changed')
        for unit, command in plan['commands'].items():
            expected, _ = replace_command(plan['units'][unit]['command'], package, frontend)
            if command != expected: raise ValueError('Unrelated prepared command argument changed')
            if private(release / unit).read_text() != HEADER + '[Service]\nExecStart=\nExecStart=' + command + '\n': raise ValueError('Prepared unit changed')
            for source in plan['units'][unit]['sources']:
                path = Path(source['path'])
                if rollback and path == self.scope.unit_root / (unit + '.d') / MANAGED: continue
                if digest(path) != source['sha256']: raise ValueError('Existing unit drifted')
        pointer_text = json.dumps({'manifest': release.name, 'package': plan['package'], 'frontend': plan['frontend']}) + '\n'
        if private(release / 'current.json').read_text() != pointer_text: raise ValueError('Prepared version pointer changed')
        if rollback:
            for unit in self.scope.units:
                target = self.scope.unit_root / (unit + '.d') / MANAGED
                keep = lambda rows: [row for row in rows if Path(row['path']) != target]
                if keep(self.unit_input(unit)['sources']) != keep(plan['units'][unit]['sources']): raise ValueError('Unrelated unit input changed')
        else:
            if any(self.unit_input(unit) != plan['units'][unit] for unit in self.scope.units): raise ValueError('Effective service input drifted')
            pointer = self.scope.release_root / 'current.json'
            actual = digest(private(pointer)) if pointer.exists() else None
            if actual != plan['pointer_before']: raise ValueError('Current version changed')
        registration = plan.get('application_registration')
        if registration:
            expected = self.scope.states[0].parent / 'config/application-entry.toml'
            if (self.scope.name != 'nuc' and registration.get('kind') != 'book-cover') or registration['target'] != str(expected):
                raise ValueError('Unexpected application configuration target')
            source = private(release / 'learning-map-entry.toml')
            if digest(source) != registration['sha256'] or source.read_text() != registration['content']:
                raise ValueError('Prepared application registration drifted')
            allowed = (registration['before_sha256'], registration['sha256']) if rollback else (registration['before_sha256'],)
            if digest(private(expected)) not in allowed: raise ValueError('Private application configuration drifted')
            if registration.get('kind') == 'shared-admin' and not rollback:
                command = plan['commands'][self.scope.units[0]]
                if owner_web_binding(private(expected).read_text(), self.scope, command) != source.read_text():
                    raise ValueError('Prepared owner web administrator changed')
            if registration.get('kind') == 'book-cover' and not rollback:
                if book_cover_binding(private(expected).read_text(), self.scope.name) != source.read_text():
                    raise ValueError('Unrelated book cover registration change')
            if registration.get('kind') == 'workspace-ai':
                token = private(expected.parent / 'workspace-ai-gateway-token')
                if registration['token'] != str(token) or digest(token) != registration['token_sha256']:
                    raise ValueError('AI gateway credential drifted')
                if not rollback and workspace_ai_binding(private(expected).read_text(), token) != source.read_text():
                    raise ValueError('Unrelated Workspace AI registration change')

        startup = plan.get('startup_registration')
        if bool(startup) != bool(registration and self.scope.startup_control):
            raise ValueError('Prepared startup control binding required')
        if startup:
            if startup['target'] != str(self.scope.startup_control):
                raise ValueError('Unexpected startup control target')
            expected_content = learning_startup_binding(startup['before_content'], Path(registration['target']),
                registration['before_sha256'], registration['sha256'])
            if hashlib.sha256(startup['before_content'].encode()).hexdigest() != startup['before_sha256'] or expected_content != startup['content']:
                raise ValueError('Unrelated startup control change')
            source = private(release / 'learning-map-startup.json')
            if source.read_text() != expected_content or digest(source) != startup['sha256']:
                raise ValueError('Prepared startup control drifted')
            allowed = (startup['before_sha256'], startup['sha256']) if rollback else (startup['before_sha256'],)
            if digest(private(self.scope.startup_control)) not in allowed:
                raise ValueError('Startup control drifted')
        self.namespace_commands({unit:plan['units'][unit]['command'] if rollback else plan['commands'][unit] for unit in self.scope.units})
        return plan

    def targets(self, plan=None):
        targets = {self.scope.unit_root / (unit + '.d') / MANAGED for unit in self.scope.units}
        if plan and plan.get('application_registration'):
            targets.add(Path(plan['application_registration']['target']))
        if plan and plan.get('startup_registration'):
            targets.add(Path(plan['startup_registration']['target']))
        return targets | {self.scope.release_root / 'current.json'}

    def known_transaction(self, transaction, plan, release):
        journal = transaction.load()
        for name, record in journal['records'].items():
            target = Path(name)
            if plan.get('application_registration') and str(target) == plan['application_registration']['target']:
                source = release / 'learning-map-entry.toml'; before_sha = plan['application_registration']['before_sha256']
            elif plan.get('startup_registration') and str(target) == plan['startup_registration']['target']:
                source = release / 'learning-map-startup.json'; before_sha = plan['startup_registration']['before_sha256']
            elif target == self.scope.release_root / 'current.json':
                source = release / 'current.json'; before_sha = plan['pointer_before']
            else:
                unit = target.parent.name.removesuffix('.d')
                source = release / unit
                previous = [item['sha256'] for item in plan['units'][unit]['sources'] if Path(item['path']) == target]
                if len(previous) > 1: raise ValueError('Duplicate managed source')
                before_sha = previous[0] if previous else None
            expected_after = {'kind': 'file', 'source': str(source), 'sha256': digest(source)}
            if record['after'] != expected_after: raise ValueError('Transaction replacement changed')
            before = record['before']
            if before_sha is None:
                if before != {'kind': 'absent'}: raise ValueError('Unexpected original managed file')
            else:
                if before.get('kind') != 'file' or before.get('sha256') != before_sha or before.get('mode') != 0o600 or not re.fullmatch('[0-9]+', before.get('saved', '')):
                    raise ValueError('Original file binding changed')
                if digest(private(transaction.directory / 'before' / before['saved'])) != before_sha: raise ValueError('Original bytes changed')
            if target.exists() or target.is_symlink():
                if digest(private(target)) not in (before_sha, expected_after['sha256']): raise ValueError('Managed target drifted')
            elif before_sha is not None: raise ValueError('Original managed file disappeared')
        return journal

    def change(self, release, editors_saved=False, rollback=False, after_start=None, after_install=None):
        if not editors_saved: raise ValueError('Fresh saved-editor confirmation required')
        root = self.scope.release_root
        private(root, True); create_lock(root / 'update.lock')
        with exclusive(root / 'update.lock'):
            plan = self.validate(release, rollback)
            if self.scope.name == 'pc' and self.scope.uphold_target == PC_STACK:
                self.check_pc_release_environment(plan, rollback)
            release = Path(release)
            transaction = ConfigurationTransaction(release / 'transaction', self.targets(plan))
            if rollback:
                self.tasks_idle()
                phase = self.known_transaction(transaction, plan, release)['phase']
                if phase not in ('prepared', 'backed-up', 'installing', 'configuration-installed', 'activated', 'rolling-back', 'configuration-restored', 'rollback-failed'): raise ValueError('Release cannot be rolled back from this phase')
            else:
                self.ready()
                if transaction.journal.exists(): raise ValueError('Release transaction already exists; explicitly recover or roll back')
                self.tasks_idle()
                replacements = {self.scope.unit_root / (unit + '.d') / MANAGED:
                                {'kind': 'file', 'source': str(release / unit), 'sha256': digest(release / unit)} for unit in self.scope.units}
                replacements[root / 'current.json'] = {'kind': 'file', 'source': str(release / 'current.json'), 'sha256': digest(release / 'current.json')}
                if plan.get('application_registration'):
                    reg = plan['application_registration']
                    replacements[Path(reg['target'])] = {'kind': 'file', 'source': str(release / 'learning-map-entry.toml'), 'sha256': reg['sha256']}
                if plan.get('startup_registration'):
                    reg = plan['startup_registration']
                    replacements[Path(reg['target'])] = {'kind': 'file', 'source': str(release / 'learning-map-startup.json'), 'sha256': reg['sha256']}
                for target in replacements:
                    if not target.parent.exists(): target.parent.mkdir(mode=0o700)
                    if target.parent.is_symlink() or target.parent.stat().st_uid != os.getuid() or target.parent.stat().st_mode & 0o022: raise ValueError('Unsafe managed drop-in directory')
                transaction.create(replacements); transaction.verify_before()
            with self.suspend_upholding(plan):
                changed = False
                self.run(['systemctl', '--user', 'stop', *self.scope.units])
                try:
                    with offline_states(self.scope.states, self.stopped):
                        self.tasks_idle()
                        backup = release / ('rollback-backup-' + str(time.time_ns()) if rollback else 'backup')
                        backup.mkdir(mode=0o700)
                        states = [backup_state(state, backup / str(index)) for index, state in enumerate(self.scope.states)]
                        atomic(backup / 'results.json', json.dumps(states, indent=2) + '\n')
                        transaction.phase('backed-up' if not rollback else 'rolling-back')
                        changed = True
                        self.namespace_commands({unit:plan['units'][unit]['command'] if rollback else plan['commands'][unit] for unit in self.scope.units})
                        if not rollback: transaction.phase('installing')
                        transaction.install(rollback=rollback)
                        if rollback: transaction.verify_before()
                        else: transaction.verify_after()
                        if after_install: after_install()
                    self.run(['systemctl', '--user', 'daemon-reload'])
                    self.run(['systemctl', '--user', 'start', *self.scope.units])
                    self.ready(None if rollback else Path(plan['package']))
                    if after_start: after_start()
                    if any((state / 'core.db').stat().st_ino != record['database_inode'] for state, record in zip(self.scope.states, states)):
                        raise ValueError('Current database inode changed')
                    transaction.phase('rolled-back' if rollback else 'activated')
                    return {'phase': 'rolled-back' if rollback else 'activated', 'manifest': release.name, 'backup': str(backup), 'database_restored': False}
                except Exception:
                    self.run(['systemctl', '--user', 'stop', *self.scope.units])
                    self.stopped()
                    if changed:
                        if rollback: transaction.phase('rollback-failed'); raise
                        self.namespace_commands({unit:plan['units'][unit]['command'] for unit in self.scope.units})
                        transaction.install(rollback=True); transaction.verify_before()
                    self.run(['systemctl', '--user', 'daemon-reload'])
                    self.run(['systemctl', '--user', 'start', *self.scope.units])
                    self.ready(); transaction.phase('failed-old-program-restored-current-data')
                    raise


def run_pc_change_on_host(release, rollback):
    interpreter = Path(sys.executable).resolve()
    if not interpreter.is_relative_to('/nix/store'):
        interpreter = Path('/etc/profiles/per-user/liou/bin/python3')
    return subprocess.run([
        '/run/current-system/sw/bin/systemd-run', '--user', '--wait', '--pipe',
        '--collect', '--quiet', '--service-type=exec',
        '--setenv=PATH=/run/wrappers/bin:/run/current-system/sw/bin', '--',
        str(interpreter), '-B', str(Path(__file__).resolve()), '--scope', 'pc',
        '--rollback' if rollback else '--apply', str(Path(release).absolute()),
        '--editors-saved', '--host-worker',
    ]).returncode


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--scope', choices=('pc', 'nuc'), required=True)
    action = parser.add_mutually_exclusive_group()
    action.add_argument('--prepare', action='store_true'); action.add_argument('--apply'); action.add_argument('--rollback')
    parser.add_argument('--register-learning-map', action='store_true', help='Bind the staged independent learning root in the same transaction')
    parser.add_argument('--register-workspace-ai', action='store_true', help='Register the staged private inference gateway in the existing transaction')
    parser.add_argument('--register-shared-admin', action='store_true', help='Bind the existing NUC private web account to device centre permissions')
    parser.add_argument('--register-book-cover', action='store_true', help='Install the PC-to-NUC book cover Web route with the matching native application')
    parser.add_argument('--package'); parser.add_argument('--frontend'); parser.add_argument('--editors-saved', action='store_true')
    parser.add_argument('--host-worker', action='store_true', help=argparse.SUPPRESS)
    args = parser.parse_args()
    scope = fixed_scope(args.scope)
    if args.host_worker and (scope.name != 'pc' or not (args.apply or args.rollback)):
        parser.error('--host-worker is only valid for a PC release change')
    if scope.name == 'pc' and (args.apply or args.rollback):
        if not args.editors_saved:
            parser.error('Fresh saved-editor confirmation required')
        if not args.host_worker:
            return run_pc_change_on_host(args.apply or args.rollback, bool(args.rollback))
    manager = Manager(scope)
    if args.apply or args.rollback:
        result = manager.change(args.apply or args.rollback, args.editors_saved, bool(args.rollback))
    else:
        if not args.package or not args.frontend: parser.error('--package and --frontend required')
        if args.prepare:
            result = {'prepared': str(manager.prepare(args.package, args.frontend, args.register_learning_map, args.register_workspace_ai, args.register_book_cover, args.register_shared_admin)), 'activated': False}
        else:
            plan = manager.plan(args.package, args.frontend, args.register_learning_map, args.register_workspace_ai, args.register_book_cover, args.register_shared_admin)
            result = {'scope': args.scope, 'package': plan['package'], 'frontend': plan['frontend'], 'core_units': list(manager.scope.units), 'processing_idle': True, 'activated': False}
    print(json.dumps(result, indent=2))


if __name__ == '__main__': raise SystemExit(main())
