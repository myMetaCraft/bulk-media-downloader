"""Real YouTube test download through one exit (run inside the API container).

Used by deploy/proton-yt.py before a Proton exit (or a replacement Proton server) may enter the YouTube rotation:
an exit is only used for YouTube after it saved a real, short YouTube video. Prints one JSON line, never an IP or key.
  python proton_yt_test.py socks5://127.0.0.1:40290 [video id]
"""
import json
import os
import re
import shutil
import sys
import tempfile

TEST_VIDEOS = [v.strip() for v in os.environ.get('PROTON_YT_TEST_VIDEOS', 'jNQXAC9IVRw').split(',') if v.strip()]
BOT_WORDS = ('not a bot', 'sign in to confirm', 'confirm you')


class _Log:
    def __init__(self):
        self.pot = []
        self.errors = []

    def debug(self, msg):
        if '[pot' in msg or 'po token' in msg.lower():
            self.pot.append(msg)

    def info(self, msg):
        pass

    def warning(self, msg):
        if 'po token' in msg.lower() or '[pot' in msg:
            self.pot.append(msg)

    def error(self, msg):
        self.errors.append(msg)


def _clean(text):
    text = re.sub(r'\d{1,3}(\.\d{1,3}){3}', '<ip>', str(text or ''))
    text = re.sub(r'[0-9a-f]{0,4}(:[0-9a-f]{0,4}){4,7}', '<ip>', text)
    return text[:300]


def run(proxy, video=None, timeout=60):
    import yt_dlp
    log = _Log()
    folder = tempfile.mkdtemp(prefix='ytexit-', dir=os.environ.get('PROTON_YT_TEST_DIR', '/tmp'))
    result = {'ok': False, 'bot_check': False, 'pot': False, 'bytes': 0, 'error': ''}
    opts = {
        'outtmpl': {'default': os.path.join(folder, 'v.%(ext)s')},
        'quiet': True, 'no_warnings': False, 'noprogress': True, 'verbose': True,
        'logger': log, 'noplaylist': True, 'proxy': proxy, 'socket_timeout': 20, 'retries': 1,
        'format': '18/worst[height>=144][ext=mp4]/worst', 'max_filesize': 20 * 1024 * 1024,
        'cachedir': False, 'remote_components': ['ejs:github'],
        'extractor_args': {'youtube': {'player_client': ['default'], 'fetch_pot': [os.environ.get('YOUTUBE_FETCH_POT', 'always')]}},
    }
    deno = shutil.which('deno')
    if deno:
        opts['js_runtimes'] = {'deno': {'path': deno}}
    pot_home = os.environ.get('BGUTIL_SERVER_HOME', '/opt/bgutil-ytdlp-pot-provider/server')
    if os.path.isdir(pot_home):
        opts['extractor_args']['youtubepot-bgutilscript'] = {'server_home': [pot_home]}
    try:
        with yt_dlp.YoutubeDL(opts) as ydl:
            ydl.download(['https://www.youtube.com/watch?v=' + (video or TEST_VIDEOS[0])])
        size = sum(os.path.getsize(os.path.join(folder, f)) for f in os.listdir(folder))
        result['bytes'] = size
        result['ok'] = size > 50 * 1024
        if not result['ok']:
            result['error'] = 'file too small'
    except Exception as e:
        msg = str(e)
        result['error'] = _clean(msg)
        result['bot_check'] = any(w in msg.lower() for w in BOT_WORDS)
    finally:
        shutil.rmtree(folder, ignore_errors=True)
    # yt-dlp logs which provider answered a PO token request; the provider list and "unavailable" lines do not count.
    result['pot'] = any('bgutil' in x.lower() and 'po token' in x.lower() and 'providers:' not in x.lower()
                        and "doesn't exist" not in x.lower() for x in log.pot)
    if os.environ.get('PROTON_YT_TEST_DEBUG'):
        result['pot_lines'] = [_clean(x) for x in log.pot][:12]
    return result


if __name__ == '__main__':
    if len(sys.argv) < 2:
        print('usage: proton_yt_test.py <proxy url> [video id]')
        sys.exit(2)
    out = run(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else None)
    print(json.dumps(out))
    sys.exit(0 if out['ok'] else 1)
