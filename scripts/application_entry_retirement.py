"""Review a native Iroh cutover and its prior configuration without activation."""
import hashlib
import json
from pathlib import Path
import re
import shlex
import tomllib

from application_entry_release import KEEP, ROOTS, RUNTIME, digest, rebind_startup_control
from application_nuc_ingress import RETIRED_DEVICE_PATHS, candidate_readonly_transport, render, retire_installed_peer_ingress


ROOT = Path(__file__).resolve().parents[1]
GATEWAY = 'tag-native-workspace'
PC_UNITS = {'tag-all-core.service', 'tag-native-files.service'}
PC_FILES = ROOTS['pc'] + '/sockets/files.sock'


def sha(text):
    return hashlib.sha256(text.encode()).hexdigest()


def verify_iroh_node(node):
    pairing = node.get('pairing', {})
    route = pairing.get('lan_candidate')
    if not (node.get('sync', {}).get('require_signatures') is True
            and pairing.get('enabled') is True and isinstance(route, dict)
            and isinstance(route.get('bind'), str) and route['bind']
            and isinstance(route.get('interface'), str) and route['interface']):
        raise ValueError('Signed Iroh node configuration required')


def pc_preview(before, after, package):
    previous, candidate = (set(config['services']) for config in (before, after))
    if previous != candidate | {GATEWAY} or GATEWAY in candidate:
        raise ValueError('PC candidate must retire only the legacy gateway service')
    for relation in ('Wants', 'Upholds'):
        previous, candidate = (set(config['target']['Unit'][relation]) for config in (before, after))
        if (not PC_UNITS.issubset(candidate) or GATEWAY + '.service' in candidate
                or previous != candidate | {GATEWAY + '.service'}):
            raise ValueError('PC target must retire only the legacy gateway dependency')
    legacy = dict(before['entryConfiguration'])
    if (legacy.pop('peer_socket', None) != ROOTS['pc'] + '/sockets/peer.sock'
            or legacy.pop('peer_authorities', None) != ['liu-bigpc.local:5009']
            or after['entryConfiguration'] != legacy):
        raise ValueError('Unexpected PC entry or peer socket change')
    if '--iroh-only' not in shlex.split(after['core']['Service']['ExecCondition']):
        raise ValueError('PC candidate must check the Iroh mode before starting the core')
    commands = []
    for name, config in (('before', before), ('after', after)):
        command, = config['core']['Service']['ExecStart']
        executable, *args = shlex.split(command)
        for flag, value in (('--addr', '127.0.0.1:5006'),
                            ('--state-dir', ROOTS['pc'] + '/data'),
                            ('--config', ROOTS['pc'] + '/config/node.toml'),
                            ('--workspace-entry-dufs-socket', PC_FILES),
                            ('--workspace-entry-config', ROOTS['pc'] + '/config/application-entry.toml')):
            if args.count(flag) != 1 or args[args.index(flag)+1:args.index(flag)+2] != [value]:
                raise ValueError('Unexpected PC web or state binding')
        if name == 'after' and executable != str(package / 'bin/tag-all-core'):
            raise ValueError('PC candidate does not use the verified backend')
        flag = '--workspace-entry-frontend'
        if args.count(flag) != 1 or not args[args.index(flag)+1:args.index(flag)+2]:
            raise ValueError('PC application frontend binding required')
        args[args.index(flag)+1] = '<frontend>'
        commands.append(args)
    if commands[0] != commands[1]:
        raise ValueError('Unexpected PC core argument change')
    return {'retire_service': GATEWAY + '.service', 'retire_tcp_port': 5009,
            'retire_socket': ROOTS['pc'] + '/sockets/peer.sock', 'web_port': 5006,
            'retained_units': sorted(after['target']['Unit']['Wants'])}


def nuc_preview(compose, installed, readonly, entry, control, instance):
    services = json.loads(compose)['services']
    if set(services) != KEEP or any(not re.fullmatch(r'sha256:[0-9a-f]{64}', service['image'])
                                     for service in services.values()):
        raise ValueError('Fixed four-service native NUC Compose and pinned images required')
    caddy = services['caddy']
    if ({int(port['target']) for port in caddy['ports']} != {5009}
            or {int(port['target']) for port in services['readonly-gateway']['ports']} != {5008}
            or set(caddy['depends_on']) != {'authelia'}
            or not any(mount.get('target') == '/run/tag-native'
                       and mount.get('source') == ROOTS['nuc'] + '/sockets'
                       and mount.get('read_only') is True for mount in caddy['volumes'])):
        raise ValueError('Unexpected NUC ingress ports, sockets or authentication dependency')
    if (entry.get('peer_devices') is not True
            or entry.get('peer_socket') != ROOTS['nuc'] + '/sockets/private-peer.sock'):
        raise ValueError('Private device API socket required')
    if readonly != candidate_readonly_transport((ROOT / 'deploy/haproxy.readonly.cfg').read_text()):
        raise ValueError('Installed readonly transport differs from the reviewed native layout')
    original = render.render_caddy(instance, ('fixture', '$2a$14$preview-placeholder'))
    updated, contract = retire_installed_peer_ingress(installed, original, instance)
    current = {RUNTIME + '/application-compose.json': sha(compose),
               RUNTIME + '/Caddyfile': sha(installed), RUNTIME + '/haproxy.readonly.cfg': sha(readonly)}
    control_data = json.loads(control)
    for path, checksum in current.items():
        if control_data.get('files', {}).get(path) != checksum:
            raise ValueError('NUC startup control does not bind the installed configuration')
    reviewed = {**current, RUNTIME + '/Caddyfile': sha(updated)}
    rebound = rebind_startup_control(control_data, reviewed)
    if rebound['compose'] != control_data['compose']:
        raise ValueError('Unexpected NUC Compose startup command change')
    return {'caddy_before_sha256': sha(installed), 'caddy_after_sha256': sha(updated),
            'startup_control_before_sha256': sha(control),
            'startup_control_after_sha256': sha(json.dumps(rebound, sort_keys=True, indent=2) + '\n'),
            'retired_paths': list(RETIRED_DEVICE_PATHS), 'compose_services': sorted(services),
            'retained_ingress': contract}


def preview(directory, verify_backend, immutable_output):
    hashes = {}

    def read(name):
        path = directory / name
        if path.is_symlink() or not path.is_file():
            raise ValueError('Regular reviewed input required: ' + name)
        content = path.read_bytes()
        hashes[name] = hashlib.sha256(content).hexdigest()
        return content.decode()

    backend = json.loads(read('backend.json'))
    if (set(backend) != {'package', 'backend_proof', 'tag_source'}
            or any(not isinstance(path, str) or not Path(path).is_absolute() for path in backend.values())):
        raise ValueError('Explicit absolute backend proof, package and source required')
    package = immutable_output(backend['package'])
    proof = verify_backend(backend)
    raw_evidence = Path(proof['verification']['path']).read_bytes()
    if hashlib.sha256(raw_evidence).hexdigest() != proof['verification']['sha256']:
        raise ValueError('Backend evidence changed during preview')
    evidence = json.loads(raw_evidence)
    if evidence.get('variant') != 'default+peer-iroh' or evidence.get('iroh_lan_verified') is not True:
        raise ValueError('Fixed Iroh backend evidence required')

    verify_iroh_node(tomllib.loads(read('pc-node.toml')))
    pc = pc_preview(json.loads(read('pc-before.json')), json.loads(read('pc-after.json')), package)
    verify_iroh_node(tomllib.loads(read('nuc-node.toml')))
    instance_path = ROOT / 'deploy/instances/home.toml'
    nuc = nuc_preview(read('nuc-compose.json'), read('nuc-Caddyfile'),
                      read('nuc-readonly.cfg'), tomllib.loads(read('nuc-entry.toml')), read('nuc-startup.json'),
                      tomllib.loads(instance_path.read_text()))
    controls = ['justfile', 'scripts/application_release_bundle.py', 'scripts/application_entry_retirement.py',
                'scripts/application_entry_release.py', 'scripts/application_nuc_ingress.py',
                'deploy/scripts/render.py', 'deploy/instances/home.toml', 'deploy/haproxy.readonly.cfg']
    return {'kind': 'native-bundle-retirement-preview-v1', 'backend_binary_sha256': proof['binary_sha256'],
            'backend_evidence_sha256': proof['verification']['sha256'],
            'controls_sha256': {name: digest(ROOT / name) for name in controls},
            'inputs_sha256': hashes, 'pc': pc, 'nuc': nuc, 'activated': False,
            'rollback': {'pc_service_input': hashes['pc-before.json'],
                         'nuc_caddy_input': hashes['nuc-Caddyfile'],
                         'nuc_startup_input': hashes['nuc-startup.json'],
                         'reuse_existing_data': True}}
