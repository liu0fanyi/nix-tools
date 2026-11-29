"""Exercise the real backup/journal on a private SQLite state and fake service controls."""
from contextlib import closing
import sqlite3
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from application_entry_transaction import atomic, digest
from iroh_cutover_transaction import IrohTransaction, Layout


class FixtureRuntime:
    def __init__(self, db, configs):
        self.db, self.configs = db, configs
        self.paused = False
        self.running = True
        self.fail_candidate = False
        self.starts = []
        self.generation = 1

    def fingerprint(self):
        return {'generation': self.generation}

    def validate_binding(self, expected, rollback):
        if expected != self.fingerprint():
            raise ValueError('Wrong backend')

    def idle(self):
        pass

    def pause(self):
        self.paused = True

    def stop(self):
        assert self.paused
        self.running = False

    def stopped(self):
        assert self.paused and not self.running

    def configure(self, retired):
        self.stopped()
        expected = 'iroh' if retired else 'https'
        assert all(path.read_text() == expected for path in self.configs)

    def start(self, retired):
        self.paused = False
        self.running = True
        self.starts.append(retired)
        with closing(sqlite3.connect(self.db)) as connection, connection:
            connection.execute('INSERT INTO items VALUES(?)', (str(retired),))

    def check(self, retired):
        assert self.running
        if retired and self.fail_candidate:
            raise ValueError('Candidate readiness failed')


class IrohCutover(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(prefix='tag-iroh-transaction-')
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.db = self.root / 'state'
        self.db.mkdir(mode=0o700)
        self.database = self.db / 'core.db'
        with closing(sqlite3.connect(self.database)) as connection, connection:
            connection.execute('CREATE TABLE items (name TEXT)')
            connection.execute('INSERT INTO items VALUES("original")')
        self.database.chmod(0o600)
        self.inode = self.database.stat().st_ino
        atomic(self.db / 'instance.lock', '')
        atomic(self.db / 'owner-key', 'synthetic')
        self.configs = tuple(self.root / name for name in ('node', 'gateway'))
        for path in self.configs:
            atomic(path, 'https')
        self.runtime = FixtureRuntime(self.database, self.configs)
        self.transaction = IrohTransaction(Layout(self.root, (self.db,), self.configs), self.runtime)
        self.release = self.transaction.prepare(dict.fromkeys(self.configs, 'iroh'))
        self.checksum = digest(self.release / 'manifest.json')

    def change(self, rollback=False):
        return self.transaction.change(self.release, self.checksum, rollback=rollback)

    def items(self):
        self.assertEqual(self.database.stat().st_ino, self.inode)
        self.assertEqual((self.db / 'owner-key').read_text(), 'synthetic')
        with closing(sqlite3.connect(self.database)) as connection, connection:
            return [item[0] for item in connection.execute('SELECT name FROM items ORDER BY rowid')]

    def test_switch_rollback_and_reapply_same_database(self):
        self.assertEqual(self.change()['phase'], 'retired')
        self.assertEqual(self.change(rollback=True)['phase'], 'rolled-back')
        self.assertEqual(self.change()['phase'], 'retired')
        self.assertEqual(self.items(), ['original', 'True', 'False', 'True'])
        self.assertEqual(len(list(self.release.glob('backup-*/0/core.db'))), 3)

    def test_automatic_rollback_preserves_candidate_writes(self):
        self.runtime.fail_candidate = True
        with self.assertRaisesRegex(ValueError, 'readiness failed'):
            self.change()
        self.assertEqual(self.items(), ['original', 'True', 'False'])
        self.assertTrue(self.runtime.running)
        self.assertFalse(self.runtime.paused)
        self.assertTrue(all(path.read_text() == 'https' for path in self.configs))

    def test_recover_interrupted_partial_install(self):
        journal = self.transaction.validate(self.release, self.checksum, rollback=False)
        journal.phase('installing')
        self.runtime.pause()
        self.runtime.stop()
        atomic(self.configs[0], 'iroh')
        with self.assertRaises(ValueError):
            self.change()
        self.assertEqual(self.change(rollback=True)['phase'], 'rolled-back')
        self.assertEqual(self.items(), ['original', 'False'])

    def test_unknown_changes_refused_without_stopping_writers(self):
        for path in (self.configs[0], self.release / '0', self.release / 'manifest.json'):
            original = path.read_bytes()
            atomic(path, 'drift')
            with self.subTest(path=path), self.assertRaises(ValueError):
                self.change()
            self.assertTrue(self.runtime.running)
            self.assertFalse(self.runtime.paused)
            atomic(path, original)
        self.runtime.generation += 1
        with self.assertRaisesRegex(ValueError, 'Wrong backend'):
            self.change()

    def test_refuses_paths_outside_the_application_allowlist(self):
        with self.assertRaisesRegex(ValueError, 'Unexpected Iroh'):
            self.transaction.prepare({self.root / 'unrelated': 'iroh'})
        self.assertFalse((self.root / 'unrelated').exists())
