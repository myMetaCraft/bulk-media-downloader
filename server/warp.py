"""Free Cloudflare WARP as SOCKS5 exits (anonymous, proxy mode, nothing paid).

Exits all live on the host and listen on 127.0.0.1 only, so they carry only the traffic that asks for them and
the server's own routes (SSH, every other site) are never touched:
  * the official WARP client in proxy mode (WARP_PROXY_URL, 127.0.0.1:40000), and
  * extra anonymous registrations, each its own wireproxy SOCKS port (WARP_EXITS_YOUTUBE / WARP_EXITS_INSTAGRAM,
    comma separated socks5:// URLs; deploy/warp-exits.sh creates them).
A link that a direct try could not read goes through one exit of its platform's pool before the paid proxy. When
an exit is bot-checked it is put aside, its IPv4 address is flagged, and every other exit of the same pool that
currently shares that address is put aside with it. The host is asked (files in WARP_STATE_DIR, because the exits
live outside the container) to renew the failing exit in the background until it lands on an address that is not
flagged, within the usual registration limits, so a ban can never turn into a loop. pick() prefers exits whose
current address is not flagged.
"""
import json
import os
import socket
import threading
import time
import uuid
from urllib.parse import urlsplit

PROXY_URL = (os.environ.get('WARP_PROXY_URL') or '').strip()
EXTRA = {
    'youtube': [u.strip() for u in os.environ.get('WARP_EXITS_YOUTUBE', '').split(',') if u.strip()],
    'instagram': [u.strip() for u in os.environ.get('WARP_EXITS_INSTAGRAM', '').split(',') if u.strip()],
}
PLATFORMS = {p.strip().lower() for p in os.environ.get('WARP_PLATFORMS', 'youtube').split(',') if p.strip()}
# Sites with no pool of their own (everything except YouTube and Instagram) borrow the YouTube pool as a free hop
# before the paid proxy. WARP_FALLBACK_OTHERS=0 turns that off.
FALLBACK_OTHERS = os.environ.get('WARP_FALLBACK_OTHERS', '1').strip().lower() not in ('0', 'false', 'no', 'off')
OWN_POOLS = ('youtube', 'instagram')
STATE_DIR = os.environ.get('WARP_STATE_DIR', '/data/warp')
COOLDOWN_SECONDS = int(os.environ.get('WARP_EXIT_COOLDOWN_SECONDS', '120') or 120)
MAX_TRIES = int(os.environ.get('WARP_MAX_TRIES_PER_LINK', '4') or 4)   # exits one link may try before the paid proxy
FLAG_SECONDS = int(os.environ.get('WARP_FLAGGED_IP_SECONDS', '1800') or 1800)
_COOLING = {}     # exit url -> (until, generation when it was put aside)
_FLAGGED = {'ips': {}, 'loaded': 0}   # ip -> until (unix seconds)
_LOCK = threading.Lock()
_NEXT = {'n': 0}
# A local exit whose SOCKS port does not answer (its wireproxy is stopped or restarting) is skipped automatically.
HEALTH_CHECK = os.environ.get('EXIT_HEALTH_CHECK', '1').strip().lower() not in ('0', 'false', 'no', 'off')
ALIVE_SECONDS = int(os.environ.get('EXIT_ALIVE_SECONDS', '20') or 20)
_ALIVE = {}


def alive(url, now=None):
    """True when a local exit's SOCKS port accepts a connection (cached for ALIVE_SECONDS). Remote proxies count as alive."""
    if not HEALTH_CHECK or not url:
        return True
    try:
        parts = urlsplit(url)
        host, port = parts.hostname, parts.port
    except ValueError:
        return True
    if not port or host not in ('127.0.0.1', 'localhost', '::1'):
        return True
    now = time.time() if now is None else now
    hit = _ALIVE.get(url)
    if hit and now - hit[1] < ALIVE_SECONDS:
        return hit[0]
    try:
        with socket.create_connection((host, port), timeout=0.5):
            ok = True
    except OSError:
        ok = False
    _ALIVE[url] = (ok, now)
    if not ok:
        print(f'exit {port} is down (SOCKS port closed): skipped', flush=True)
    return ok


def mark_dead(url):
    """A link just could not connect through this exit: skip it until its port answers again."""
    if url:
        _ALIVE[url] = (False, time.time())


def exits(platform):
    """The exit URLs of a platform's pool: the official client first (YouTube only), then the extra registrations."""
    platform = (platform or '').lower()
    if shared(platform):
        return ([PROXY_URL] if PROXY_URL else []) + list(EXTRA.get('youtube', []))
    if platform not in PLATFORMS:
        return []
    out = []
    if PROXY_URL and platform == 'youtube':
        out.append(PROXY_URL)
    out.extend(EXTRA.get(platform, []))
    return out


def shared(platform):
    """True for a site that has no pool of its own and borrows the YouTube exits as a free hop (see FALLBACK_OTHERS)."""
    platform = (platform or '').lower()
    return FALLBACK_OTHERS and platform not in OWN_POOLS and platform not in PLATFORMS


def enabled():
    return bool(PROXY_URL or any(EXTRA.values()))


def uses(platform):
    return bool(exits(platform))


def _all_urls():
    out = [PROXY_URL] if PROXY_URL else []
    for group in EXTRA.values():
        out.extend(group)
    return [u for u in out if u]


def _same_pool(url):
    """The other exits that share this exit's platform pool (YouTube includes the official client)."""
    if url == PROXY_URL or url in EXTRA.get('youtube', []):
        return ([PROXY_URL] if PROXY_URL else []) + list(EXTRA.get('youtube', []))
    if url in EXTRA.get('instagram', []):
        return list(EXTRA.get('instagram', []))
    return [url] if url else []


def _name(url):
    """The exit's file name: its port for an extra registration, '' for the official client."""
    if url == PROXY_URL:
        return ''
    return str(urlsplit(url).port or '')


def _state_path(url):
    name = _name(url)
    return os.path.join(STATE_DIR, f'state-{name}.json' if name else 'state.json')


def _flagged_path():
    return os.path.join(STATE_DIR, 'flagged-ips')


def state(url=None):
    try:
        with open(_state_path(url or PROXY_URL)) as fh:
            data = json.load(fh)
        return data if isinstance(data, dict) else {}
    except (OSError, ValueError):
        return {}


def generation(url):
    """Counts fresh registrations of an exit."""
    return int(state(url).get('gen') or 0)


def _exit_ip(url):
    """The last IPv4 address the host recorded for this exit, or '' if it does not yet know."""
    return str(state(url).get('ip') or '').strip()


def _load_flagged(now=None):
    """Read flagged-ips from disk when it has changed; drop addresses whose flag has expired."""
    now = time.time() if now is None else now
    path = _flagged_path()
    try:
        mtime = os.path.getmtime(path)
    except OSError:
        _FLAGGED['ips'] = {}
        _FLAGGED['loaded'] = now
        return
    if mtime > _FLAGGED['loaded']:
        ips = {}
        try:
            with open(path) as fh:
                for line in fh:
                    parts = line.split()
                    if len(parts) >= 2 and parts[1].lstrip('-').isdigit():
                        until = int(parts[1])
                        if until > now:
                            ips[parts[0]] = until
        except OSError:
            ips = {}
        _FLAGGED['ips'] = ips
        _FLAGGED['loaded'] = mtime
    for ip, until in list(_FLAGGED['ips'].items()):
        if until <= now:
            _FLAGGED['ips'].pop(ip, None)


def _save_flagged():
    path = _flagged_path()
    tmp = path + '.tmp'
    now = time.time()
    lines = [f'{ip} {until}\n' for ip, until in sorted(_FLAGGED['ips'].items()) if until > now]
    try:
        os.makedirs(STATE_DIR, exist_ok=True)
        with open(tmp, 'w') as fh:
            fh.writelines(lines)
        os.replace(tmp, path)
        _FLAGGED['loaded'] = os.path.getmtime(path)
    except OSError:
        return


def _flag_ip(ip, seconds=None):
    """Remember that this IPv4 address was bot-checked (callers hold _LOCK). Extends, never shortens, the flag."""
    if not ip:
        return
    until = int(time.time() + (FLAG_SECONDS if seconds is None else seconds))
    _load_flagged()
    if _FLAGGED['ips'].get(ip, 0) < until:
        _FLAGGED['ips'][ip] = until
        _save_flagged()


def flag_ip(ip, seconds=None):
    """Remember that this IPv4 address was bot-checked. Used by tests and by bad()."""
    with _LOCK:
        _flag_ip(ip, seconds)


def ip_flagged(ip, now=None):
    if not ip:
        return False
    now = time.time() if now is None else now
    _load_flagged(now)
    return _FLAGGED['ips'].get(ip, 0) > now


def _ready(url, now):
    """Not paused, not mid-renewal, not put aside, and not currently on a flagged address."""
    st = state(url)
    if int(st.get('pause_until') or 0) > now or st.get('busy'):
        return False
    if not alive(url, now):
        return False
    held = _COOLING.get(url)
    if held:
        until, gen = held
        if now >= until or (int(st.get('gen') or 0) != gen and st.get('result') == 'ok'):
            _COOLING.pop(url, None)
        else:
            return False
    if ip_flagged(_exit_ip(url), now):
        return False
    return True


def _available(url, now):
    """Not paused and not mid-renewal (a set-aside or flagged exit still counts: see pick)."""
    st = state(url)
    return not (int(st.get('pause_until') or 0) > now or st.get('busy')) and alive(url, now)


def pick(platform, tried=()):
    """The next ready exit of a platform not yet tried by this link, spread round robin, preferring exits whose
    address is not flagged. When every exit is set aside or flagged, the one set aside longest ago (preferring a
    clean address if any) is tried rather than refusing the link; a link never tries more than MAX_TRIES exits.
    None when there is none."""
    pool = exits(platform)
    if not pool or len(tried) >= MAX_TRIES:
        return None
    now = time.time()
    with _LOCK:
        start = _NEXT['n'] % len(pool)
        for k in range(len(pool)):
            url = pool[(start + k) % len(pool)]
            if url not in tried and _ready(url, now):
                _NEXT['n'] = (start + k + 1) % len(pool)
                return url
        aside = [u for u in pool if u not in tried and _available(u, now)]
        if aside:
            clean = [u for u in aside if not ip_flagged(_exit_ip(u), now)]
            chosen = min(clean or aside, key=lambda u: (_COOLING.get(u) or (0, 0))[0])
            return chosen
    return None


def usable(platform='youtube', tried=()):
    """True while this link may still try an exit of the platform's pool."""
    pool = exits(platform)
    if not pool or len(tried) >= MAX_TRIES:
        return False
    now = time.time()
    with _LOCK:
        return any(u not in tried and _available(u, now) for u in pool)


def bad(url, reason='bot check', renew=True):
    """This exit was bot-checked: put it aside, flag its IPv4 address, put every other exit of the same pool
    that currently shares that address aside with it, and ask the host (without waiting) to renew this exit.
    Other exits on the flagged address are renewed later, one at a time, by the host watcher, within the limits."""
    if url not in _all_urls():
        return
    now = time.time()
    siblings = 0
    with _LOCK:
        ip = _exit_ip(url)
        _COOLING[url] = (now + COOLDOWN_SECONDS, generation(url))
        if ip:
            _flag_ip(ip)
            for other in _same_pool(url):
                if other != url and _exit_ip(other) == ip:
                    _COOLING[other] = (now + COOLDOWN_SECONDS, generation(other))
                    siblings += 1
    name = _name(url)
    if not renew or not os.path.isdir(STATE_DIR):
        return
    path = os.path.join(STATE_DIR, f'request.{name}' if name else 'request')
    if os.path.exists(path):
        return
    tmp = os.path.join(STATE_DIR, f'request.tmp.{name or "official"}')
    try:
        with open(tmp, 'w') as fh:
            fh.write(f'{uuid.uuid4().hex[:10]}\n{reason}\n')
        os.replace(tmp, path)
    except OSError:
        return
    extra = f'; address {ip} flagged' if ip else ''
    if siblings:
        extra += f'; {siblings} other exit{"s" if siblings != 1 else ""} on the same address set aside'
    print(f'warp exit {name or "official"} set aside: {reason}{extra}; renewal requested', flush=True)


def clear():
    """Forget every exit put aside and every flagged address (tests)."""
    with _LOCK:
        _COOLING.clear()
        _NEXT['n'] = 0
        _FLAGGED['ips'] = {}
        _FLAGGED['loaded'] = 0
        try:
            os.remove(_flagged_path())
        except OSError:
            pass
