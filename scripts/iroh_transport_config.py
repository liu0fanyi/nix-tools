"""Exact configuration transforms for retiring the old Tag peer transport."""
import ipaddress
import json
import re
import tomllib


def enable_iroh(content, endpoint, interface, *, keep_matching=False):
    config = tomllib.loads(content)
    pairing = config.get('pairing', {})
    if pairing.get('enabled') is not True:
        raise ValueError('Expected an enabled legacy pairing configuration')
    if config.get('sync', {}).get('require_signatures') is not True:
        raise ValueError('Expected an existing signed sync configuration')
    address, sep, port = endpoint.rpartition(':')
    ip = ipaddress.IPv4Address(address)
    if (not sep or not port.isascii() or not port.isdecimal() or not 0 < int(port) <= 65535
            or str(ip) != address or ip.is_unspecified or ip.is_loopback or ip.is_multicast):
        raise ValueError('An explicit LAN IPv4 endpoint and UDP port are required')
    if not re.fullmatch('[a-zA-Z0-9_.-]{1,15}', interface):
        raise ValueError('An explicit LAN interface is required')
    candidate = {'bind': endpoint, 'interface': interface, 'advertise': True}
    if 'lan_candidate' in pairing:
        existing = pairing['lan_candidate']
        if keep_matching and isinstance(existing, dict) and existing == candidate and existing['advertise'] is True:
            return content
        raise ValueError('Existing Iroh configuration differs from the reviewed cutover')
    added = '\n[pairing.lan_candidate]\n' + ''.join(
        f'{key} = {json.dumps(value)}\n' for key, value in candidate.items()
    )
    result = content.rstrip('\n') + '\n' + added
    pairing['lan_candidate'] = candidate
    if tomllib.loads(result) != config:
        raise ValueError('The node configuration would change outside the Iroh table')
    return result


def retire_pc_peer_socket(content, socket, authority):
    config = tomllib.loads(content)
    if config.get('peer_socket') != str(socket) or config.get('peer_authorities') != [authority]:
        raise ValueError('Unexpected PC peer socket or authority')
    result, changes = re.subn(r'(?m)^(peer_socket|peer_authorities)[ \t]*=.*\n?', '', content)
    if changes != 2:
        raise ValueError('Expected two single-line peer settings')
    del config['peer_socket']
    del config['peer_authorities']
    if tomllib.loads(result) != config:
        raise ValueError('The PC application would change outside the old peer socket')
    return result


def condition_dropin(barrier, retired=None):
    if not all(re.fullmatch(r'/[a-zA-Z0-9_./-]+', str(p)) for p in (barrier, retired) if p is not None):
        raise ValueError('Expected fixed service marker paths')
    conditions = f'[Unit]\nConditionPathExists=!{barrier}\n'
    if retired is not None:
        conditions += f'ConditionPathExists=!{retired}\n'
    return conditions
