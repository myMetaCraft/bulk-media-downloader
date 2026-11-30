"""Decide how a link should travel, without downloading it yet.

The lookup runs on this server. A progressive file that another machine can read
(a googlevideo itag 18, an fbcdn mp4, a cdninstagram file) is handed to the browser
as that CDN address. The browser saves it. Those bytes do not pass through here.
A file the browser can read with a page script goes straight into the ZIP. The
tunnel is only for a file the CDN will not give the browser, when the ZIP still
needs those bytes. Merging separate video and audio, or making an MP3, still
happens on the server.

Extraction itself runs from this machine's address, so a site can still block it.
The caller retries that lookup through a proxy only after a block. The proxy is
not used for the media bytes when the CDN address works on its own.
"""
import os, subprocess, sys, time
from urllib.parse import urlparse
from urllib.request import Request, urlopen
from urllib.error import HTTPError, URLError

import hikerapi
import photos

UA = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36'
# Player pages, not the file itself. A googlevideo URL is judged by a real request.
FORCE_NOT_DIRECT = (
    'youtube.com', 'youtu.be', 'youtube-nocookie.com',
)


def _host(url):
    host = (urlparse(url).hostname or '').lower()
    if host.startswith('www.'):
        host = host[4:]
    return host


def _forced(url):
    host = _host(url)
    return any(host == name or host.endswith('.' + name) for name in FORCE_NOT_DIRECT)


def classify(cors_ok, needs_processing, forced=False, cross_ip=False):
    """direct: the page script can read the file. link: the browser opens the CDN URL.
    tunnel: this server streams the bytes. server: merge or MP3."""
    if needs_processing:
        return 'server'
    if forced:
        return 'tunnel'
    if cors_ok:
        return 'direct'
    if cross_ip:
        return 'link'
    return 'tunnel'


def access(url, timeout=20):
    """(cors_ok, cross_ip_ok) for one media URL, using a plain browser request."""
    if not url or _forced(url):
        return False, False
    req = Request(url, headers={
        'User-Agent': UA,
        'Origin': 'https://bulkmediadownloader.com',
        'Range': 'bytes=0-1023',
    })
    try:
        with urlopen(req, timeout=timeout) as response:
            status, headers = response.status, response.headers
            chunk = response.read(64)
    except HTTPError as error:
        status, headers, chunk = error.code, error.headers, b''
    except (URLError, TimeoutError, OSError):
        return False, False
    if status not in (200, 206) or not chunk:
        return False, False
    kind = (headers.get('Content-Type') or '').split(';', 1)[0].strip().lower() if headers else ''
    if kind.startswith('text/'):
        return False, False
    return _allows(headers), True


def browser_can_read(url, timeout=20):
    """True when a browser page is allowed to read this URL (Access-Control-Allow-Origin)."""
    return access(url, timeout)[0]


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


GATE_WORDS = (
    'certain audiences', "isn't available to everyone", 'not available to everyone', 'empty media response',
    'age-restricted', 'age restricted', 'confirm your age', 'gating_type', 'require_login', 'login_required',
    'login required', 'restricted video',
)


def _gated(error):
    """True when Instagram hides the post behind an age or login gate, not when it limits this address."""
    text = str(error or '').lower().replace('\u2019', "'").replace('\u2018', "'")
    # yt-dlp's generic "...rate-limit reached or login required" is usually a block of this address.
    if 'rate-limit reached or login required' in text:
        text = text.replace('rate-limit reached or login required', '')
    return any(word in text for word in GATE_WORDS)


def hiker_plan(url, photos_too, data, max_duration=0):
    """A HikerAPI answer -> the same plan shape as plan(). Raises when it holds nothing to save."""
    length = hikerapi.duration(data)
    if max_duration and length > max_duration:
        mins = max(1, int(max_duration) // 60)
        raise RuntimeError(f'This video is longer than {mins} minutes on your plan.')
    assets = []
    for index, (media, ext) in enumerate(hikerapi.media_items(data, photos_too), 1):
        assets.append({'name': _name_from_url(media, index, ext), 'upstream': media, 'size': 0,
                       'format_id': 'hikerapi'})
    if not assets:
        raise RuntimeError('Nothing to download was found in this post.')
    seen = {}
    for asset in assets:
        host = _host(asset['upstream'])
        if host not in seen:
            seen[host] = _delivery_for(asset['upstream'])
        asset['delivery'] = seen[host]
    kinds = {asset['delivery'] for asset in assets}
    delivery = next(iter(kinds)) if len(kinds) == 1 else 'mixed'
    return {'title': hikerapi.title_for(data), 'delivery': delivery, 'assets': assets, 'reason': '',
            'duration': length, 'bytes': 0, 'hikerapi': True}


def bad_request(error):
    """Instagram answers a flagged lookup with a bare HTTP 400. It often passes on a retry or another address."""
    text = str(error or '').lower()
    return 'http error 400' in text or '400: bad request' in text


RETRY_400_SECONDS = 2.0
# A refused account session (Instagram answers 400 "checkpoint_required") is skipped for a while,
# so a broken login is not hit on every link and its 400 does not hide the real reason.
COOKIE_PAUSE_SECONDS = 1800
_cookies_paused_until = 0.0


def cookies_paused():
    return time.time() < _cookies_paused_until


def _pause_cookies():
    global _cookies_paused_until
    _cookies_paused_until = time.time() + COOKIE_PAUSE_SECONDS
    print(f'instagram cookies refused with HTTP 400 (account checkpoint?); skipping them for {COOKIE_PAUSE_SECONDS // 60} min', flush=True)
VIDEO_EXTS = ('mp4', 'm4v', 'mov', 'webm', 'mkv')


def _still(info):
    """True for a picture-only result. A chosen mp4 with unknown codecs is still a video."""
    if str(info.get('ext') or '').lower() in VIDEO_EXTS and _http_url(info):
        return False
    return (info.get('vcodec') in ('png', 'webp', 'gif', 'mjpeg', 'none', None)
            and (info.get('duration') or 0) < 1 and info.get('acodec') in (None, 'none', ''))


def _http_url(entry):
    media = entry.get('url') if isinstance(entry, dict) else None
    if str(media or '').startswith('http'):
        return media
    return None


def _progressive(entry):
    media = _http_url(entry)
    if not media:
        return None
    protocol = str(entry.get('protocol') or '')
    path = media.split('?', 1)[0]
    if protocol.startswith('m3u8') or path.endswith('.m3u8') or 'm3u8' in protocol:
        return None
    return media


def _header_map(entry):
    raw = entry.get('http_headers') or {}
    headers = {}
    try:
        items = raw.items()
    except Exception:
        items = []
    for key, value in items:
        if value is None or str(key).lower() == 'cookie':
            continue
        headers[str(key)] = str(value)
    return headers


def _media_bytes(entry, duration=0):
    """Best size estimate for one format, in bytes. 0 when nothing is known."""
    if not isinstance(entry, dict):
        return 0
    for key in ('filesize', 'filesize_approx'):
        try:
            size = int(entry.get(key) or 0)
        except (TypeError, ValueError):
            size = 0
        if size > 0:
            return size
    try:
        rate = float(entry.get('tbr') or 0)
        length = float(entry.get('duration') or duration or 0)
    except (TypeError, ValueError):
        return 0
    if rate > 0 and length > 0:
        return int(rate * 1000 / 8 * length)
    return 0


def _choice_meta(info, entries):
    try:
        duration = int((info or {}).get('duration') or 0)
    except (TypeError, ValueError):
        duration = 0
    total = 0
    known = False
    for entry in entries or []:
        size = _media_bytes(entry, duration)
        if size:
            total += size
            known = True
    return {'duration': duration, 'bytes': total if known else 0}


def _media_record(ydl, entry):
    """One progressive file plus the headers and session cookies yt-dlp would send."""
    media = _progressive(entry)
    if not media:
        return None
    headers = _header_map(entry)
    cookie = ''
    try:
        cookie = ydl.cookiejar.get_cookie_header(media) or ''
    except Exception:
        cookie = ''
    if cookie:
        headers['Cookie'] = cookie
    return {'url': media, 'headers': headers, 'format_id': str(entry.get('format_id') or '')}


def video_choice(url, quality, proxy=None, match_filter=None, cookies=None):
    """-> (title, [file records], needs_server_merge). Raises the yt-dlp error."""
    import engine
    from yt_dlp import YoutubeDL
    item = {'url': url, 'platform': engine.platform(url), 'title': '', 'error': '', 'percent': 0, 'files': []}
    overrides = {}
    if proxy:
        overrides['proxy'] = proxy
    if match_filter:
        overrides['match_filter'] = match_filter
    opts = engine._options(quality if quality != 'audio' else 'audio', '/tmp', item, [], engine._Log(item), overrides or None)
    # Anonymous first. A cookies file is added only by the caller on the fallback attempt.
    opts.pop('cookiefile', None)
    if cookies and os.path.isfile(cookies):
        opts['cookiefile'] = cookies
    opts['skip_download'] = True
    opts['simulate'] = True
    with YoutubeDL(opts) as ydl:
        info = ydl.extract_info(url, download=False) or {}
        title = str(info.get('title') or item.get('title') or '')[:140]
        if item['platform'] == 'facebook':
            found = []
            seen = set()
            for name in ('sd', 'hd'):
                for entry in info.get('formats') or []:
                    if entry.get('format_id') != name:
                        continue
                    record = _media_record(ydl, entry)
                    if record and record['url'] not in seen:
                        seen.add(record['url'])
                        found.append(record)
                    break
            if found:
                return title, found, False, _choice_meta(info, info.get('formats') or [])
        requested = [entry for entry in (info.get('requested_formats') or []) if entry]
        if len(requested) > 1 or quality == 'audio':
            return title, [], True, _choice_meta(info, requested or [info])
        if _still(info):
            return title, [], False, _choice_meta(info, [])
        record = _media_record(ydl, info)
        if not record and item['platform'] == 'instagram':
            for entry in info.get('formats') or []:
                if str(entry.get('ext') or '') != 'mp4':
                    continue
                record = _media_record(ydl, entry)
                if record:
                    break
        if not record:
            return title, [], False, _choice_meta(info, [])
        return title, [record], False, _choice_meta(info, [info])


def plan(url, quality, photos_too, proxy=None, cookies=None, match_filter=None):
    """-> {title, assets:[{name, upstream, delivery, size}]}. Raises when nothing can be found."""
    title = ''
    assets = []
    video_error = None
    if quality != 'audio':
        try:
            if photos_too:
                pictures = image_urls(url, proxy, None)
                if not pictures and cookies:
                    pictures = image_urls(url, proxy, cookies)
                for index, media in enumerate(pictures, 1):
                    assets.append({
                        'name': _name_from_url(media, index, 'jpg'),
                        'upstream': media,
                        'size': 0,
                    })
        except Exception as error:
            print('images:', type(error).__name__, flush=True)
    medias = []
    meta = {}

    def _take(result):
        if len(result) >= 4:
            return result[0], result[1], result[2], result[3] or {}
        return result[0], result[1], result[2], {}

    for attempt in range(2):
        try:
            title, medias, needs_server, meta = _take(video_choice(url, quality, proxy, match_filter, cookies=None))
            video_error = None
            break
        except Exception as error:
            video_error = error
            needs_server = False
            medias = []
            # One short anonymous retry for Instagram's bare 400 before the account is used.
            if attempt or not bad_request(error):
                break
            time.sleep(RETRY_400_SECONDS)
    # Anonymous first. Cookies are used only when that pass is gated or answered 400,
    # or when it returns no media (Instagram often does this instead of raising).
    # An age or login gate goes straight to HikerAPI when it is set up; the locked account would only add a 400.
    hiker_next = bool(video_error and _gated(video_error) and hikerapi.enabled() and hikerapi.shortcode(url))
    if cookies and not cookies_paused() and not hiker_next and (
        (video_error and (_gated(video_error) or bad_request(video_error)))
        or (not video_error and not medias and not needs_server)
    ):
        try:
            title, medias, needs_server, meta = _take(video_choice(url, quality, proxy, match_filter, cookies=cookies))
            video_error = None
        except Exception as again:
            if bad_request(again):
                _pause_cookies()
            # The anonymous reason (gated, blocked) is the useful one. A refused login only hides it.
            if not (video_error and bad_request(again)):
                video_error = again
            medias = []
            needs_server = False
    if needs_server and quality == 'audio':
        return {'title': title, 'delivery': 'server', 'assets': [], 'reason': 'mp3',
                'duration': meta.get('duration') or 0, 'bytes': meta.get('bytes') or 0}
    if needs_server and not assets:
        return {'title': title, 'delivery': 'server', 'assets': [], 'reason': 'merge',
                'duration': meta.get('duration') or 0, 'bytes': meta.get('bytes') or 0}
    start = len(assets) + 1
    for offset, media in enumerate(medias):
        if isinstance(media, dict):
            address = media.get('url') or ''
            headers = media.get('headers') or {}
            format_id = media.get('format_id') or ''
        else:
            address, headers, format_id = media, {}, ''
        if address:
            assets.append({
                'name': _name_from_url(address, start + offset, 'mp4'),
                'upstream': address,
                'headers': dict(headers),
                'format_id': format_id,
                'size': 0,
            })
    if needs_server and assets:
        # Pictures can still go direct or through the tunnel. The video is merged on the server.
        for asset in assets:
            asset['delivery'] = _delivery_for(asset['upstream'])
        return {'title': title, 'delivery': 'mixed', 'assets': assets, 'reason': 'merge', 'server_video': True,
                'duration': meta.get('duration') or 0, 'bytes': meta.get('bytes') or 0}
    if not assets:
        if video_error:
            raise video_error
        raise RuntimeError('Nothing to download was found in this post.')
    # One CORS check per host is enough; the rest of a carousel shares it.
    seen = {}
    for asset in assets:
        host = _host(asset['upstream'])
        if host not in seen:
            cors_ok, cross_ip = access(asset['upstream'])
            seen[host] = classify(cors_ok, False, _forced(asset['upstream']), cross_ip)
        asset['delivery'] = seen[host]
    kinds = {asset['delivery'] for asset in assets}
    if len(kinds) == 1:
        delivery = next(iter(kinds))
    elif 'server' in kinds:
        delivery = 'server'
    else:
        delivery = 'mixed'
    return {'title': title, 'delivery': delivery, 'assets': assets, 'reason': '',
            'duration': meta.get('duration') or 0, 'bytes': meta.get('bytes') or 0}


def _delivery_for(url):
    cors_ok, cross_ip = access(url)
    return classify(cors_ok, False, _forced(url), cross_ip)
