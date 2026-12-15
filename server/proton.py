"""Paid Proton VPN as extra SOCKS5 exits, a free-to-use fallback that comes right after the free WARP exits.

Each exit is one Proton WireGuard config the owner generated in their own Proton account. deploy/proton-exits.sh runs
it as a userspace WireGuard-to-SOCKS5 proxy (wireproxy) on 127.0.0.1 only, so only the traffic that asks for an exit
uses it and the server's own routes are untouched. Nothing is bought: PROTON_EXITS is just the list of local ports.

  PROTON_EXITS=socks5://127.0.0.1:40201,socks5://127.0.0.1:40202   (empty = Proton is off)
  PROTON_EXITS_YOUTUBE=... / PROTON_EXITS_INSTAGRAM=...            (optional order per platform)
  PROTON_PLATFORMS=youtube,instagram

Adding another config is: put it at /data/proton/wgN.conf, run deploy/proton-exits.sh, and add
socks5://127.0.0.1:(40200+N) to PROTON_EXITS. Order of a link's fallbacks: direct (YouTube: IPv6 rotation), WARP exits,
Proton exits, then the paid proxies. A Proton exit that gets a bot check or a refused connection is set aside for
PROTON_EXIT_COOLDOWN_SECONDS (300); a link tries each exit at most once.

YouTube test gate (PROTON_YT_ROTATION_FILE, written by deploy/proton-yt.py on the host): when it is set, YouTube uses
only the Proton exits that file lists as passed, i.e. exits that saved a real short YouTube video. A YouTube bot check
on a Proton exit takes it out of the YouTube rotation at once and asks proton-yt.py (request file next to the
rotation file) to move that exit to another Proton server; the new server enters the rotation only after it passes
the same test. A missing or unreadable file means no tested exit yet, so no Proton exit is used for YouTube.
"""
import json
import os
import threading
import time

def _list(name):
    return [u.strip() for u in os.environ.get(name, '').split(',') if u.strip()]


EXITS = _list('PROTON_EXITS')
# Optional per-platform lists. Empty means use PROTON_EXITS. Put the exits that already work for that
# platform first: pick() then tries them in list order, not round robin.
PLATFORM_EXITS = {
    'youtube': _list('PROTON_EXITS_YOUTUBE'),
    'instagram': _list('PROTON_EXITS_INSTAGRAM'),
}
PLATFORMS = {p.strip().lower() for p in os.environ.get('PROTON_PLATFORMS', 'youtube,instagram').split(',') if p.strip()}
# Sites with no Proton list of their own (everything except YouTube and Instagram) use PROTON_EXITS as a free hop
# before the paid proxy. PROTON_FALLBACK_OTHERS=0 turns that off.
FALLBACK_OTHERS = os.environ.get('PROTON_FALLBACK_OTHERS', '1').strip().lower() not in ('0', 'false', 'no', 'off')
OWN_POOLS = ('youtube', 'instagram')
COOLDOWN_SECONDS = int(os.environ.get('PROTON_EXIT_COOLDOWN_SECONDS', '300') or 300)
_COOLING = {}     # exit url -> time until which it is set aside
_LOCK = threading.Lock()

ROTATION_FILE = os.environ.get('PROTON_YT_ROTATION_FILE', '').strip()
_GATE = {'mtime': None, 'checked': 0.0, 'ok': set()}
_BENCHED = {}     # exit url -> time it was bot-checked (until the rotation file is rewritten after that)


def _port(url):
    try:
        return int(str(url).rsplit(':', 1)[-1].strip('/'))
    except ValueError:
        return None


def _gate_ok():
    """Ports that passed the YouTube test, from the rotation file (re-read when it changes, checked every 5 s)."""
    now = time.time()
    with _LOCK:
        if now - _GATE['checked'] < 5:
            return set(_GATE['ok'])
        _GATE['checked'] = now
        try:
            mtime = os.path.getmtime(ROTATION_FILE)
        except OSError:
            _GATE['mtime'], _GATE['ok'] = None, set()
            return set()
        if mtime != _GATE['mtime']:
            try:
                with open(ROTATION_FILE) as f:
                    data = json.load(f)
                _GATE['ok'] = {int(p) for p in data.get('ok', [])}
                _GATE['mtime'] = mtime
                # a bench ends when proton-yt.py has taken the exit out, or tested it (or its new server) again since
                tested = data.get('tested') or {}
                for u, t in list(_BENCHED.items()):
                    p = _port(u)
                    if p not in _GATE['ok'] or float(tested.get(str(p), 0) or 0) > t:
                        _BENCHED.pop(u, None)
            except (OSError, ValueError, TypeError):
                pass   # half-written file: keep the last good list
        return set(_GATE['ok'])


def _youtube_gate(urls):
    if not ROTATION_FILE:
        return urls
    ok = _gate_ok()
    return [u for u in urls if _port(u) in ok and u not in _BENCHED]


def _ask_swap(url, reason):
    """Tell deploy/proton-yt.py this exit was bot-checked by YouTube (it benches it and looks for a tested server)."""
    if not ROTATION_FILE:
        return
    with _LOCK:
        _BENCHED[url] = time.time()
    port = _port(url)
    if not port:
        return
    try:
        path = os.path.join(os.path.dirname(ROTATION_FILE), f'request.{port}')
        with open(path + '.tmp', 'w') as f:
            f.write(f'{int(time.time())}\n{reason}\n')
        os.replace(path + '.tmp', path)
    except OSError as e:
        print('proton youtube swap request not written:', e, flush=True)


def exits(platform):
    platform = (platform or '').lower()
    if shared(platform):
        return list(EXITS)
    if platform not in PLATFORMS:
        return []
    urls = list(PLATFORM_EXITS.get(platform) or EXITS)
    return _youtube_gate(urls) if platform == 'youtube' else urls


def shared(platform):
    """True for a site with no Proton list of its own that borrows PROTON_EXITS as a free hop (see FALLBACK_OTHERS)."""
    platform = (platform or '').lower()
    return FALLBACK_OTHERS and platform not in OWN_POOLS and platform not in PLATFORMS


def enabled():
    return bool(EXITS)


def uses(platform):
    return bool(exits(platform))


def pick(platform, tried=()):
    """The next exit this link has not tried, in the platform's list order (so working exits can be first).
    A set-aside exit is used only when no other is left. None when every exit was tried."""
    import warp as _warp
    pool = [u for u in exits(platform) if u not in tried and _warp.alive(u)]
    if not pool:
        return None
    now = time.time()
    with _LOCK:
        ready = [u for u in pool if _COOLING.get(u, 0) <= now]
        if ready:
            return ready[0]
        return min(pool, key=lambda u: _COOLING.get(u, 0))


def usable(platform, tried=()):
    import warp as _warp
    return any(u not in tried and _warp.alive(u) for u in exits(platform))


def bad(url, reason='bot check'):
    """This exit was refused: put it aside for a while."""
    if url not in set(EXITS) | {u for group in PLATFORM_EXITS.values() for u in group}:
        return
    with _LOCK:
        _COOLING[url] = time.time() + COOLDOWN_SECONDS
    print(f'proton exit {url.rsplit(":", 1)[-1]} set aside: {reason}', flush=True)



def bot_checked(url, platform):
    """A real YouTube bot check ("Sign in to confirm you're not a bot") on this exit: out of the YouTube rotation now,
    and proton-yt.py moves it to a tested server. Other refusals (403, empty file) only use the short cool-down."""
    if (platform or '').lower() != 'youtube' or url not in set(EXITS) | set(PLATFORM_EXITS.get('youtube') or []):
        return
    _ask_swap(url, 'youtube bot check')


def clear():
    with _LOCK:
        _COOLING.clear()
        _BENCHED.clear()


def youtube_status():
    """For /healthz: how many Proton exits YouTube may use now (no addresses)."""
    if not ROTATION_FILE:
        return {'gate': False}
    return {'gate': True, 'tested_ok': len(exits('youtube')), 'benched_now': len(_BENCHED)}
