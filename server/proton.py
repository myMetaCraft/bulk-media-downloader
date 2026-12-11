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
"""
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


def exits(platform):
    platform = (platform or '').lower()
    if shared(platform):
        return list(EXITS)
    if platform not in PLATFORMS:
        return []
    return list(PLATFORM_EXITS.get(platform) or EXITS)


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


def clear():
    with _LOCK:
        _COOLING.clear()
