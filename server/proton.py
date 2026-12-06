"""Paid Proton VPN as extra SOCKS5 exits, a free-to-use fallback that comes right after the free WARP exits.

Each exit is one Proton WireGuard config the owner generated in their own Proton account. deploy/proton-exits.sh runs
it as a userspace WireGuard-to-SOCKS5 proxy (wireproxy) on 127.0.0.1 only, so only the traffic that asks for an exit
uses it and the server's own routes are untouched. Nothing is bought: PROTON_EXITS is just the list of local ports.

  PROTON_EXITS=socks5://127.0.0.1:40201,socks5://127.0.0.1:40202   (empty = Proton is off)
  PROTON_PLATFORMS=youtube,instagram                                (platforms that may use it)

Adding another config is: put it at /data/proton/wgN.conf, run deploy/proton-exits.sh, and add
socks5://127.0.0.1:(40200+N) to PROTON_EXITS. Order of a link's fallbacks: direct (YouTube: IPv6 rotation), WARP exits,
Proton exits, then the paid proxies. A Proton exit that gets a bot check or a refused connection is set aside for
PROTON_EXIT_COOLDOWN_SECONDS (300); a link tries each exit at most once.
"""
import os
import threading
import time

EXITS = [u.strip() for u in os.environ.get('PROTON_EXITS', '').split(',') if u.strip()]
PLATFORMS = {p.strip().lower() for p in os.environ.get('PROTON_PLATFORMS', 'youtube,instagram').split(',') if p.strip()}
COOLDOWN_SECONDS = int(os.environ.get('PROTON_EXIT_COOLDOWN_SECONDS', '300') or 300)
_COOLING = {}     # exit url -> time until which it is set aside
_NEXT = {'n': 0}
_LOCK = threading.Lock()


def exits(platform):
    return list(EXITS) if (platform or '').lower() in PLATFORMS else []


def enabled():
    return bool(EXITS)


def uses(platform):
    return bool(exits(platform))


def pick(platform, tried=()):
    """The next exit this link has not tried, round robin; a set-aside exit is used only when no other is left.
    None when every exit was tried."""
    pool = [u for u in exits(platform) if u not in tried]
    if not pool:
        return None
    now = time.time()
    with _LOCK:
        ready = [u for u in pool if _COOLING.get(u, 0) <= now]
        chosen = ready or [min(pool, key=lambda u: _COOLING.get(u, 0))]
        start = _NEXT['n'] % len(chosen)
        _NEXT['n'] += 1
        return chosen[start]


def usable(platform, tried=()):
    return any(u not in tried for u in exits(platform))


def bad(url, reason='bot check'):
    """This exit was refused: put it aside for a while."""
    if url not in EXITS:
        return
    with _LOCK:
        _COOLING[url] = time.time() + COOLDOWN_SECONDS
    print(f'proton exit {url.rsplit(":", 1)[-1]} set aside: {reason}', flush=True)


def clear():
    with _LOCK:
        _COOLING.clear()
        _NEXT['n'] = 0
