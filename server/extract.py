"""Decide how a link should travel, without downloading it yet.

Popular web downloaders (cobalt is the clearest public example) do not pull every
byte onto their disk. They ask yt-dlp or gallery-dl for the direct file address.
If the visitor's browser is allowed to read that address (CORS), the browser
downloads it. If not, the server only tunnels the bytes through, still without
saving them. Merging separate video and audio, or making an MP3, still has to
happen on the server.

Extraction itself runs from this machine's address, so a site can still block it.
The caller retries that lookup through a proxy only after a block. A CORS-open CDN
URL (often TikTok or Instagram) is given to the browser, so those bytes skip the
proxy. YouTube addresses are left for the server because they are tied to the IP
that asked for them. The server still tries those bytes directly before the proxy.
"""
import os, subprocess, sys
from urllib.parse import urlparse
from urllib.request import Request, urlopen
from urllib.error import HTTPError, URLError

import photos

UA = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36'
# These CDNs sign the URL for the address that requested it, and they do not
# allow a browser page to read the response. A direct browser fetch would fail.
FORCE_NOT_DIRECT = (
    'youtube.com', 'youtu.be', 'youtube-nocookie.com', 'googlevideo.com',
)


def _host(url):
    host = (urlparse(url).hostname or '').lower()
    if host.startswith('www.'):
        host = host[4:]
    return host


def _forced(url):
    host = _host(url)
    return any(host == name or host.endswith('.' + name) for name in FORCE_NOT_DIRECT)


def classify(cors_ok, needs_processing, forced=False):
    """direct: browser fetches the CDN. tunnel: server streams, no disk. server: merge or MP3."""
    if needs_processing:
        return 'server'
    if forced or not cors_ok:
        return 'tunnel'
    return 'direct'


def browser_can_read(url, timeout=20):
    """True when a browser page is allowed to read this URL (Access-Control-Allow-Origin)."""
    if not url or _forced(url):
        return False
    req = Request(url, headers={
        'User-Agent': UA,
        'Origin': 'https://bulkmediadownloader.com',
        'Range': 'bytes=0-1023',
    })
    try:
        with urlopen(req, timeout=timeout) as response:
            return _allows(response.headers)
    except HTTPError as error:
        if error.code in (200, 206) and error.headers and _allows(error.headers):
            return True
        return False
    except (URLError, TimeoutError, OSError):
        return False


def _allows(headers):
    origin = (headers.get('Access-Control-Allow-Origin') or '').strip()
    return origin == '*' or origin in (
        'https://bulkmediadownloader.com', 'https://www.bulkmediadownloader.com')


def _name_from_url(url, index, fallback_ext):
    path = urlparse(url).path
    base = os.path.basename(path).split('?')[0]
    base = ''.join(ch for ch in base if ch not in '\\/:*?"<>|\r\n\t')[:80]
    if not base or '.' not in base:
        base = f'{index:02d}.{fallback_ext or "bin"}'
    stem, _, ext = base.rpartition('.')
    if stem and all(ch in '0123456789abcdef' for ch in stem.lower()) and len(stem) >= 16:
        base = f'{_host(url).split(".")[0]}-{index:02d}.{ext}'
    return base


def image_urls(url, proxy=None, cookies=None, limit=40):
    if not photos.supports_images(url):
        return []
    cmd = [
        sys.executable, '-m', 'gallery_dl',
        '--quiet', '--no-input', '--no-colors', '--retries', '2', '--http-timeout', '25',
        '--range', f'1-{int(limit)}', '--filesize-min', '2k', '--filesize-max', '20M',
        '--filter', "extension in ('jpg', 'jpeg', 'png', 'webp', 'gif', 'avif', 'heic')",
        '--get-urls',
    ]
    if proxy:
        cmd.extend(['--proxy', proxy])
    if cookies and os.path.isfile(cookies):
        cmd.extend(['--cookies', cookies])
    cmd.append(url)
    try:
        result = subprocess.run(cmd, capture_output=True, text=True, timeout=90)
    except Exception as error:
        print('gallery-dl urls:', type(error).__name__, flush=True)
        return []
    return [line.strip() for line in (result.stdout or '').splitlines() if line.startswith('http')][:limit]


def video_choice(url, quality, proxy=None, match_filter=None):
    """-> (title, single_url or None, needs_server_merge). Raises the yt-dlp error."""
    import engine
    from yt_dlp import YoutubeDL
    item = {'url': url, 'platform': engine.platform(url), 'title': '', 'error': '', 'percent': 0, 'files': []}
    overrides = {}
    if proxy:
        overrides['proxy'] = proxy
    if match_filter:
        overrides['match_filter'] = match_filter
    opts = engine._options(quality if quality != 'audio' else 'audio', '/tmp', item, [], engine._Log(item), overrides or None)
    opts['skip_download'] = True
    opts['simulate'] = True
    with YoutubeDL(opts) as ydl:
        info = ydl.extract_info(url, download=False) or {}
    title = str(info.get('title') or item.get('title') or '')[:140]
    requested = [entry for entry in (info.get('requested_formats') or []) if entry]
    if len(requested) > 1 or quality == 'audio':
        return title, None, True
    if (info.get('vcodec') in ('png', 'webp', 'gif', 'mjpeg', 'none', None)
            and (info.get('duration') or 0) < 1 and info.get('acodec') in (None, 'none', '')):
        return title, None, False
    media = info.get('url') if str(info.get('url') or '').startswith('http') else None
    protocol = str(info.get('protocol') or '')
    if media and (protocol.startswith('m3u8') or '.m3u8' in media.split('?', 1)[0]):
        # A playlist is not a file the browser can drop into a ZIP. ffmpeg has to fetch the segments.
        return title, None, True
    return title, media, False


def plan(url, quality, photos_too, proxy=None, cookies=None, match_filter=None):
    """-> {title, assets:[{name, upstream, delivery, size}]}. Raises when nothing can be found."""
    title = ''
    assets = []
    video_error = None
    if quality != 'audio':
        try:
            if photos_too:
                for index, media in enumerate(image_urls(url, proxy, cookies), 1):
                    assets.append({
                        'name': _name_from_url(media, index, 'jpg'),
                        'upstream': media,
                        'size': 0,
                    })
        except Exception as error:
            print('images:', type(error).__name__, flush=True)
    try:
        title, media, needs_server = video_choice(url, quality, proxy, match_filter)
    except Exception as error:
        video_error = error
        needs_server = False
        media = None
    if needs_server and quality == 'audio':
        return {'title': title, 'delivery': 'server', 'assets': [], 'reason': 'mp3'}
    if needs_server and not assets:
        return {'title': title, 'delivery': 'server', 'assets': [], 'reason': 'merge'}
    if media and not assets:
        assets.append({'name': _name_from_url(media, 1, 'mp4'), 'upstream': media, 'size': 0})
    elif media and assets and not needs_server:
        assets.append({'name': _name_from_url(media, len(assets) + 1, 'mp4'), 'upstream': media, 'size': 0})
    if needs_server and assets:
        # Pictures can still go direct or through the tunnel. The video is merged on the server.
        for asset in assets:
            asset['delivery'] = _delivery_for(asset['upstream'])
        return {'title': title, 'delivery': 'mixed', 'assets': assets, 'reason': 'merge', 'server_video': True}
    if not assets:
        if video_error:
            raise video_error
        raise RuntimeError('Nothing to download was found in this post.')
    # One CORS check per host is enough; the rest of a carousel shares it.
    seen = {}
    for asset in assets:
        host = _host(asset['upstream'])
        if host not in seen:
            seen[host] = classify(browser_can_read(asset['upstream']), False, _forced(asset['upstream']))
        asset['delivery'] = seen[host]
    kinds = {asset['delivery'] for asset in assets}
    if kinds == {'direct'}:
        delivery = 'direct'
    elif kinds == {'tunnel'}:
        delivery = 'tunnel'
    elif 'server' in kinds:
        delivery = 'server'
    else:
        delivery = 'mixed'
    return {'title': title, 'delivery': delivery, 'assets': assets, 'reason': ''}


def _delivery_for(url):
    return classify(browser_can_read(url), False, _forced(url))
