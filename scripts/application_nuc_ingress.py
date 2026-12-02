"""Opt-in external NUC entry: transport/auth only; default renderer stays unchanged."""
import ipaddress
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'deploy/scripts'))
import render

DEDICATED_PEER_PATHS = '/tag-api/v1/peers/identity /tag-api/v1/peers/challenge /tag-api/v1/peers/requests/incoming /tag-api/v1/peers/requests/accepted /tag-api/v1/sync/*'
SHARED_WEB_PATHS = '/tag-api/v1/locations /tag-api/v1/locations/* /tag-api/v1/proxy/* /tag-api/listing /tag-api/items /tag-api/v1/inspect'
PEER_PATHS = DEDICATED_PEER_PATHS + ' ' + SHARED_WEB_PATHS
UNTRUSTED = ['Remote-User', 'Remote-Groups', 'Remote-Name', 'Remote-Email', 'X-Tag-Admin-Token', 'X-Dufs-Device-Api', 'X-Dufs-Device-Provisioning']
PEER_PROOF = ['X-Tag-Peer-Node', 'X-Tag-Peer-Time', 'X-Tag-Peer-Nonce', 'X-Tag-Peer-Signature']

RETIRED_DEVICE_PATHS = (
    '/tag-api/v1/peers/challenge',
    '/tag-api/v1/peers/requests/incoming',
    '/tag-api/v1/peers/requests/accepted',
    '/tag-api/v1/peers/outbound/incoming',
    '/tag-api/v1/peers/outbound/poll',
    '/tag-api/v1/sync/*',
    '/tag-api/v1/peer-workspace/roots',
)

def blocks(text):
    """Split outer Caddy blocks; preserve all unowned sites byte-for-byte."""
    start = 0; depth = 0; quote = None; escaped = False; comment = False
    for index, ch in enumerate(text):
        if comment:
            if ch == '\n': comment = False
            continue
        if quote:
            if escaped: escaped = False
            elif ch == '\\' and quote != '`': escaped = True
            elif ch == quote: quote = None
            continue
        if ch == '#': comment = True
        elif ch in ('"', '`'): quote = ch
        elif ch == '{': depth += 1
        elif ch == '}':
            depth -= 1
            if depth < 0: raise ValueError('Unbalanced authoritative ingress')
            if depth == 0:
                yield text[start:index+1]; start = index+1
    if depth or quote or text[start:].strip(): raise ValueError('Incomplete authoritative ingress')

def proxy(socket, *, authenticated=False, basic=False, discard_peer_proof=False):
    headers = [f'header_up -{name}' for name in UNTRUSTED if not ((authenticated and name.startswith('Remote-')) or (basic and name in ('Remote-User','Remote-Groups')))]
    if discard_peer_proof:
        headers += [f'header_up -{name}' for name in PEER_PROOF]
    if authenticated or basic: headers += ['header_up -Authorization']
    if basic: headers += ['header_up Remote-User {http.auth.user.id}', 'header_up Remote-Groups ""']
    return f'reverse_proxy {socket} {{\n' + '\n'.join(headers) + '\n}'

def separate_workspace_routes(site):
    """Route signed peer traffic first and normal workspace reads through Web login."""
    matcher = '@node_peer path ' + PEER_PATHS + '\n'
    begin = site.index(matcher)
    closing = 'respond "Not found" 404\n}\n}\n'
    end = site.index(closing, begin) + len(closing)
    handler = site[begin + len(matcher):end]
    proof = '\n'.join('header ' + name + ' *' for name in PEER_PROOF)
    signed = '@node_shared_signed {\npath ' + SHARED_WEB_PATHS + '\n' + proof + '\n}\n'
    shared_handler = handler.replace('@node_peer', '@node_shared_signed').replace('@node_source', '@shared_source')
    updated = (site[:begin] + '@node_peer path ' + DEDICATED_PEER_PATHS + '\n' + handler
               + signed + shared_handler + site[end:])
    auth = 'not path /authelia/* /device-api /device-api/* '
    web = proxy('unix//run/tag-native/private-web.sock', authenticated=True)
    if updated.count(auth + PEER_PATHS) != 1 or updated.count(web) != 1:
        raise ValueError('Unknown workspace authentication or Web upstream')
    return updated.replace(auth + PEER_PATHS, auth + DEDICATED_PEER_PATHS).replace(
        web, proxy('unix//run/tag-native/private-web.sock', authenticated=True, discard_peer_proof=True))


def candidate_ingress(original, config, *, iroh_only=False, legacy_shared_routes=False):
    if config['deployment']['profile'] != 'home-ipv6-cdn' or not config['features']['authelia'] or not config['features']['readonly']:
        raise ValueError('Complete authenticated NUC dual-workspace configuration required')
    if config['ports'] != {'lan':5006, 'readonly_origin':5008, 'main_origin':5009, 'http':80, 'https':443}:
        raise ValueError('Fixed NUC entry ports required')
    expected_domains = {'public':'nas.wttliou.top','origin':'home.wttliou.top','readonly_public':'workcdn.wttliou.top','readonly_origin':'work.wttliou.top'}
    if any(config['domains'].get(key) != value for key,value in expected_domains.items()) or config['domains'].get('aliases'):
        raise ValueError('Candidate authority templates require fixed NUC domains')
    if config['security']['container_subnet'] != '10.89.50.0/24':
        raise ValueError('Candidate readonly transport requires the fixed NUC container subnet')
    cidrs = ' '.join(str(ipaddress.ip_network(n)) for n in config['security']['lan_cidrs'])
    output=[]; seen=set(); retained=[]
    def record(name):
        if name in seen: raise ValueError("Repeated fixed NUC site")
        seen.add(name)
    for block in blocks(original):
        header=block.split('{',1)[0].strip()
        if header in ('http://:5006','http://:5008'):
            record(header); continue
        if header.startswith('https://nuc.local:5009,'):
            record('private')
            domain=config['domains'];auth=render.auth_routes(domain['public'],peer_identity_exempt=not iroh_only)
            # The application external socket requires authenticated identity even for OPTIONS.
            # Keep same-origin preflight on the web authentication chain.
            auth=auth.replace('@not_options {\n    not method OPTIONS\n', '@browser_auth {\n').replace('forward_auth @not_options', 'forward_auth @browser_auth')
            auth,errors=auth.split('handle_errors {',1)
            errors='handle_errors {'+errors
            clear='\n'.join('request_header -'+name for name in UNTRUSTED)
            body=f'''tls internal
@origin_host host {domain['origin']}
redir @origin_host https://{domain['public']}{{uri}} permanent
route {{
{clear}
@external_device path /device-api /device-api/*
handle @external_device {{
{proxy('unix//run/tag-native/private-peer.sock')}
}}
'''
            if iroh_only:
                peer_routes = f'''@retired_device path {' '.join(RETIRED_DEVICE_PATHS)}
handle @retired_device {{
header Cache-Control "private, no-store"
respond "Upgrade the connecting Tag Browser or Tag All device to Iroh." 410
}}'''
            else:
                peer_routes = f'''# These fixed mobile operations are authenticated by the native peer socket.
# No browser identity or administrative token can be forwarded through it.
@mobile_enrollment {{
method GET
path /tag-api/v1/peers/identity
}}
handle @mobile_enrollment {{
{proxy('unix//run/tag-native/private-peer.sock')}
}}
@mobile_proof {{
method POST
path /tag-api/v1/peers/challenge /tag-api/v1/peers/outbound/incoming /tag-api/v1/peers/outbound/poll
}}
handle @mobile_proof {{
{proxy('unix//run/tag-native/private-peer.sock')}
}}
@mobile_signed_read {{
method GET
header X-Tag-Peer-Node *
header X-Tag-Peer-Time *
header X-Tag-Peer-Nonce *
header X-Tag-Peer-Signature *
path /tag-api/v1/sync/changes /tag-api/listing /tag-api/items /tag-api/v1/locations/*/search /tag-api/v1/locations/*/search/capabilities /tag-api/v1/locations/*/search/session /tag-api/v1/proxy/move-jobs /tag-api/v1/proxy/move-jobs/*
}}
handle @mobile_signed_read {{
{proxy('unix//run/tag-native/private-peer.sock')}
}}
@mobile_signed_write {{
method POST
header X-Tag-Peer-Node *
header X-Tag-Peer-Time *
header X-Tag-Peer-Nonce *
header X-Tag-Peer-Signature *
path /tag-api/v1/sync/apply /tag-api/v1/proxy/text/read /tag-api/v1/proxy/text/write /tag-api/v1/proxy/delete /tag-api/v1/proxy/rename /tag-api/v1/proxy/mkdir /tag-api/v1/proxy/move /tag-api/v1/proxy/move-jobs
}}
handle @mobile_signed_write {{
{proxy('unix//run/tag-native/private-peer.sock')}
}}
@node_peer path {PEER_PATHS}
handle @node_peer {{
route {{
@node_source remote_ip {cidrs}
handle @node_source {{
{proxy('unix//run/tag-native/private-peer.sock')}
}}
respond "Not found" 404
}}
}}
'''
            body += f'''{peer_routes.rstrip()}
{auth}
handle {{
{proxy('unix//run/tag-native/private-web.sock',authenticated=True,discard_peer_proof=iroh_only)}
}}
}}
{errors}'''
            site = '\n'+header+' {\n'+body+'\n}'
            output.append(site if iroh_only or legacy_shared_routes else separate_workspace_routes(site));continue
        if ':5443' in header and header.startswith('https://'):
            record('readonly')
            output.append('\n'+header+''' {
tls internal
route {
'''+'\n'.join('request_header -'+name for name in UNTRUSTED)+'''
@not_options not method OPTIONS
basic_auth @not_options {
import "/run/secrets/caddy_lan_basic_auth"
}
'''+proxy('unix//run/tag-native/readonly-web.sock',basic=True)+'\n}\n}');continue
        retained.append(block);output.append(block)
    if seen != {'http://:5006','http://:5008','private','readonly'}: raise ValueError('Missing or repeated fixed NUC sites')
    result=''.join(output)+'\n'
    if any(x in result for x in ['uri strip_prefix /tag-api', 'header_up X-Tag-Admin-Token', 'tag-server:8081', 'dufs:5000']):
        raise ValueError('Application business routing remained in external candidate')
    private_socket_role = 'private-device-api' if iroh_only else 'private-peer'
    return result, {'caddy_lan_listeners_removed':[5006,5008], 'readonly_public_dual_protocol_retained':5008, 'readonly_application_transport_port':18182, 'private_tls_preserved':True, 'authelia_preserved':True, 'readonly_credentials_runtime_only':True, 'unowned_blocks_preserved':len(retained), 'external_socket_roles':['private-web',private_socket_role,'readonly-web']}


def candidate_profile(original):
    """Replace the fixed profile input, never merge an additive ports overlay."""
    line = '      - "${LAN_BIND_IP:-0.0.0.0}:${LAN_PUBLISH_PORT:-5006}:5006"\n'
    marker = '  readonly-gateway:\n'
    if original.count(line) != 1 or original.count(marker) != 1:
        raise ValueError('Unknown NUC transport profile')
    return original.replace(line, '').replace(marker, marker + '    extra_hosts:\n      - "host.containers.internal:host-gateway"\n')


def candidate_readonly_transport(original):
    """Retain TLS/plain TCP discrimination; HTTP is handled by authenticated Rust."""
    target = 'server caddy_http caddy:5008 check'
    if original.count(target) != 1 or 'server caddy_https caddy:5443 check' not in original:
        raise ValueError('Unknown readonly dual-protocol transport')
    return original.replace(target, 'server native_http host.containers.internal:18182 check')


def lan_pairing_ingress(original):
    """Add only outbound enrollment delivery/poll to an installed native LAN site.

    Preserve every existing byte and authentication rule. This is deliberately
    separate from the initial whole-site migration and from public mobile access.
    """
    marker = '@node_peer path ' + PEER_PATHS + '\n'
    source = '@node_source remote_ip 192.168.0.0/16 172.16.0.0/12 10.0.0.0/8 127.0.0.0/8 ::1/128'
    addition = ("# LAN-only outbound pairing; native backend verifies proof and approval.\n"
        "@lan_outbound_pairing {\n"
        "host nuc.local\nmethod POST\n"
        "remote_ip 192.168.0.0/16 172.16.0.0/12 10.0.0.0/8 127.0.0.0/8 ::1/128\n"
        "path /tag-api/v1/peers/outbound/incoming /tag-api/v1/peers/outbound/poll\n}\n"
        "handle @lan_outbound_pairing {\n" + proxy('unix//run/tag-native/private-peer.sock') + "\n}\n")
    candidates=[]
    for block in blocks(original):
        header=block.split('{',1)[0].strip()
        if header.startswith('https://nuc.local:5009,'):
            candidates.append(block)
    if len(candidates) != 1:
        raise ValueError('Exactly one installed native NUC private site required')
    block=candidates[0]
    if (block.count(marker) != 1 or block.count(source) != 1 or
            'forward_auth @browser_auth' not in block or
            'unix//run/tag-native/private-web.sock' not in block or
            '@lan_outbound_pairing' in original or
            '/tag-api/v1/peers/outbound/incoming' in block or
            '/tag-api/v1/peers/outbound/poll' in block):
        raise ValueError('Unexpected installed native NUC pairing boundary')
    changed=block.replace(marker, addition+marker, 1)
    result=original.replace(block, changed, 1)
    if result.replace(addition, '', 1) != original:
        raise ValueError('Unowned ingress bytes changed')
    return result


def update_installed_workspace_ingress(installed, original, config, *, retire=False):
    """Accept only reviewed native layouts and retain the installed enrollment policy."""
    legacy, _ = candidate_ingress(original, config, legacy_shared_routes=True)
    candidate, contract = candidate_ingress(original, config, iroh_only=retire)

    def site(text, predicate):
        matches = [block for block in blocks(text) if predicate(block.split('{', 1)[0].strip())]
        if len(matches) != 1:
            raise ValueError('Exactly one native NUC site of each type required')
        return matches[0]

    private = lambda header: header.startswith('https://nuc.local:5009,')
    readonly = lambda header: header.startswith('https://') and ':5443' in header
    if site(installed, readonly).strip() != site(legacy, readonly).strip():
        raise ValueError('Installed readonly Caddy site differs from the reviewed native layout')
    full = site(legacy, private)
    start = full.index('# These fixed mobile operations')
    end = full.index('@node_peer path', start)
    pre_mobile = full[:start] + full[end:]
    variants = (full, pre_mobile, lan_pairing_ingress(pre_mobile))
    layouts = {version.strip(): separate_workspace_routes(version).strip() for version in variants}
    current = site(installed, private)
    if current.strip() not in layouts and current.strip() not in layouts.values():
        raise ValueError('Installed NUC private ingress differs from the reviewed native layouts')
    prefix = current[:len(current) - len(current.lstrip())]
    replacement = site(candidate, private).strip() if retire else layouts.get(current.strip(), current.strip())
    return installed.replace(current, prefix + replacement, 1), contract


def retire_installed_peer_ingress(installed, original, config):
    return update_installed_workspace_ingress(installed, original, config, retire=True)
