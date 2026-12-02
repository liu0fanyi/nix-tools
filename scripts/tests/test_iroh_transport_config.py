import sys
import tomllib
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from iroh_transport_config import enable_iroh, retire_pc_peer_socket, condition_dropin


class TransportConfig(unittest.TestCase):
    old = '[node]\nid = "pc"\n[pairing]\nenabled=true\n[sync]\nrequire_signatures = true\n'
    entry = 'peer_socket = "/run/tag/peer.sock"\npeer_authorities = ["pc.local:5009"]\n[[applications]]\nname = "book"\n'

    def test_scoped_node_delta(self):
        update = enable_iroh(self.old, '192.168.1.10:51844', 'enp0s1')
        config = tomllib.loads(update)
        self.assertEqual(config['pairing'].pop('lan_candidate'), {
            'bind': '192.168.1.10:51844', 'interface': 'enp0s1', 'advertise': True,
        })
        self.assertEqual(config, tomllib.loads(self.old))
        self.assertTrue(update.startswith(self.old))

    def test_existing_iroh_and_unsigned_nodes_refused(self):
        updated = enable_iroh(self.old, '192.168.1.10:51844', 'enp0s1')
        for invalid in (updated, self.old.replace('require_signatures = true', 'require_signatures = false')):
            with self.subTest(invalid=invalid), self.assertRaises(ValueError):
                enable_iroh(invalid, '192.168.1.10:51844', 'enp0s1')

    def test_retirement_preserves_only_the_exact_existing_signed_configuration(self):
        address = '192.168.1.10:51844'
        existing = enable_iroh(self.old, address, 'enp0s1') + '# deployed before retirement\n'
        self.assertEqual(enable_iroh(existing, address, 'enp0s1', keep_matching=True), existing)
        for invalid in (existing.replace(address, '192.168.1.12:51844'),
                        existing.replace('enp0s1', 'enp0s2'), existing.replace('advertise = true', 'advertise = 1'),
                        existing.replace('advertise = true', 'advertise = false'), existing + 'new_option = true\n',
                        existing.replace('require_signatures = true', 'require_signatures = false')):
            with self.subTest(invalid=invalid), self.assertRaises(ValueError):
                enable_iroh(invalid, address, 'enp0s1', keep_matching=True)

    def test_missing_or_non_lan_bind_refused(self):
        for endpoint in ('0.0.0.0:51844', '127.0.0.1:51844', '224.0.0.1:51844',
                         '192.168.1.10:0', '192.168.1.10:65536', '192.168.1.10:broken'):
            with self.subTest(endpoint=endpoint), self.assertRaises(ValueError):
                enable_iroh(self.old, endpoint, 'enp0s1')
        with self.assertRaises(ValueError):
            enable_iroh(self.old, '192.168.1.10:51844', 'enp0s1\n')

    def test_socket_retirement_preserves_static_application(self):
        self.assertEqual(
            retire_pc_peer_socket(self.entry, '/run/tag/peer.sock', 'pc.local:5009'),
            '[[applications]]\nname = "book"\n',
        )
        with self.assertRaises(ValueError):
            retire_pc_peer_socket(self.entry, '/run/tag/other.sock', 'pc.local:5009')
        with self.assertRaises(ValueError):
            retire_pc_peer_socket(self.entry.replace('5009"]', '5009", "other.local:5009"]'),
                                  '/run/tag/peer.sock', 'pc.local:5009')

    def test_gate_paths_cannot_add_systemd_directives(self):
        self.assertEqual(condition_dropin('/run/tag/transition', '/run/tag/retired'),
                         '[Unit]\nConditionPathExists=!/run/tag/transition\nConditionPathExists=!/run/tag/retired\n')
        with self.assertRaises(ValueError):
            condition_dropin('/run/tag/transition\nWants=other.service')
