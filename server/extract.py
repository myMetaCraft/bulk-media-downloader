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
import copy, html, json, os, re, subprocess, sys, time
from urllib.parse import urlparse
from urllib.request import ProxyHandler, Request, build_opener, urlopen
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
    status, cors_ok, ok = _probe(url, timeout=timeout)
    return (cors_ok, True) if ok else (False, False)


def _probe(url, headers=None, proxy=None, timeout=20):
    """(HTTP status or 0, CORS allowed, readable) for the first KB of one media URL."""
    sent = {
        'User-Agent': UA,
        'Origin': 'https://bulkmediadownloader.com',
        'Range': 'bytes=0-1023',
    }
    sent.update(headers or {})
    req = Request(url, headers=sent)
    try:
        if proxy:
            opener = build_opener(ProxyHandler({'http': proxy, 'https': proxy}))
            response = opener.open(req, timeout=timeout)
        else:
            response = urlopen(req, timeout=timeout)
        with response:
            status, headers_in = response.status, response.headers
            chunk = response.read(64)
    except HTTPError as error:
        return error.code, False, False
    except (URLError, TimeoutError, OSError, ValueError):
        return 0, False, False
    if status not in (200, 206) or not chunk:
        return status, False, False
    kind = (headers_in.get('Content-Type') or '').split(';', 1)[0].strip().lower() if headers_in else ''
    if kind.startswith('text/'):
        return status, False, False
    return status, _allows(headers_in), True


# A picture CDN that refuses this server's address often serves the same file to a browser-like request
# (Flickr wants an image Accept header and a Referer). Imgur refuses the address outright (429).
PROBE_PROXY = None   # set by web.py to the cheap proxy; only used for a 1 KB check when every direct way fails


def _browser_headers(page_url):
    parts = urlparse(page_url or '')
    referer = f'{parts.scheme}://{parts.netloc}/' if parts.scheme and parts.netloc else ''
    headers = {'Accept': 'image/avif,image/webp,image/apng,image/*,*/*;q=0.8'}
    if referer:
        headers['Referer'] = referer
    return headers


def _deliver(asset, page_url, proxy=None):
    """Pick how one file travels, or None when nothing (browser, this server, the proxy) can read it.

    A file only the proxy-extracted session can read (googlevideo bound to the proxy's address) goes
    straight to the tunnel: the direct check would only fail.
    """
    upstream = asset['upstream']
    if proxy and _host(upstream).endswith('googlevideo.com'):
        return 'tunnel'
    cors_ok, cross_ip = access(upstream)
    if cors_ok or cross_ip or _forced(upstream):
        return classify(cors_ok, False, _forced(upstream), cross_ip)
    if asset.get('headers') or proxy:
        # Extraction headers (TikTok) or a proxy-extracted session: the tunnel knows how to read it.
        return 'tunnel'
    extra = _browser_headers(page_url)
    status, cors_ok, ok = _probe(upstream, extra)
    if ok:
        # This server reads it with those headers; a browser request might not send them, so it is tunnelled.
        asset['headers'] = extra
        return 'tunnel'
    if PROBE_PROXY:
        status, cors_ok, ok = _probe(upstream, extra, PROBE_PROXY)
        if ok:
            asset['headers'] = dict(extra)
            asset['proxy_ok'] = True
            return 'direct' if cors_ok else 'tunnel'
    asset['refused'] = status
    return None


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
    found = [line.strip() for line in (result.stdout or '').splitlines() if line.startswith('http')]
    return [media for media in found if not _old_revision(media)][:limit]


def _old_revision(media):
    """Wikimedia Commons lists every earlier upload of a file (/archive/<stamp>!name). Only the current one counts."""
    parts = urlparse(media)
    return (parts.hostname or '').lower() == 'upload.wikimedia.org' and '/archive/' in parts.path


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


def _streamed(info):
    """True for a chosen video that is a playlist of pieces (HLS, DASH) rather than one file."""
    if _still(info) or _progressive(info):
        return False
    return bool(_http_url(info) or info.get('manifest_url') or info.get('fragments'))


def video_choice(url, quality, proxy=None, match_filter=None, cookies=None, clients=None):
    """-> (title, [file records], needs_server_merge, meta). Raises the yt-dlp error.

    meta['info'] is the lookup itself when the server has to save the video, so the download does not
    look the post up a second time.
    """
    import engine
    from yt_dlp import YoutubeDL
    item = {'url': url, 'platform': engine.platform(url), 'title': '', 'error': '', 'percent': 0, 'files': []}
    if clients:
        item['yt_clients'] = list(clients)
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
        try:
            raw = ydl.extract_info(engine.ytdlp_url(url), download=False, process=False) or {}
            saved = copy.deepcopy(raw)
            info = ydl.process_ie_result(raw, download=False) or {}
        except Exception as error:
            if not clients and engine.youtube_retry_clients(item, error):
                return video_choice(url, quality, proxy, match_filter, cookies, clients=engine.YOUTUBE_FALLBACK_CLIENTS)
            raise
        title = str(info.get('title') or item.get('title') or '')[:140]
        if item['platform'] == 'facebook':
            # One file per post: HD when Facebook has it, else SD. Both are the same video.
            for name in ('hd', 'sd'):
                for entry in info.get('formats') or []:
                    if entry.get('format_id') != name:
                        continue
                    record = _media_record(ydl, entry)
                    if record:
                        return title, [record], False, _choice_meta(info, [entry])
                    break
        requested = [entry for entry in (info.get('requested_formats') or []) if entry]
        if len(requested) > 1 or quality == 'audio':
            return title, [], True, _with_info(_choice_meta(info, requested or [info]), saved)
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
        if not record and _streamed(info):
            # An HLS or DASH video (YouTube above 360p, Dailymotion, Vimeo): yt-dlp saves it on the server.
            return title, [], True, _with_info(_choice_meta(info, [info]), saved)
        if not record:
            print(f"no file in lookup: {url} format={info.get('format_id')} protocol={info.get('protocol')} "
                  f"formats={len(info.get('formats') or [])}", flush=True)
            return title, [], False, _choice_meta(info, [])
        return title, [record], False, _choice_meta(info, [info])


def _with_info(meta, info):
    meta['info'] = info
    return meta


REDDIT_POST_RE = re.compile(r'^https?://(?:[\w-]+\.)?reddit\.com/(?:r/[^/?#]+/)?comments/([a-z0-9]+)', re.I)
REDDIT_EMBED_TIMEOUT = 20


def _reddit_height(perm):
    dims = (perm.get('source') or {}).get('dimensions') or {}
    try:
        return int(dims.get('width') or 0), int(dims.get('height') or 0)
    except (TypeError, ValueError):
        return 0, 0


def reddit_embed(url, quality, proxy=None):
    """A Reddit post without a login: the public embed page (embed.reddit.com) still lists the video files.

    www.reddit.com and its .json API answer this server's address with a 403 and yt-dlp then says
    "Account authentication is required". The embed page carries packaged-media.redd.it MP4s
    (video and sound in one file), the same ones Reddit's own embedded player plays.
    -> {'title', 'medias': [url], 'duration'} or None when the page has no video.
    """
    m = REDDIT_POST_RE.match(url or '')
    if not m:
        return None
    parts = urlparse(url)
    page = f'https://embed.reddit.com{parts.path}'
    req = Request(page, headers={'User-Agent': UA, 'Accept': 'text/html,application/xhtml+xml'})
    try:
        if proxy:
            response = build_opener(ProxyHandler({'http': proxy, 'https': proxy})).open(req, timeout=REDDIT_EMBED_TIMEOUT)
        else:
            response = urlopen(req, timeout=REDDIT_EMBED_TIMEOUT)
        with response:
            body = response.read(3_000_000).decode('utf-8', 'replace')
    except Exception as error:
        print('reddit embed:', type(error).__name__, str(error)[:120], flush=True)
        return None
    return parse_reddit_embed(body, quality)


def parse_reddit_embed(body, quality):
    title = ''
    heading = re.search(r'<h1[^>]*>(.*?)</h1>', body or '', re.S)
    if heading:
        title = html.unescape(re.sub(r'<[^>]+>', '', heading.group(1))).strip()[:140]
    packed = re.search(r'packaged-media-json="([^"]*)"', body or '')
    if not packed:
        return {'title': title, 'medias': [], 'duration': 0}
    try:
        data = json.loads(html.unescape(packed.group(1)))
    except ValueError:
        return {'title': title, 'medias': [], 'duration': 0}
    mp4s = (data or {}).get('playbackMp4s') or {}
    perms = [p for p in mp4s.get('permutations') or [] if ((p.get('source') or {}).get('url') or '').startswith('http')]
    try:
        cap = int(quality)
    except (TypeError, ValueError):
        cap = 0
    def short_side(perm):
        width, height = _reddit_height(perm)
        return min(width, height) if width and height else (height or width)
    allowed = [p for p in perms if not cap or short_side(p) <= cap] or sorted(perms, key=short_side)[:1]
    if not allowed:
        return {'title': title, 'medias': [], 'duration': 0}
    best = max(allowed, key=short_side)
    try:
        duration = int(mp4s.get('duration') or 0)
    except (TypeError, ValueError):
        duration = 0
    return {'title': title, 'medias': [best['source']['url']], 'duration': duration}


def _reddit_plan(url, quality, proxy=None, match_filter=None):
    """A plan, {} when the post was read and has no video, None when the embed page could not be read."""
    found = reddit_embed(url, quality, proxy)
    if found is None:
        return None
    if not found['medias']:
        return {}
    if match_filter and found['duration']:
        reason = match_filter({'duration': found['duration']})
        if reason:
            raise RuntimeError(reason)
    assets = [{'name': _reddit_name(media, index), 'upstream': media, 'size': 0}
              for index, media in enumerate(found['medias'], 1)]
    return _finish(found['title'], assets, url, proxy, {'duration': found['duration']})


def _reddit_name(media, index):
    path = urlparse(media).path.strip('/').split('/')
    stem = path[0] if path and path[0] else f'reddit-{index:02d}'
    return f'{stem}.mp4'


def plan(url, quality, photos_too, proxy=None, cookies=None, match_filter=None):
    """-> {title, assets:[{name, upstream, delivery, size}]}. Raises when nothing can be found."""
    reddit_page = False
    if quality != 'audio' and REDDIT_POST_RE.match(url or ''):
        found = _reddit_plan(url, quality, proxy, match_filter)
        if found and found.get('assets'):
            return found
        reddit_page = found is not None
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
    info = meta.pop('info', None) if needs_server else None
    if needs_server and quality == 'audio':
        return _keep_info({'title': title, 'delivery': 'server', 'assets': [], 'reason': 'mp3',
                           'duration': meta.get('duration') or 0, 'bytes': meta.get('bytes') or 0}, info)
    if needs_server and not assets:
        return _keep_info({'title': title, 'delivery': 'server', 'assets': [], 'reason': 'merge',
                           'duration': meta.get('duration') or 0, 'bytes': meta.get('bytes') or 0}, info)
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
        assets = _readable(assets, url, proxy, keep_unreadable=True)
        return _keep_info({'title': title, 'delivery': 'mixed', 'assets': assets, 'reason': 'merge', 'server_video': True,
                           'duration': meta.get('duration') or 0, 'bytes': meta.get('bytes') or 0}, info)
    if not assets:
        if reddit_page:
            raise RuntimeError('This Reddit post has no video. Reddit shows its pictures and text only to '
                               'logged-in visitors on our server, so only Reddit video posts can be downloaded.')
        if video_error:
            raise video_error
        raise RuntimeError('Nothing to download was found in this post.')
    return _finish(title, assets, url, proxy, meta)


def _finish(title, assets, url, proxy, meta=None):
    meta = meta or {}
    assets = _readable(assets, url, proxy)
    kinds = {asset['delivery'] for asset in assets}
    if len(kinds) == 1:
        delivery = next(iter(kinds))
    elif 'server' in kinds:
        delivery = 'server'
    else:
        delivery = 'mixed'
    return {'title': title, 'delivery': delivery, 'assets': assets, 'reason': '',
            'duration': meta.get('duration') or 0, 'bytes': meta.get('bytes') or 0}


def _readable(assets, page_url, proxy=None, keep_unreadable=False):
    """Set each asset's delivery. A file nothing can read is dropped, so the post is not marked done for it."""
    # One check per host is enough; the rest of a carousel shares it.
    seen = {}
    kept = []
    for asset in assets:
        host = _host(asset['upstream'])
        if host not in seen:
            seen[host] = (_deliver(asset, page_url, proxy), asset)
        else:
            first = seen[host][1]
            for key in ('headers', 'proxy_ok'):
                if key in first and key not in asset:
                    asset[key] = first[key]
        delivery = seen[host][0]
        if delivery is None and keep_unreadable:
            delivery = 'tunnel'
        if delivery is None:
            continue
        asset['delivery'] = delivery
        kept.append(asset)
    if not kept and assets:
        status = next((a.get('refused') for a in assets if a.get('refused')), 0)
        reason = f' (HTTP {status})' if status else ''
        raise RuntimeError(f'The site refused to send this file to our server{reason}. Try again later.')
    return kept


def _keep_info(result, info):
    if info:
        result['info'] = info
    return result


def _delivery_for(url):
    cors_ok, cross_ip = access(url)
    return classify(cors_ok, False, _forced(url), cross_ip)
