"""Free local PO-token server (bgutil-ytdlp-pot-provider, HTTP mode) for yt-dlp's YouTube requests.

The image ships the bgutil server (see Dockerfile). This starts it on 127.0.0.1:4416 (localhost only) next to the API
and starts it again if it stops, so it comes up with the container on every boot. The bgutil yt-dlp plugin finds it
on its default address; if the server is down, the plugin's script mode (one Deno run per token) is used instead,
so YouTube never depends on it. POT_SERVER=0 turns it off.
"""
import os
import subprocess
import threading
import time
import urllib.request

HOME = os.environ.get('BGUTIL_SERVER_HOME', '/opt/bgutil-ytdlp-pot-provider/server')
PORT = int(os.environ.get('POT_SERVER_PORT', '4416') or 4416)
ENABLED = os.environ.get('POT_SERVER', '1').strip().lower() not in ('0', 'false', 'no', 'off')
_STATE = {'proc': None, 'starts': 0, 'last_ok': 0.0}


def _ping(timeout=3):
    try:
        with urllib.request.urlopen(f'http://127.0.0.1:{PORT}/ping', timeout=timeout) as r:
            return r.status == 200
    except Exception:
        return False


def _launch():
    mods = os.path.join(HOME, 'node_modules')
    cmd = ['deno', 'run', '--allow-env', '--allow-net', f'--allow-ffi={mods}', f'--allow-read={HOME}',
           os.path.join(HOME, 'src', 'main.ts'), '--port', str(PORT)]
    log = open(os.path.join(os.environ.get('LOG_DIR', '/tmp'), 'pot-server.log'), 'a')
    # stdout carries the tokens themselves: not kept. Only errors go to the log.
    _STATE['proc'] = subprocess.Popen(cmd, cwd=mods, stdout=subprocess.DEVNULL, stderr=log)
    _STATE['starts'] += 1
    print('PO token server started', flush=True)


def _watch():
    while True:
        proc = _STATE['proc']
        if _ping():
            _STATE['last_ok'] = time.time()
        elif proc is None or proc.poll() is not None:
            try:
                _launch()
            except Exception as e:
                print('PO token server could not start:', e, flush=True)
            time.sleep(20)
            continue
        time.sleep(60)


def start():
    if not ENABLED or not os.path.isdir(os.path.join(HOME, 'node_modules')):
        print('PO token server off; yt-dlp uses the script mode', flush=True)
        return
    if _ping():
        _STATE['last_ok'] = time.time()   # already running (e.g. an earlier start in this container)
    threading.Thread(target=_watch, daemon=True).start()


def status():
    return {'enabled': ENABLED, 'up': bool(_STATE['last_ok'] and time.time() - _STATE['last_ok'] < 180),
            'starts': _STATE['starts']}
