"""Free Cloudflare WARP as SOCKS5 exits (anonymous, proxy mode, nothing paid).

Exits all live on the host and listen on 127.0.0.1 only, so they carry only the traffic that asks for them and
the server's own routes (SSH, every other site) are never touched:
  * the official WARP client in proxy mode (WARP_PROXY_URL, 127.0.0.1:40000), and
  * extra anonymous registrations, each its own wireproxy SOCKS port (WARP_EXITS_YOUTUBE / WARP_EXITS_INSTAGRAM,
    comma separated socks5:// URLs; deploy/warp-exits.sh creates them).
A link that a direct try could not read goes through one exit of its platform's pool before the paid proxy. When
an exit is bot-checked it is put aside, the host is asked (files in WARP_STATE_DIR, because the exits live outside
the container) to renew its anonymous registration in the background, and the link moves on to the next exit.
The host scripts rate limit renewals, so a ban can never turn into a loop.
"""
import json
import os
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
STATE_DIR = os.environ.get('WARP_STATE_DIR', '/data/warp')
COOLDOWN_SECONDS = int(os.environ.get('WARP_EXIT_COOLDOWN_SECONDS', '600') or 600)
_COOLING = {}     # exit url -> (until, generation when it was put aside)
_LOCK = threading.Lock()
_NEXT = {'n': 0}


def exits(platform):
    """The exit URLs of a platform's pool: the official client first (YouTube only), then the extra registrations."""
    platform = (platform or '').lower()
    if platform not in PLATFORMS:
        return []
    out = []
    if PROXY_URL and platform == 'youtube':
        out.append(PROXY_URL)
    out.extend(EXTRA.get(platform, []))
    return out


def enabled():
    return bool(PROXY_URL or any(EXTRA.values()))


def uses(platform):
    return bool(exits(platform))


def _name(url):
    """The exit's file name: its port for an extra registration, '' for the official client."""
    if url == PROXY_URL:
        return ''
    return str(urlsplit(url).port or '')


def _state_path(url):
    name = _name(url)
    return os.path.join(STATE_DIR, f'state-{name}.json' if name else 'state.json')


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


def _ready(url, now):
    """Not paused by the host, not mid-renewal, and not put aside after a bot check (until it was renewed)."""
    st = state(url)
    if int(st.get('pause_until') or 0) > now or st.get('busy'):
        return False
    held = _COOLING.get(url)
    if held:
        until, gen = held
        if now >= until or (int(st.get('gen') or 0) != gen and st.get('result') == 'ok'):
            _COOLING.pop(url, None)
        else:
            return False
    return True


def pick(platform, tried=()):
    """The next ready exit of a platform not yet tried by this link, spread round robin; None when there is none."""
    pool = exits(platform)
    if not pool:
        return None
    now = time.time()
    with _LOCK:
        start = _NEXT['n'] % len(pool)
        for k in range(len(pool)):
            url = pool[(start + k) % len(pool)]
            if url not in tried and _ready(url, now):
                _NEXT['n'] = (start + k + 1) % len(pool)
                return url
    return None


def usable(platform='youtube', tried=()):
    """True while at least one exit of the platform's pool is ready and not yet tried."""
    now = time.time()
    with _LOCK:
        return any(u not in tried and _ready(u, now) for u in exits(platform))


def bad(url, reason='bot check', renew=True):
    """This exit was bot-checked: put it aside and ask the host (without waiting) for a fresh registration."""
    if url not in ([PROXY_URL] + sum(EXTRA.values(), [])):
        return
    with _LOCK:
        _COOLING[url] = (time.time() + COOLDOWN_SECONDS, generation(url))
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
    print(f'warp exit {name or "official"} set aside: {reason}; renewal requested', flush=True)


def clear():
    """Forget every exit put aside (tests)."""
    with _LOCK:
        _COOLING.clear()
        _NEXT['n'] = 0
