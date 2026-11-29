"""Keeps yt-dlp current on the web server.

The image installs a current yt-dlp at build time. A long-running container also checks PyPI on
startup and every YTDLP_UPDATE_HOURS (default 12). Set YTDLP_UPDATE=0 to skip both.
A failed check leaves the already installed copy in place. The proxy URL is never read here.
"""
import os, sys, subprocess, time


def update():
    if os.environ.get('YTDLP_UPDATE', '1').strip() == '0':
        return False
    cmd = [sys.executable, '-m', 'pip', 'install', '-U', '--disable-pip-version-check',
           'yt-dlp[default,curl-cffi]', 'gallery-dl']
    try:
        timeout = int(os.environ.get('YTDLP_UPDATE_TIMEOUT', '180'))
        result = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout)
    except Exception as e:
        print('yt-dlp update failed:', e, flush=True)
        return False
    if result.returncode != 0:
        print('yt-dlp update failed:', (result.stderr or result.stdout or '')[-500:], flush=True)
        return False
    for name in list(sys.modules):
        if name == 'yt_dlp' or name.startswith('yt_dlp.') or name == 'yt_dlp_ejs' or name.startswith('yt_dlp_ejs.'):
            del sys.modules[name]
    try:
        from yt_dlp.version import __version__
        print('yt-dlp', __version__, flush=True)
    except Exception as e:
        print('yt-dlp import after update:', e, flush=True)
        return False
    return True


def loop(idle):
    """idle() -> True when no download is in progress, so a reload cannot cut one off."""
    try:
        hours = float(os.environ.get('YTDLP_UPDATE_HOURS', '12') or '12')
    except ValueError:
        hours = 12
    if hours <= 0:
        return
    while True:
        time.sleep(max(60, hours * 3600))
        if not idle():
            print('yt-dlp update postponed; a download is running', flush=True)
            continue
        update()
