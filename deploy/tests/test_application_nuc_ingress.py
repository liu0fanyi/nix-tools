import copy
import json
from pathlib import Path
import sys
import tomllib
import unittest
ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'scripts'))
import application_nuc_ingress as entry
from application_entry_release import KEEP, REMOVED, ROOTS, RUNTIME, nuc_release_configuration
from application_entry_retirement import PC_FILES, nuc_preview, pc_preview, sha

class EntryTests(unittest.TestCase):
    def setUp(self):
        self.config = tomllib.loads((ROOT / 'deploy/instances/home.toml').read_text())
        self.original = entry.render.render_caddy(self.config, ('synthetic', '$2a$14$synthetic-test-only'))
    def test_unowned_sites_preserved_and_business_removed(self):
        extra = '\nhttps://unrelated.invalid {\nrespond `unrelated {text}` 200\n}\n'
        candidate, result = entry.candidate_ingress(self.original + extra, self.config)
        self.assertIn(extra.strip(), candidate)
        for block in entry.blocks(self.original):
            header = block.split('{',1)[0].strip()
            if header not in ('http://:5006','http://:5008') and not header.startswith('https://nuc.local:5009,') and ':5443' not in header:
                self.assertIn(block, candidate)
        self.assertEqual(result['external_socket_roles'], ['private-web','private-peer','readonly-web'])
        self.assertIn('forward_auth', candidate)
        self.assertIn('trusted_proxies', candidate)
        self.assertNotIn('uri strip_prefix /tag-api', candidate)
        self.assertNotIn('file_server', candidate)
        self.assertNotIn('$2a$', candidate)
    def test_mobile_transport_is_exact_and_keeps_administration_authenticated(self):
        candidate,_=entry.candidate_ingress(self.original,self.config)
        for name in ('@mobile_signed_read','@mobile_signed_write'):
            block=candidate.split(name+' {',1)[1].split('}',1)[0]
            for h in ('X-Tag-Peer-Node','X-Tag-Peer-Time','X-Tag-Peer-Nonce','X-Tag-Peer-Signature'):self.assertIn('header '+h+' *',block)
            self.assertNotIn('web/outbound',block)
            self.assertNotIn('invitations',block)
        self.assertIn('/tag-api/v1/peers/outbound/incoming',candidate)
        self.assertIn('/tag-api/v1/peers/outbound/poll',candidate)
        self.assertIn('private-peer.sock',candidate)
        self.assertIn('forward_auth',candidate)
        self.assertIn('header_up -X-Tag-Admin-Token',candidate)
        self.assertIn('header_up -Remote-User',candidate)

    def test_iroh_candidate_retires_peer_routes_and_retains_web_and_external_device_api(self):
        candidate, report = entry.candidate_ingress(self.original, self.config, iroh_only=True)
        legacy, _ = entry.candidate_ingress(self.original, self.config)
        private = next(block for block in entry.blocks(candidate)
                       if block.strip().startswith('https://nuc.local:5009,'))
        other = lambda text: [block for block in entry.blocks(text)
                              if not block.strip().startswith('https://nuc.local:5009,')]
        self.assertEqual(other(candidate), other(legacy))
        self.assertEqual(report['external_socket_roles'], ['private-web', 'private-device-api', 'readonly-web'])
        self.assertEqual(private.count('reverse_proxy unix//run/tag-native/private-peer.sock'), 1)
        self.assertIn('@external_device path /device-api /device-api/*', private)
        self.assertNotIn('@node_peer', private)
        self.assertNotIn('@mobile_', private)
        browser_auth = private.split('@browser_auth {', 1)[1].split('}', 1)[0]
        self.assertEqual(browser_auth.strip(), 'not path /authelia/* /device-api /device-api/*')
        self.assertIn('forward_auth @browser_auth authelia:9091', private)
        self.assertIn('respond "Upgrade the connecting Tag Browser or Tag All device to Iroh." 410', private)
        for proof in entry.PEER_PROOF:
            self.assertIn('header_up -' + proof, private)

    def test_iroh_release_configuration_keeps_web_and_removes_legacy_discovery(self):
        services = {name: {'image': 'sha256:' + 'a' * 64} for name in KEEP | REMOVED}
        services['caddy'].update(
            depends_on=['tag-server', 'authelia'],
            ports=[{'target': port} for port in (5006, 5009)],
            volumes=[{'type': 'bind', 'source': '/tmp/test' + path, 'target': path}
                     for path in ('/etc/caddy/Caddyfile', '/data/caddy', '/config/caddy',
                                  '/run/secrets/tag-peer-admin.env')])
        services['readonly-gateway']['ports'] = [{'target': 5008}]
        original = {'services': services}
        readonly = (ROOT / 'deploy/haproxy.readonly.cfg').read_text()
        node = {'pairing': {'enabled': True, 'lan_candidate': {'bind': '192.168.1.12:15443', 'interface': 'fixture'}}}
        private_entry = {'peer_devices': True, 'peer_socket': ROOTS['nuc'] + '/sockets/private-peer.sock'}
        release, contract = nuc_release_configuration(original, self.original, readonly, self.config,
                                                       iroh_node=node, private_entry=private_entry)
        previous, _ = nuc_release_configuration(original, self.original, readonly, self.config)
        self.assertEqual(set(json.loads(release['application-compose.json'])['services']), KEEP)
        self.assertEqual(release['application-compose.json'], previous['application-compose.json'])
        self.assertEqual(release['haproxy.readonly.cfg'], previous['haproxy.readonly.cfg'])
        self.assertEqual(contract['external_socket_roles'], ['private-web', 'private-device-api', 'readonly-web'])
        self.assertNotIn('@mobile_signed_write', release['Caddyfile'])
        self.assertIn('@mobile_signed_write', previous['Caddyfile'])
        self.assertEqual(set(original['services']), KEEP | REMOVED)
        compose = previous['application-compose.json']
        caddy = previous['Caddyfile']
        transport = previous['haproxy.readonly.cfg']
        control = {
            'root': ROOTS['nuc'], 'hostname': 'nuc', 'uid': 1000,
            'source_images': {f'dufs-plus_{name}_1': 'a' * 64 for name in KEEP | REMOVED},
            'files': {RUNTIME + '/Caddyfile': sha(caddy), RUNTIME + '/application-compose.json': sha(compose),
                      RUNTIME + '/haproxy.readonly.cfg': sha(transport), RUNTIME + '/compose.env': 'b' * 64},
            'compose': ['podman', 'compose', '--env-file', RUNTIME + '/compose.env',
                        '-f', RUNTIME + '/application-compose.json'],
        }
        plan = nuc_preview(compose, caddy, transport, private_entry, json.dumps(control), self.config)
        self.assertEqual(plan['caddy_after_sha256'], sha(release['Caddyfile']))
        self.assertNotEqual(plan['startup_control_before_sha256'], plan['startup_control_after_sha256'])
        control['files'][RUNTIME + '/Caddyfile'] = 'f' * 64
        with self.assertRaisesRegex(ValueError, 'does not bind'):
            nuc_preview(compose, caddy, transport, private_entry, json.dumps(control), self.config)
        for candidate, config in (({}, private_entry), (node, {}), (node, private_entry | {'peer_devices': False})):
            with self.assertRaises(ValueError):
                nuc_release_configuration(original, self.original, readonly, self.config,
                                          iroh_node=candidate, private_entry=config)

    def test_lan_pairing_patch_preserves_installed_auth_and_other_sites(self):
        # Recreate the installed pre-mobile native candidate, without credentials.
        native,_=entry.candidate_ingress(self.original,self.config,legacy_shared_routes=True)
        begin=native.index('# These fixed mobile operations')
        end=native.index('@node_peer path',begin)
        installed=native[:begin]+native[end:]
        changed=entry.lan_pairing_ingress(installed)
        begin=changed.index('# LAN-only outbound pairing;')
        end=changed.index('@node_peer path',begin)
        self.assertEqual(changed[:begin]+changed[end:],installed)
        route=changed[begin:end]
        for required in ('host nuc.local','method POST','remote_ip 192.168.',
                         '/tag-api/v1/peers/outbound/incoming /tag-api/v1/peers/outbound/poll',
                         'header_up -Remote-User','header_up -X-Tag-Admin-Token',
                         'unix//run/tag-native/private-peer.sock'):
            self.assertIn(required,route)
        self.assertNotIn('nas.wttliou.top',route)
        self.assertNotIn('private-web.sock',route)
        for invalid in (changed,native,installed.replace('forward_auth @browser_auth','forward_auth @unknown'),
                        installed.replace('@node_source remote_ip','@unknown_source remote_ip'),
                        installed+installed,installed.replace('https://nuc.local:5009,','https://wrong.local:5009,')):
            with self.assertRaises(ValueError):entry.lan_pairing_ingress(invalid)

    def test_retire_known_installed_layouts_preserves_other_sites(self):
        native, _ = entry.candidate_ingress(self.original, self.config, legacy_shared_routes=True)
        candidate, _ = entry.candidate_ingress(self.original, self.config, iroh_only=True)
        start = native.index('# These fixed mobile operations')
        end = native.index('@node_peer path', start)
        pre_mobile = native[:start] + native[end:]
        extra = 'https://extra.invalid { respond "independent" 200 }\n'
        for current in (native, pre_mobile, entry.lan_pairing_ingress(pre_mobile)):
            retired, contract = entry.retire_installed_peer_ingress(current + extra, self.original, self.config)
            self.assertEqual(retired, candidate + extra)
            fixed, _ = entry.update_installed_workspace_ingress(current + extra, self.original, self.config)
            auth = fixed.split('@browser_auth {', 1)[1].split('}', 1)[0]
            signed = fixed.split('@node_shared_signed {', 1)[1].split('}', 1)[0]
            for path in entry.SHARED_WEB_PATHS.split():
                self.assertNotIn(path, auth)
                self.assertIn(path, signed.split())
            for header in entry.PEER_PROOF:
                self.assertIn('header '+header+' *', signed)
                self.assertIn('header_up -'+header, fixed)
            self.assertEqual('@lan_outbound_pairing' in fixed, '@lan_outbound_pairing' in current)
            self.assertEqual('@mobile_signed_read' in fixed, '@mobile_signed_read' in current)
            self.assertEqual(entry.update_installed_workspace_ingress(fixed, self.original, self.config)[0], fixed)
            self.assertEqual(entry.retire_installed_peer_ingress(fixed, self.original, self.config)[0], retired)
            self.assertEqual(contract['external_socket_roles'],
                             ['private-web', 'private-device-api', 'readonly-web'])
        for current in (native.replace('authelia:9091', 'other:9091'),
                        native.replace('readonly-web.sock', 'other.sock'), native + native, candidate):
            with self.assertRaises(ValueError):
                entry.retire_installed_peer_ingress(current, self.original, self.config)

    def test_pc_preview_rejects_stale_gateway_dependencies_and_wrong_binary(self):
        root = ROOTS['pc']
        package = Path('/candidate')
        args = (f'--addr 127.0.0.1:5006 --state-dir {root}/data --config {root}/config/node.toml '
                f'--workspace-entry-dufs-socket {PC_FILES} --workspace-entry-config {root}/config/application-entry.toml '
                '--workspace-entry-frontend /frontend')
        core = 'tag-all-core.service'
        files = 'tag-native-files.service'
        gateway = 'tag-native-workspace.service'
        retained = [core, files]
        before = {'services': [core[:-8], files[:-8], gateway[:-8]],
                  'target': {'Unit': {'Wants': retained + [gateway], 'Upholds': retained + [gateway]}},
                  'entryConfiguration': {'peer_socket': root + '/sockets/peer.sock',
                                         'peer_authorities': ['liu-bigpc.local:5009']},
                  'core': {'Service': {'ExecStart': ['/previous/bin/tag-all-core ' + args]}}}
        after = {'services': [core[:-8], files[:-8]],
                 'target': {'Unit': {'Wants': retained, 'Upholds': retained}},
                 'entryConfiguration': {},
                 'core': {'Service': {'ExecStart': [str(package / 'bin/tag-all-core') + ' ' + args],
                                      'ExecCondition': '/mode-guard --iroh-only'}}}
        self.assertEqual(pc_preview(before, after, package)['retire_service'], gateway)
        stale = copy.deepcopy(after)
        stale['target']['Unit']['Upholds'] = retained + [gateway]
        with self.assertRaisesRegex(ValueError, 'legacy gateway dependency'):
            pc_preview(before, stale, package)
        with self.assertRaisesRegex(ValueError, 'verified backend'):
            pc_preview(before, after, Path('/other-package'))
        after['core']['Service']['ExecCondition'] = '/mode-guard'
        with self.assertRaisesRegex(ValueError, 'check the Iroh mode'):
            pc_preview(before, after, package)

    def test_missing_duplicate_and_already_converted_fail_closed(self):
        candidate, _ = entry.candidate_ingress(self.original, self.config)
        for text in (candidate, self.original.replace('http://:5006','http://:5106'), self.original + '\nhttp://:5006 { respond 200 }'):
            with self.subTest(text=text[-40:]), self.assertRaises(ValueError):
                entry.candidate_ingress(text, self.config)
    def test_unknown_profile_ports_or_missing_auth_rejected(self):
        for section,key,value in [('deployment','profile','vps-direct'),('ports','lan',5106),('features','authelia',False),('features','readonly',False),('domains','public','unexpected.invalid'),('security','container_subnet','10.99.0.0/24')]:
            config=copy.deepcopy(self.config);config[section][key]=value
            with self.subTest(key=key), self.assertRaises(ValueError): entry.candidate_ingress(self.original, config)
    def test_unexpected_business_reference_rejected(self):
        with self.assertRaises(ValueError): entry.candidate_ingress(self.original+'\nhttp://unrelated.invalid { reverse_proxy tag-server:8081 }', self.config)
    def test_malformed_block_rejected(self):
        for text in ('http://a {', 'http://a { respond `broken }', 'http://a { respond 200 }}'):
            with self.assertRaises(ValueError): list(entry.blocks(text))
    def test_dual_protocol_transport_preserves_tls_and_public_port(self):
        original=(ROOT/'deploy/haproxy.readonly.cfg').read_text()
        candidate=entry.candidate_readonly_transport(original)
        self.assertEqual(candidate.replace('server native_http host.containers.internal:18182 check','server caddy_http caddy:5008 check'),original)
        profile=(ROOT/'deploy/compose.home-ipv6-cdn.yaml').read_text()
        candidate=entry.candidate_profile(profile)
        self.assertNotIn('LAN_PUBLISH_PORT',candidate)
        self.assertIn('READONLY_ORIGIN_PUBLISH_PORT:-5008',candidate)
        self.assertIn('MAIN_ORIGIN_PUBLISH_PORT:-5009',candidate)
        self.assertIn('host.containers.internal:host-gateway',candidate)
        for function,text in [(entry.candidate_readonly_transport,candidate),(entry.candidate_profile,candidate)]:
            with self.assertRaises(ValueError): function(text)

if __name__ == '__main__': unittest.main()
