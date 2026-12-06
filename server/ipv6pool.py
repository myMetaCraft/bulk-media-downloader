"""Random source addresses from this server's own IPv6 /64, for YouTube lookups and downloads.

Hetzner gives every server a free /64. With `ip -6 route add local <prefix>/64 dev lo` and
net.ipv6.ip_nonlocal_bind=1 on the host (deploy/ipv6-anyip.sh, installed by setup.sh), any address
in that range can be used as a source address without configuring it on an interface. The web server
runs with the host network, so it sees the range. Each YouTube link gets its own random address.

Nothing here is bought or rented: the range comes with the server. Set YT_IPV6_PREFIX to force a
prefix (for example 2a01:4f9:c01d:16e1::/64) or YT_IPV6_ROTATE=0 to switch it off.
"""
import ipaddress, os, random, socket, threading

_LOCK = threading.Lock()
_STATE = {'checked': False, 'network': None, 'reason': ''}
SKIP_IFACES = ('lo', 'docker', 'br-', 'veth', 'virbr', 'tun', 'tap', 'wg')


def _from_proc(path='/proc/net/if_inet6'):
    """The first global /64 on a real interface, from the kernel's address table."""
    try:
        with open(path) as f:
            rows = [line.split() for line in f]
    except OSError:
        return None
    for row in rows:
        if len(row) < 6:
            continue
        hexaddr, _idx, plen, scope, _flags, iface = row[:6]
        if scope != '00' or int(plen, 16) != 64 or iface.startswith(SKIP_IFACES):
            continue
        addr = ipaddress.IPv6Address(int(hexaddr, 16))
        if addr.is_private or addr.is_link_local or addr.is_loopback:
            continue
        return ipaddress.IPv6Network(f'{addr}/64', strict=False)
    return None


def _can_bind(address):
    """True when this process may bind the address and reach the internet from it."""
    sock = socket.socket(socket.AF_INET6, socket.SOCK_DGRAM)
    try:
        sock.bind((address, 0))
        # A UDP "connect" sends nothing; it only checks that a route exists from this source.
        sock.connect(('2001:4860:4860::8888', 53))
        return True
    except OSError:
        return False
    finally:
        sock.close()


def network():
    """The /64 in use, or None when rotation is off or not possible here. Checked once."""
    with _LOCK:
        if _STATE['checked']:
            return _STATE['network']
        _STATE['checked'] = True
        if os.environ.get('YT_IPV6_ROTATE', '1').strip() in ('0', 'false', 'no', 'off'):
            _STATE['reason'] = 'off by YT_IPV6_ROTATE'
            return None
        forced = (os.environ.get('YT_IPV6_PREFIX') or '').strip()
        try:
            net = ipaddress.IPv6Network(forced, strict=False) if forced else _from_proc()
        except ValueError:
            net = None
        if net is None:
            _STATE['reason'] = 'no global IPv6 /64 visible (is the container on the host network?)'
            return None
        probe = _pick(net)
        if not _can_bind(probe):
            _STATE['reason'] = f'cannot bind {probe} (route local {net} dev lo and ip_nonlocal_bind=1 missing?)'
            return None
        _STATE['network'] = net
        _STATE['reason'] = ''
        return net


def _pick(net):
    # Skip the low addresses so the server's own ::1 (and its neighbours) are never chosen.
    host_bits = net.max_prefixlen - net.prefixlen
    offset = random.getrandbits(host_bits) | (1 << 32)
    return str(net.network_address + (offset % (1 << host_bits)))


def pick():
    """A fresh random source address, or None (then the default address is used)."""
    net = network()
    return _pick(net) if net is not None else None


def status():
    net = network()
    return {'rotation': bool(net), 'prefix': str(net) if net else '', 'reason': _STATE['reason']}
