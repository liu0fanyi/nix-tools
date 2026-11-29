#!/usr/bin/env python3
"""Switch only the installed Tag transport, using the current native backend."""
import argparse
from dataclasses import replace
import hashlib
import ipaddress
import json
import os
import shlex
from pathlib import Path
import tomllib

from application_entry_retirement import nuc_preview
from application_entry_startup import runtime_file
from application_entry_transaction import atomic, digest, private
from application_entry_release import rebind_startup_control
from application_nuc_ingress import retire_installed_peer_ingress, render
from iroh_cutover_transaction import IrohTransaction, Layout
from iroh_transport_config import condition_dropin, enable_iroh, retire_pc_peer_socket
from native_application_release import Manager, fixed_scope
from native_nuc_startup import load_control as load_startup_control, lock, read_mode

GATEWAY = 'tag-native-workspace.service'
DISCOVERY = {'pc': 'dufs-plus-pc_peer-discovery_1', 'nuc': 'dufs-plus_tag-peer-discovery_1'}
CONDITION = '90-tag-iroh-retirement.conf'


def load_control(path):
    return load_startup_control(path, check_runtime_file=runtime_file)


class InstalledTransport:
    def __init__(self, scope, package, *, run=None):
        self.scope = scope
        self.manager = Manager(scope) if run is None else Manager(scope, run)
        self.run = self.manager.run
        self.package = package
        self.pc = scope.name == 'pc'
        self.root = scope.states[0].parent
        self.node = self.root / 'config/node.toml'
        self.entry = self.root / 'config/application-entry.toml'
        self.barrier = self.root / 'iroh-transition'
        self.retired = self.root / 'iroh-legacy-retired'
        self.units = (*scope.units, GATEWAY) if self.pc else scope.units
        if not self.pc:
            self.caddy = scope.startup_control.with_name('Caddyfile')
            self.startup_root = self.root.parent

    def transaction(self):
        configs = (self.node, self.entry) if self.pc else (self.node, self.caddy, self.scope.startup_control)
        return IrohTransaction(Layout(self.scope.release_root, self.scope.states, configs), self)

    def inspect_discovery(self):
        name = DISCOVERY[self.scope.name]
        result = json.loads(self.run(['podman', 'inspect', name]))
        if len(result) != 1 or result[0]['Name'].lstrip('/') != name:
            raise ValueError('Unexpected old Tag discovery container')
        item = result[0]
        policy = item['HostConfig']['RestartPolicy']['Name'] or 'no'
        if item['State']['Running'] or policy not in ('no', 'unless-stopped'):
            raise ValueError('Expected the stopped legacy Tag discovery container')
        return {'id': item['Id'], 'policy': policy}

    def fingerprint(self):
        binary = self.package / 'libexec/tag-server-workspace'
        units = {}
        for unit in self.scope.units:
            current = self.manager.unit_input(unit)
            if shlex.split(current['command'])[0] != str(self.package / 'bin/tag-all-core'):
                raise ValueError('Install the verified Iroh-capable backend first')
            guard = self.scope.unit_root / (unit + '.d') / CONDITION
            sources = [source for source in current['sources'] if source['path'] != str(guard)]
            if guard.exists() or guard.is_symlink():
                if private(guard).read_text() != condition_dropin(self.barrier):
                    raise ValueError('Existing Iroh core guard differs')
            units[unit] = {'command': current['command'], 'sources': sources}
        return {'backend': str(self.package), 'binary': digest(binary), 'discovery': self.inspect_discovery(),
                'units': units}

    def validate_binding(self, expected, rollback):
        current = self.fingerprint()
        self.original_discovery = expected['discovery']
        if rollback and current['discovery']['policy'] == 'no':
            if current['discovery']['id'] == self.original_discovery['id']:
                current['discovery'] = self.original_discovery
        if current != expected:
            raise ValueError('Prepared backend or legacy discovery container has changed')

    def ensure_guard(self):
        for unit in self.units:
            directory = self.scope.unit_root / (unit + '.d')
            directory.mkdir(mode=0o700, exist_ok=True)
            info = directory.lstat()
            if directory.resolve() != directory or info.st_uid != os.getuid() or info.st_mode & 0o022:
                raise ValueError('Unexpected user service drop-in directory')
            path = directory / CONDITION
            value = condition_dropin(self.barrier, self.retired if unit == GATEWAY else None)
            if path.exists() or path.is_symlink():
                if private(path).read_text() != value:
                    raise ValueError('Existing Iroh guard differs')
            else:
                atomic(path, value)

    def remove_guard(self):
        for unit in self.units:
            path = self.scope.unit_root / (unit + '.d') / CONDITION
            if path.exists() or path.is_symlink():
                expected = condition_dropin(self.barrier, self.retired if unit == GATEWAY else None)
                if private(path).read_text() != expected:
                    raise ValueError('Existing Iroh guard differs')
                path.unlink()
                fd = os.open(path.parent, os.O_RDONLY | os.O_DIRECTORY)
                try:
                    os.fsync(fd)
                finally:
                    os.close(fd)
        self.run(['systemctl', '--user', 'daemon-reload'])

    def set_marker(self, path, enabled):
        if path.exists() or path.is_symlink():
            if private(path).read_text() != 'managed-tag-iroh\n':
                raise ValueError('Unknown Iroh marker')
            if not enabled:
                path.unlink()
                fd = os.open(path.parent, os.O_RDONLY | os.O_DIRECTORY)
                try:
                    os.fsync(fd)
                finally:
                    os.close(fd)
        elif enabled:
            atomic(path, 'managed-tag-iroh\n')

    def mode(self, value):
        with lock(self.startup_root / 'startup.lock'):
            if read_mode(self.startup_root) not in ('native', 'transition'):
                raise ValueError('An installed native NUC is required')
            atomic(self.startup_root / 'startup-mode', value + '\n')

    def pause(self):
        self.ensure_guard()
        self.set_marker(self.barrier, True)
        if not self.pc:
            self.mode('transition')
        self.run(['systemctl', '--user', 'daemon-reload'])

    def stop(self):
        self.run(['systemctl', '--user', 'stop', *self.units])

    def stopped(self):
        for unit in self.units:
            if self.manager.properties(unit)['ActiveState'] not in {'inactive', 'failed'}:
                raise ValueError('A scoped Tag service is still running')

    def idle(self):
        self.manager.tasks_idle()
        self.inspect_discovery()

    def configure(self, retired):
        discovery = self.inspect_discovery()
        policy = 'no' if retired else self.original_discovery['policy']
        if discovery['id'] != self.original_discovery['id']:
            raise ValueError('Legacy discovery container replaced during transition')
        if discovery['policy'] != policy:
            self.run(['podman', 'update', '--restart=' + policy, DISCOVERY[self.scope.name]])
        if self.inspect_discovery() != {'id': discovery['id'], 'policy': policy}:
            raise ValueError('Legacy discovery restart policy did not settle')
        if self.pc:
            self.set_marker(self.retired, retired)
            return
        control = load_control(self.scope.startup_control)
        self.run([*control['compose'], 'up', '-d', '--no-deps', '--force-recreate', 'caddy'])
        # A one-file bind must be recreated after the file is replaced atomically.
        caddy, = json.loads(self.run(['podman', 'inspect', 'dufs-plus_caddy_1']))
        if (not caddy['State']['Running']
                or caddy['Image'].removeprefix('sha256:') != control['source_images']['dufs-plus_caddy_1'].removeprefix('sha256:')):
            raise ValueError('Expected the retained NUC Caddy image')

    def start(self, retired):
        if not self.pc:
            self.mode('native')
        if not retired:
            self.remove_guard()
        self.set_marker(self.barrier, False)
        self.run(['systemctl', '--user', 'reset-failed', *self.units])
        units = self.scope.units if not self.pc or retired else self.units
        self.run(['systemctl', '--user', 'start', *units])

    def check(self, retired):
        self.manager.ready(self.package)
        expected_policy = 'no' if retired else self.original_discovery['policy']
        if self.inspect_discovery() != {'id': self.original_discovery['id'], 'policy': expected_policy}:
            raise ValueError('Unexpected discovery state after restart')
        if self.pc:
            gateway = self.manager.properties(GATEWAY)['ActiveState']
            if gateway != ('inactive' if retired else 'active'):
                raise ValueError('PC legacy gateway state did not settle')
        if retired:
            options = tomllib.loads(private(self.node).read_text())['pairing']['lan_candidate']
            port = options['bind'].rsplit(':', 1)[1]
            live = self.run(['ss', '-H', '-l', '-n', '-u', 'sport', '=', ':' + port])
            if not any(options['bind'] in line.split() for line in live.splitlines()):
                raise ValueError('Expected the Iroh UDP listener on the reviewed address')

    def candidate(self, endpoint, interface):
        self.manager.ready(self.package)
        self.idle()
        address = ipaddress.IPv4Address(endpoint.rsplit(':', 1)[0])
        links = json.loads(self.run(['ip', '-j', 'addr', 'show', 'dev', interface]))
        if not any(info.get('local') == str(address) and info.get('scope') == 'global'
                   for link in links for info in link['addr_info']):
            raise ValueError('Proposed Iroh address does not belong to the LAN interface')
        update = {self.node: enable_iroh(private(self.node).read_text(), endpoint, interface)}
        if self.pc:
            update[self.entry] = retire_pc_peer_socket(private(self.entry).read_text(),
                self.root / 'sockets/peer.sock', 'liu-bigpc.local:5009')
            return update
        with lock(self.startup_root / 'startup.lock', shared=True):
            if read_mode(self.startup_root) != 'native':
                raise ValueError('An installed native NUC is required')
        control = load_control(self.scope.startup_control)
        base = self.caddy.parent
        installed = private(self.caddy).read_text()
        instance_path = Path(__file__).resolve().parents[1] / 'deploy/instances/home.toml'
        instance = tomllib.loads(instance_path.read_text())
        readonly = runtime_file(base / 'haproxy.readonly.cfg').read_text()
        nuc_preview(private(base / 'application-compose.json').read_text(), installed,
                    readonly, tomllib.loads(private(self.entry).read_text()),
                    private(self.scope.startup_control).read_text(), instance)
        original = render.render_caddy(instance, ('fixture', '$2a$14$preview-placeholder'))
        update[self.caddy], _ = retire_installed_peer_ingress(installed, original, instance)
        rebound = rebind_startup_control(control, {str(base / 'application-compose.json'): digest(base / 'application-compose.json'),
            str(self.caddy): hashlib.sha256(update[self.caddy].encode()).hexdigest()})
        if str(self.node) in rebound['files']:
            raise ValueError('Existing startup control unexpectedly pins the node configuration')
        update[self.scope.startup_control] = json.dumps(rebound, sort_keys=True, indent=2) + '\n'
        return update


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('scope', choices=('pc', 'nuc'))
    parser.add_argument('--package', type=Path, required=True, help='Fixed Iroh backend already running')
    actions = parser.add_mutually_exclusive_group()
    actions.add_argument('--prepare', action='store_true')
    actions.add_argument('--apply', type=Path)
    actions.add_argument('--rollback', type=Path)
    parser.add_argument('--bind')
    parser.add_argument('--interface')
    parser.add_argument('--sha256')
    parser.add_argument('--editors-saved', action='store_true')
    args = parser.parse_args()
    from application_entry_release import store_path
    scope = fixed_scope(args.scope)
    if scope.name == 'nuc':
        scope = replace(scope, units=scope.units[:1], states=scope.states[:1], connections=scope.connections[:1])
    runtime = InstalledTransport(scope, store_path(args.package))
    transaction = runtime.transaction()
    if args.apply or args.rollback:
        if not args.editors_saved or not args.sha256:
            parser.error('Saved editors and the prepared manifest digest are required')
        result = transaction.change(args.apply or args.rollback, args.sha256, rollback=bool(args.rollback))
    else:
        if not args.bind or not args.interface:
            parser.error('An explicit LAN endpoint and interface are required')
        runtime.fingerprint()
        proposed = runtime.candidate(args.bind, args.interface)
        result = {'scope': args.scope, 'configurations': [str(path) for path in proposed], 'activated': False}
        if args.prepare:
            prepared = transaction.prepare(proposed)
            result.update(prepared=str(prepared), sha256=digest(prepared / 'manifest.json'))
    print(json.dumps(result, indent=2))


if __name__ == '__main__':
    main()
