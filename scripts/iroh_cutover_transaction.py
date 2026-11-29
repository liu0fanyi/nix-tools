"""Retire or restore an installed Tag transport while preserving the current state."""
from dataclasses import dataclass
import json
from pathlib import Path
import re
import time
import tempfile
from typing import Protocol

from application_entry_transaction import (
    ConfigurationTransaction, atomic, backup_state, create_lock, digest, exclusive,
    offline_states, private,
)


class Runtime(Protocol):
    def fingerprint(self) -> dict: ...
    def validate_binding(self, expected: dict, rollback: bool) -> None: ...
    def pause(self) -> None: ...
    def stop(self) -> None: ...
    def stopped(self) -> None: ...
    def idle(self) -> None: ...
    def configure(self, retired: bool) -> None: ...
    def start(self, retired: bool) -> None: ...
    def check(self, retired: bool) -> None: ...


@dataclass(frozen=True)
class Layout:
    release_root: Path
    databases: tuple[Path, ...]
    configurations: tuple[Path, ...]


class IrohTransaction:
    def __init__(self, layout: Layout, runtime: Runtime):
        self.layout, self.runtime = layout, runtime

    def prepare(self, candidate):
        """Stage only the reviewed files. Preparation never touches a live service."""
        if set(candidate) != set(self.layout.configurations):
            raise ValueError('Unexpected Iroh configuration scope')
        root = private(self.layout.release_root, True)
        release = Path(tempfile.mkdtemp(prefix='iroh-', dir=root))
        changes, before = {}, {}
        for index, path in enumerate(self.layout.configurations):
            before[str(path)] = digest(private(path))
            source = release / str(index)
            atomic(source, candidate[path])
            changes[path] = {'kind': 'file', 'source': str(source), 'sha256': digest(source)}
        transaction = ConfigurationTransaction(release / 'transaction', self.layout.configurations)
        transaction.create(changes)
        transaction.verify_before()
        if any(digest(private(path)) != before[str(path)] for path in self.layout.configurations):
            raise ValueError('Configuration changed during preparation')
        plan = {str(path): {'before': before[str(path)], 'after': changes[path]['sha256']}
                for path in self.layout.configurations}
        atomic(release / 'manifest.json', json.dumps({'files': plan, 'runtime': self.runtime.fingerprint()}, sort_keys=True) + '\n')
        atomic(release / 'manifest.sha256', digest(release / 'manifest.json') + '\n')
        return release

    def validate(self, release, expected_sha, rollback):
        if release.parent != self.layout.release_root or not re.fullmatch(r'iroh-[a-z0-9_]{8}', release.name):
            raise ValueError('Expected a scoped Iroh preparation')
        private(release, True)
        manifest = private(release / 'manifest.json')
        if digest(manifest) != expected_sha:
            raise ValueError('Iroh preparation digest changed')
        document = json.loads(manifest.read_text())
        plan = document['files']
        self.runtime.validate_binding(document['runtime'], rollback)
        transaction = ConfigurationTransaction(private(release / 'transaction', True), self.layout.configurations)
        journal = transaction.load()
        if set(plan) != set(journal['records']):
            raise ValueError('Prepared scope changed')
        for index, path in enumerate(self.layout.configurations):
            record, expected = journal['records'][str(path)], plan[str(path)]
            source = private(release / str(index))
            before = record['before']
            if (record['after'] != {'kind': 'file', 'source': str(source), 'sha256': expected['after']}
                    or digest(source) != expected['after']
                    or before.get('kind') != 'file' or before.get('mode') != 0o600
                    or before.get('sha256') != expected['before']
                    or not re.fullmatch(r'[0-9]+', before.get('saved', ''))
                    or digest(private(transaction.directory / 'before' / before['saved'])) != expected['before']):
                raise ValueError('Prepared configuration bytes changed')
            allowed = (expected['before'], expected['after']) if rollback else (expected['before'],)
            if digest(private(path)) not in allowed:
                raise ValueError('Live configuration has unreviewed changes')
        if not rollback and journal['phase'] not in ('prepared', 'rolled-back'):
            raise ValueError('Explicit rollback is required before another attempt')
        return transaction

    def change(self, release, expected_sha, *, rollback=False):
        root = private(self.layout.release_root, True)
        lock = root / 'update.lock'
        create_lock(lock)
        with exclusive(lock):
            transaction = self.validate(Path(release), expected_sha, rollback)
            self.runtime.idle()
            transaction.phase('pausing')
            self.runtime.pause()
            inodes = []
            try:
                self.runtime.stop()
                with offline_states(self.layout.databases, self.runtime.stopped):
                    self.runtime.idle()
                    directory = Path(release) / ('backup-' + str(time.time_ns()))
                    directory.mkdir(mode=0o700)
                    for index, db in enumerate(self.layout.databases):
                        record = backup_state(db, directory / str(index))
                        inodes.append(record['database_inode'])
                        atomic(directory / f'{index}.json', json.dumps(record) + '\n')
                    transaction.phase('installing')
                    transaction.install(rollback=rollback)
                    if rollback:
                        transaction.verify_before()
                    else:
                        transaction.verify_after()
                    self.runtime.configure(retired=not rollback)
                self.runtime.start(retired=not rollback)
                self.runtime.check(retired=not rollback)
                actual = [(db / 'core.db').stat().st_ino for db in self.layout.databases]
                if actual != inodes:
                    raise ValueError('Iroh cutover must preserve the current database inode')
            except Exception:
                if rollback:
                    self.runtime.pause()
                    self.runtime.stop()
                    transaction.phase('rollback-failed')
                    raise
                self.runtime.pause()
                self.runtime.stop()
                self.validate(Path(release), expected_sha, True)
                with offline_states(self.layout.databases, self.runtime.stopped):
                    transaction.install(rollback=True)
                    transaction.verify_before()
                    self.runtime.configure(retired=False)
                self.runtime.start(retired=False)
                self.runtime.check(retired=False)
                transaction.phase('rolled-back')
                raise
            phase = 'rolled-back' if rollback else 'retired'
            transaction.phase(phase)
            return {'phase': phase, 'state_restored_from_backup': False}
