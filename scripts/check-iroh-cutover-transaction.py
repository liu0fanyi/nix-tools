#!/usr/bin/env python3
"""Exercise the real Iroh core and rollback journal in an isolated network."""
import http.client
import json
from pathlib import Path
import secrets
import socket
import subprocess
import sys
import tempfile
import time

from application_entry_transaction import atomic, digest, private
from iroh_cutover_transaction import IrohTransaction, Layout
from iroh_transport_config import enable_iroh, retire_pc_peer_socket

LAN = '192.168.56.21'
INTERFACE = 'tagtest-a'


def request(port, name=None):
    host = f'http://127.0.0.1:{port}'
    connection = http.client.HTTPConnection('127.0.0.1', port, timeout=1)
    try:
        method = 'GET' if name is None else 'POST'
        body = None if name is None else json.dumps({'name': name})
        connection.request(method, '/tag-api/tags', body=body,
                           headers={'Origin': host, 'Content-Type': 'application/json'})
        response = connection.getresponse()
        return response.status, response.read()
    finally:
        connection.close()


class ProcessFixture:
    def __init__(self, root, binary, port):
        self.root, self.binary, self.port = root, binary, port
        self.process = None
        self.admin_token = secrets.token_urlsafe(32)
        self.fail_candidate = False

    def fingerprint(self):
        return {'binary': digest(self.binary)}

    def validate_binding(self, expected, rollback):
        assert expected == self.fingerprint()

    def idle(self):
        pass

    def pause(self):
        atomic(self.root / 'paused', 'synthetic\n')

    def stop(self):
        if self.process and self.process.poll() is None:
            self.process.terminate()
            self.process.wait(timeout=10)

    def stopped(self):
        assert self.process.poll() is not None
        assert (self.root / 'paused').exists()

    def configure(self, retired):
        self.stopped()

    def start(self, retired):
        for name in ('peer.sock',):
            path = self.root / name
            if path.is_socket():
                path.unlink()
        if (self.root / 'paused').is_file():
            (self.root / 'paused').unlink()
        argv = [self.binary, '--addr', f'127.0.0.1:{self.port}', '--workspace', self.root / 'files',
                '--metadata-dir', self.root / 'state/metadata', '--database', self.root / 'state/core.db',
                '--config', self.root / 'node.toml', '--workspace-entry-config', self.root / 'entry.toml',
                '--workspace-entry-frontend', self.root / 'frontend', '--workspace-entry-dufs-socket', self.root / 'files.sock']
        with (self.root / 'server.log').open('ab') as log:
            self.process = subprocess.Popen(argv, stdout=log, stderr=log, env={'HOME': str(self.root), 'TAG_PEER_ADMIN_TOKEN': self.admin_token})

    def check(self, retired):
        deadline = time.monotonic() + 8
        while time.monotonic() < deadline:
            try:
                if request(self.port)[0] == 200:
                    break
            except OSError:
                pass
            if self.process.poll() is not None:
                raise ValueError((self.root / 'server.log').read_text()[-2600:])
            time.sleep(.05)
        else:
            raise ValueError('Expected actual HTTP readiness')
        assert (self.root / 'peer.sock').is_socket() is not retired
        if retired:
            listeners = subprocess.check_output(['ss', '-H', '-l', '-n', '-u'], text=True)
            assert self.bind in listeners
            if self.fail_candidate:
                assert request(self.port, 'written-before-failure')[0] == 201
                raise ValueError('Injected readiness failure')


def main(binary):
    links = json.loads(subprocess.check_output(['ip', '-j', 'link', 'show']))
    if {link['ifname'] for link in links} != {'lo', INTERFACE, 'tagtest-b'} or subprocess.check_output(
            ['ip', 'route', 'show', 'default']).strip():
        raise ValueError('Run in the isolated T12 network namespace')
    with tempfile.TemporaryDirectory(prefix='native-iroh-cutover-') as location, socket.socket(socket.AF_UNIX) as files:
        root = Path(location)
        for name in ('state', 'files', 'frontend', 'releases'):
            (root / name).mkdir(mode=0o700)
        files.bind(str(root / 'files.sock'))
        files.listen()
        atomic(root / 'frontend/index.html', 'synthetic workspace\n')
        atomic(root / 'state/instance.lock', '')
        old_node = '[node]\nid="t12-transport-fixture"\n[sync]\nrequire_signatures=true\npoll_interval_secs=0\n[pairing]\nenabled=true\n'
        old_entry = f'peer_socket="{root}/peer.sock"\npeer_authorities=["fixture.local:5009"]\n'
        node, entry = root / 'node.toml', root / 'entry.toml'
        atomic(node, old_node)
        atomic(entry, old_entry)
        with socket.socket() as reserve:
            reserve.bind(('127.0.0.1', 0))
            port = reserve.getsockname()[1]
        with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as reserve:
            reserve.bind((LAN, 0))
            bind = f'{LAN}:{reserve.getsockname()[1]}'
        runtime = ProcessFixture(root, binary, port)
        runtime.bind = bind
        try:
            runtime.start(False)
            runtime.check(False)
            assert request(port, 'old')[0] == 201
            database = private(root / 'state/core.db')
            inode = database.stat().st_ino
            identity = digest(root / 'state/metadata/peer-identity.pk8')
            controller = IrohTransaction(Layout(root / 'releases', (root / 'state',), (node, entry)), runtime)
            release = controller.prepare({node: enable_iroh(old_node, bind, INTERFACE),
                entry: retire_pc_peer_socket(old_entry, root / 'peer.sock', 'fixture.local:5009')})
            checksum = digest(release / 'manifest.json')
            assert controller.change(release, checksum)['phase'] == 'retired'
            assert request(port, 'current')[0] == 201
            runtime.stop()
            runtime.start(True)
            runtime.check(True)
            assert controller.change(release, checksum, rollback=True)['phase'] == 'rolled-back'
            assert b'current' in request(port)[1] and node.read_text() == old_node and entry.read_text() == old_entry
            runtime.fail_candidate = True
            try:
                controller.change(release, checksum)
            except ValueError as error:
                assert str(error) == 'Injected readiness failure'
            else:
                raise AssertionError('Expected a rollback')
            runtime.check(False)
            assert b'written-before-failure' in request(port)[1]
            assert database.stat().st_ino == inode and digest(root / 'state/metadata/peer-identity.pk8') == identity
            print('PASS real paired core: Iroh listener, old peer socket retirement, restart, rollback, recovery of new writes and identity')
        finally:
            runtime.stop()


if __name__ == '__main__':
    main(Path(sys.argv[1]).resolve(strict=True))
