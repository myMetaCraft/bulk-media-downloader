"""Free Cloudflare WARP as a SOCKS5 exit for YouTube (anonymous, proxy mode, nothing paid).

The WARP client runs on the host in proxy mode (127.0.0.1:40000). It only carries traffic from programs
that ask for it, so the server's own routes (SSH, every other site) are never touched. YouTube links
that a direct try could not read go through it before the paid proxy.

When YouTube bot-checks WARP, rotate() asks the host (deploy/warp-watch.sh -> warp-rotate.sh, through
files in WARP_STATE_DIR, because the WARP client lives outside the container) for a fresh anonymous
registration. The host script rate limits it, so a ban can never turn into a loop; this module only
waits for the answer.
"""
import json
import os
import threading
import time
import uuid

PROXY_URL = (os.environ.get('WARP_PROXY_URL') or '').strip()
PLATFORMS = {p.strip().lower() for p in os.environ.get('WARP_PLATFORMS', 'youtube').split(',') if p.strip()}
STATE_DIR = os.environ.get('WARP_STATE_DIR', '/data/warp')
ANSWER_WAIT_SECONDS = int(os.environ.get('WARP_ANSWER_WAIT_SECONDS', '240') or 240)
COOLDOWN_SECONDS = int(os.environ.get('WARP_REREG_MIN_SECONDS', '120') or 120)
_DENIED = {'until': 0}
_LOCK = threading.Lock()


def enabled():
    return bool(PROXY_URL)


def proxy_url():
    return PROXY_URL or None


def uses(platform):
    return enabled() and (platform or '').lower() in PLATFORMS


def state():
    try:
        with open(os.path.join(STATE_DIR, 'state.json')) as fh:
            data = json.load(fh)
        return data if isinstance(data, dict) else {}
    except (OSError, ValueError):
        return {}


def generation():
    """Counts fresh registrations. A link remembers it, so only one of several simultaneous failures renews."""
    return int(state().get('gen') or 0)


def usable(now=None):
    """False while the host has paused WARP after repeated failed registrations."""
    if not enabled():
        return False
    now = time.time() if now is None else now
    return int(state().get('pause_until') or 0) <= now


def wait_idle(timeout=240):
    """A renewal takes about 20 s; links that start during it wait instead of hitting a half-ready proxy."""
    deadline = time.time() + timeout
    while time.time() < deadline and state().get('busy'):
        time.sleep(1)


def rotate(seen_generation, reason='bot check'):
    """Ask for a fresh anonymous registration. True when a newer one is ready for a retry; False when the
    host refused (rate limit, pause) or did not answer, in which case the caller moves on to the next way."""
    if not enabled():
        return False
    with _LOCK:
        if generation() != seen_generation:
            return True   # another link already renewed it
        if not os.path.isdir(STATE_DIR) or time.time() < _DENIED['until']:
            return False   # the host just said no (rate limit or pause): do not ask again at once
        rid = uuid.uuid4().hex[:10]
        tmp = os.path.join(STATE_DIR, 'request.tmp')
        try:
            with open(tmp, 'w') as fh:
                fh.write(f'{rid}\n{reason}\n')
            os.replace(tmp, os.path.join(STATE_DIR, 'request'))
        except OSError:
            return False
        deadline = time.time() + ANSWER_WAIT_SECONDS
        answer = {}
        while time.time() < deadline:
            answer = state()
            if answer.get('answered') == rid and not answer.get('busy'):
                break
            time.sleep(1)
        else:
            print(f'warp renewal: no answer for {rid}', flush=True)
            return False
        ok = answer.get('result') == 'ok' and int(answer.get('gen') or 0) != seen_generation
        if answer.get('result') in ('rate_limited', 'paused', 'no_clean_exit', 'failed'):
            _DENIED['until'] = time.time() + COOLDOWN_SECONDS
        print(f"warp renewal id={rid} reason={reason} result={answer.get('result')} gen={answer.get('gen')}", flush=True)
        return ok
