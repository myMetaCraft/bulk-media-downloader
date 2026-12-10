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
from urllib.parse import unquote, urlparse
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


def _probe(url, headers=None, proxy=None, timeout=20, use_range=True):
    """(HTTP status or 0, CORS allowed, readable) for the first KB of one media URL."""
    sent = {
        'User-Agent': UA,
        'Origin': 'https://bulkmediadownloader.com',
    }
    if use_range:
        sent['Range'] = 'bytes=0-1023'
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


def _safe_filename(name, fallback='file'):
    """A ZIP-safe file name: no separators or control characters, Unicode kept."""
    cleaned = ''.join('_' if ch in '\\/:*?"<>|' or ord(ch) < 32 else ch for ch in (name or ''))
    cleaned = cleaned.strip(' .') or fallback
    return cleaned[:180]


def _opaque_stem(stem):
    """True for a long CDN token that should not be shown as a file name."""
    if not stem or ' ' in stem:
        return False
    compact = re.sub(r'[^A-Za-z0-9]', '', stem)
    if len(stem) >= 40:
        return True
    if len(compact) >= 16 and all(ch in '0123456789abcdefABCDEF' for ch in compact):
        return True
    letters = [ch for ch in compact if ch.isalpha()]
    vowels = sum(ch.lower() in 'aeiou' for ch in letters)
    if len(stem) >= 24 and letters and vowels / len(letters) <= 0.2:
        return True
    return False


def _file_label(url, index, ext):
    host = _host(url or '')
    if 'fbcdn.' in host or host.endswith('facebook.com'):
        label = 'facebook'
    elif 'cdninstagram.' in host or 'instagram.' in host:
        label = 'instagram'
    else:
        label = (host.split('.')[0] if host else 'file') or 'file'
    return f'{label}-{int(index):02d}.{ext or "bin"}'


def _name_from_url(url, index, fallback_ext):
    path = urlparse(url).path
    base = os.path.basename(unquote(path)).split('?')[0]
    base = _safe_filename(base, '')
    if not base or '.' not in base:
        return _file_label(url, index, fallback_ext or 'bin')
    stem, _, ext = base.rpartition('.')
    if _opaque_stem(stem):
        return _file_label(url, index, ext or fallback_ext or 'bin')
    return base


def title_from_url(url):
    """A short human title when the extractor left the post title empty."""
    parts = urlparse(url or '')
    host = _host(url or '')
    path = unquote(parts.path or '').strip('/')
    if host.endswith('wikimedia.org') or host.endswith('wikipedia.org'):
        name = path.split('/')[-1] if path else ''
        if name.lower().startswith('file:'):
            name = name[5:]
        return name.replace('_', ' ').strip()[:140]
    if host.endswith('imgur.com'):
        name = path.split('/')[-1] if path else ''
        stem = name.rsplit('.', 1)[0] if name else ''
        return (f'Imgur {stem}' if stem else 'Imgur')[:140]
    if host.endswith('flickr.com') or host == 'flic.kr':
        found = re.search(r'/photos/[^/]+/(\d+)', '/' + path)
        return f'Flickr {found.group(1)}' if found else 'Flickr photo'
    if 'pinterest.' in host or host.endswith('pin.it'):
        found = re.search(r'/pin/(\d+)', '/' + path)
        return f'Pinterest pin {found.group(1)}' if found else 'Pinterest pin'
    if host.endswith('reddit.com') or host.endswith('redd.it'):
        slug = path.rstrip('/').split('/')[-1] if path else ''
        if slug and slug not in ('comments',) and not re.fullmatch(r'[a-z0-9]{5,8}', slug):
            return slug.replace('_', ' ')[:140]
    name = path.split('/')[-1] if path else ''
    if name and '.' in name:
        return unquote(name.rsplit('.', 1)[0]).replace('_', ' ').strip()[:140]
    return ''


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
        raise RuntimeError(f'This video is longer than {mins} minutes. The free limit on this website is {mins} minutes.')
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


def watermark_only(error):
    """True when the lookup failed because TikTok offered only the watermarked copy (see engine.tiktok_format_selector)."""
    return 'only with the tiktok watermark' in str(error or '').lower()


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


FACEBOOK_NOT_A_POST = ('This Facebook link is not a public video, reel or post (or the file link has expired). '
                       'Open the post itself and paste its link.')
FACEBOOK_POST_WORDS = ('/videos/', '/video/', '/reel', '/watch', '/posts/', '/share/', '/photo', '/permalink',
                       '/story', '/groups/', 'fb.watch', 'v=', 'fbid=')


def _facebook_not_a_post(url):
    """True for a Facebook address that is a profile, a saved list, or an expired CDN file, not a post."""
    parts = urlparse(url or '')
    host = (parts.hostname or '').lower()
    if host.endswith('fbcdn.net'):
        return True
    if not host.endswith('facebook.com'):
        return False
    target = (parts.path + '?' + parts.query).lower()
    return not any(word in target for word in FACEBOOK_POST_WORDS)


FACEBOOK_NO_FILE = 'This Facebook live video has ended and no downloadable file was published.'


def _facebook_no_formats(error):
    text = str(error or '').lower()
    return 'no video formats' in text or 'no formats found' in text


def video_choice(url, quality, proxy=None, match_filter=None, cookies=None, clients=None, format_override=None,
                 source_address=None, notes=None):
    """-> (title, [file records], needs_server_merge, meta). Raises the yt-dlp error.

    meta['info'] is the lookup itself when the server has to save the video, so the download does not
    look the post up a second time. source_address binds every request of this lookup to one local
    address (a rotated IPv6 address for YouTube). notes (a dict) gets 'reduced' when a long video is
    saved at the small size.
    """
    import engine
    from yt_dlp import YoutubeDL
    item = {'url': url, 'platform': engine.platform(url), 'title': '', 'error': '', 'percent': 0, 'files': []}
    if clients:
        item['yt_clients'] = list(clients)
    overrides = {}
    if proxy:
        overrides['proxy'] = proxy
    if source_address and not proxy:
        overrides['source_address'] = source_address
    if match_filter:
        overrides['match_filter'] = match_filter
    # A video over the length limit is refused by the filter and yt-dlp then returns nothing. Keep the reason
    # so the visitor is told "longer than 60 minutes" instead of "nothing to download".
    refusals = []
    if match_filter:
        inner = match_filter

        def match_filter(info, incomplete=False, _inner=inner):
            reason = _inner(info, incomplete=incomplete)
            if reason:
                refusals.append(reason)
            return reason

    def build(q):
        opts = engine._options(q if q != 'audio' else 'audio', '/tmp', item, [], engine._Log(item), overrides or None)
        # Anonymous first. A cookies file is added only by the caller on the fallback attempt.
        opts.pop('cookiefile', None)
        if cookies and os.path.isfile(cookies):
            opts['cookiefile'] = cookies
        opts['skip_download'] = True
        opts['simulate'] = True
        if format_override:
            opts['format'] = format_override
            opts.pop('format_sort', None)
        if match_filter:
            opts['match_filter'] = match_filter
        return opts

    def retry_kwargs():
        return {'source_address': source_address, 'notes': notes}

    with YoutubeDL(build(quality)) as ydl:
        try:
            raw = engine.safe_deepcopy(ydl.extract_info(engine.ytdlp_url(url), download=False, process=False) or {})
            if engine.is_collection_info(raw):
                raise RuntimeError(engine.COLLECTION_MESSAGE)
            saved = engine.safe_deepcopy(raw)
            use, reduced = engine.long_video_quality(quality, raw.get('duration'))
            if reduced and not format_override:
                item['reduced'] = True
                if notes is not None:
                    notes['reduced'] = int(use)
                with YoutubeDL(build(use)) as small:
                    info = small.process_ie_result(raw, download=False) or {}
            else:
                info = ydl.process_ie_result(raw, download=False) or {}
        except Exception as error:
            if str(error) == engine.COLLECTION_MESSAGE:
                raise
            if not clients and engine.youtube_retry_clients(item, error):
                return video_choice(url, quality, proxy, match_filter, cookies, clients=engine.YOUTUBE_FALLBACK_CLIENTS,
                                    **retry_kwargs())
            if (not format_override and 'requested format is not available' in str(error).lower()
                    and item['platform'] not in ('youtube', 'facebook', 'tiktok')):
                # Every format is taller than the cap (Imgur gives one 854x918 file, with no audio track).
                # The smallest one comes closest to the cap, so it is served instead of an error.
                print(f"format fallback: {url} quality={quality} -> smallest available", flush=True)
                return video_choice(url, quality, proxy, match_filter, cookies, clients, format_override='wv*+wa/wv*/w/b',
                                    **retry_kwargs())
            if item['platform'] == 'facebook' and _facebook_no_formats(error):
                raise RuntimeError(FACEBOOK_NO_FILE) from error
            raise
        if refusals:
            raise RuntimeError(str(refusals[-1]))
        title = str(info.get('title') or item.get('title') or '')[:140]
        if item['platform'] == 'tiktok' and quality != 'audio' and engine.tiktok_watermarked(info):
            # Belt and braces: the selector never picks it, but a watermarked file must never leave this server.
            raise RuntimeError(engine.TIKTOK_WATERMARK_MESSAGE)
        print(f"format choice: {url} platform={item['platform']} quality={quality} chosen={info.get('format_id')} "
              f"ext={info.get('ext')} protocol={info.get('protocol')} height={info.get('height')} "
              f"formats={len(info.get('formats') or [])}", flush=True)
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
            # Ended lives and some posts only expose other progressive or DASH/HLS formats.
            formats = list(info.get('formats') or [])
            try:
                cap = int(quality) if quality != 'audio' else 0
            except (TypeError, ValueError):
                cap = 0
            progressive = []
            for entry in formats:
                record = _media_record(ydl, entry)
                if not record:
                    continue
                try:
                    height = int(entry.get('height') or 0)
                except (TypeError, ValueError):
                    height = 0
                progressive.append((height, record, entry))
            if progressive:
                allowed = [row for row in progressive if not cap or not row[0] or row[0] <= cap] or progressive
                best = max(allowed, key=lambda row: row[0])
                return title, [best[1]], False, _choice_meta(info, [best[2]])
            if _streamed(info) or any(
                _streamed(entry) or (entry.get('protocol') or '').startswith(('m3u8', 'http_dash', 'dash'))
                or entry.get('manifest_url') for entry in formats
            ):
                return title, [], True, _with_info(_choice_meta(info, [info]), saved)
            raise RuntimeError(FACEBOOK_NO_FILE)
        requested = [entry for entry in (info.get('requested_formats') or []) if entry]
        if len(requested) > 1 or quality == 'audio' or item['platform'] == 'youtube':
            # YouTube file addresses carry the IP that looked them up (a rotated IPv6 address or the proxy),
            # so a browser cannot read them: the server saves the file with the same address.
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
    """A Reddit post without a login: the public embed page (embed.reddit.com) lists the files.

    www.reddit.com and its .json API answer this server's address with a 403 and yt-dlp then says
    "Account authentication is required". The embed page carries packaged-media.redd.it MP4s
    and, in its tracking data, i.redd.it image and gallery URLs.
    -> {'title', 'medias', 'duration', 'kind'} or None when the page could not be read.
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


def _reddit_posts(body):
    posts = []
    for match in re.finditer(r'data-faceplate-tracking-context="([^"]+)"', body or ''):
        try:
            data = json.loads(html.unescape(match.group(1)))
        except ValueError:
            continue
        post = (data or {}).get('post') or {}
        if post:
            posts.append(post)
    return posts


def _is_reddit_image(url):
    host = _host(url or '')
    if host in ('v.redd.it', 'packaged-media.redd.it') or host.endswith('packaged-media.redd.it'):
        return False
    if host in ('i.redd.it', 'preview.redd.it', 'external-preview.redd.it', 'i.redditmedia.com', 'preview.redditmedia.com'):
        return True
    path = urlparse(url or '').path.lower()
    return host.endswith('.redd.it') and path.endswith(('.jpg', '.jpeg', '.png', '.webp', '.gif', '.avif'))


def _reddit_image_id(url):
    """The stable file id (57ee6os2c4vh1.jpeg), shared by the original and preview copies."""
    name = unquote(urlparse(url or '').path).rsplit('/', 1)[-1].split('?')[0].lower()
    found = re.search(r'(?:^|[-_])([a-z0-9]{10,15}\.(?:jpe?g|png|webp|gif|avif))$', name)
    return found.group(1) if found else name


def _reddit_image_rank(url):
    host = _host(url or '')
    if host == 'i.redd.it':
        return 0
    if host == 'preview.redd.it':
        return 1
    return 2


def _reddit_images(body, posts):
    """One URL per picture: the i.redd.it original when it is listed, otherwise a preview."""
    best = {}

    def add(address):
        address = html.unescape(address or '').strip().split('#')[0]
        address = re.split(r'["\'<>{}]', address, maxsplit=1)[0].rstrip('.,);')
        if not address.startswith('http') or not _is_reddit_image(address):
            return
        ident = _reddit_image_id(address)
        current = best.get(ident)
        if current is None or _reddit_image_rank(address) < _reddit_image_rank(current):
            best[ident] = address

    for post in posts:
        add(post.get('url') or '')
    for match in re.finditer(
            r'https://(?:i\.redd\.it|preview\.redd\.it|external-preview\.redd\.it|i\.redditmedia\.com)/[^\s"\'<>\\]+',
            body or '', re.I):
        add(match.group(0))
    # Keep first-seen image order (the original post URL first, then any extra gallery ids).
    return list(best.values())


def parse_reddit_embed(body, quality):
    title = ''
    heading = re.search(r'<h1[^>]*>(.*?)</h1>', body or '', re.S)
    if heading:
        title = html.unescape(re.sub(r'<[^>]+>', '', heading.group(1))).strip()[:140]
    posts = _reddit_posts(body)
    kind = next((post.get('type') for post in posts if post.get('type')), '') or ''
    post_url = next((post.get('url') for post in posts if post.get('url')), '') or ''
    removed = 'removed_by_moderator' in (post_url or '') or 'removed_by_moderator' in (body or '')
    packed = re.search(r'packaged-media-json="([^"]*)"', body or '')
    if packed:
        try:
            data = json.loads(html.unescape(packed.group(1)))
        except ValueError:
            data = None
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
        if allowed:
            best = max(allowed, key=short_side)
            try:
                duration = int(mp4s.get('duration') or 0)
            except (TypeError, ValueError):
                duration = 0
            return {'title': title, 'medias': [best['source']['url']], 'duration': duration,
                    'kind': 'video', 'link_url': post_url, 'removed': removed}
    images = _reddit_images(body, posts)
    if images:
        return {'title': title, 'medias': images, 'duration': 0,
                'kind': kind or 'image', 'link_url': post_url, 'removed': removed}
    return {'title': title, 'medias': [], 'duration': 0, 'kind': kind, 'link_url': post_url, 'removed': removed}


def _reddit_empty_message(found):
    kind = (found or {}).get('kind') or ''
    if (found or {}).get('removed') or 'removed_by_moderator' in ((found or {}).get('link_url') or ''):
        return 'This Reddit post is not available: it was removed.'
    if kind == 'image' or kind == 'gallery':
        return 'This Reddit post has pictures, but they could not be downloaded.'
    if kind == 'link':
        return 'This Reddit post is a link to another site, not a downloadable video or image.'
    if kind == 'text':
        return 'This Reddit post is text only, with no downloadable video or image.'
    if kind:
        return 'Nothing to download was found in this Reddit post.'
    return 'This Reddit post could not be read, or it is not available.'


def _reddit_plan(url, quality, proxy=None, match_filter=None):
    """A plan, a marker when the post was read with no file, or None when the embed page could not be read."""
    found = reddit_embed(url, quality, proxy)
    if found is None:
        return None
    if not found['medias']:
        if found.get('kind') == 'video':
            return {}
        return {'_reddit_empty': True, 'kind': found.get('kind') or '', 'title': found.get('title') or '',
                'link_url': found.get('link_url') or '', 'removed': found.get('removed') or False}
    if match_filter and found['duration']:
        reason = match_filter({'duration': found['duration']})
        if reason:
            raise RuntimeError(reason)
    assets = [{'name': _reddit_name(media, index), 'upstream': media, 'size': 0}
              for index, media in enumerate(found['medias'], 1)]
    return _finish(found['title'], assets, url, proxy, {'duration': found['duration']})


def _reddit_name(media, index):
    path = unquote(urlparse(media).path).strip('/').split('/')
    base = path[-1] if path else ''
    if '.' in base:
        return _safe_filename(base.split('?')[0], f'reddit-{index:02d}')
    stem = path[0] if path and path[0] else f'reddit-{index:02d}'
    return f'{stem}.mp4'


def _is_pinterest(url):
    host = _host(url or '')
    return 'pinterest.' in host or host.endswith('pin.it')


PIN_IMAGE_RE = re.compile(
    r'https://i\.pinimg\.com/(originals|736x)/[0-9a-f]{2}/[0-9a-f]{2}/[0-9a-f]{2}/[0-9a-f]+\.(?:jpe?g|png|webp)',
    re.I)
PIN_VIDEO_RE = re.compile(r'https://v[0-9]*\.pinimg\.com/videos/[^"\s<>\\]+\.mp4', re.I)


def _pinterest_videos(body, quality):
    found = []
    for match in PIN_VIDEO_RE.finditer(body or ''):
        address = html.unescape(match.group(0).rstrip('.,);'))
        if address.startswith('http') and address not in found:
            found.append(address)
    if not found:
        return []
    try:
        cap = int(quality) if quality and quality != 'audio' else 0
    except (TypeError, ValueError):
        cap = 0

    def score(address):
        width = re.search(r'_(\d+)w\.mp4', address)
        width = int(width.group(1)) if width else 0
        if cap and width > cap:
            width = 0
        compatible = 0 if 'hevc' in address.lower() else 1
        return (compatible, width)

    return [max(found, key=score)]


def _pinterest_images(body):
    by_id = {}
    for match in PIN_IMAGE_RE.finditer(body or ''):
        address = match.group(0)
        kind = match.group(1).lower()
        ident = address.rsplit('/', 1)[-1].lower()
        prev = by_id.get(ident)
        if not prev or kind == 'originals':
            by_id[ident] = address
    originals = [address for address in by_id.values() if '/originals/' in address]
    return originals or list(by_id.values())


def _pinterest_plan(url, quality, proxy=None):
    """Files listed on the public pin page when yt-dlp or gallery-dl cannot get them."""
    if not _is_pinterest(url):
        return None
    req = Request(url, headers={'User-Agent': UA, 'Accept': 'text/html,application/xhtml+xml'})
    try:
        if proxy:
            response = build_opener(ProxyHandler({'http': proxy, 'https': proxy})).open(req, timeout=20)
        else:
            response = urlopen(req, timeout=20)
        with response:
            body = response.read(3_000_000).decode('utf-8', 'replace')
    except Exception as error:
        print('pinterest page:', type(error).__name__, flush=True)
        return None
    title = ''
    heading = re.search(r'<title>([^<]+)', body or '')
    if heading:
        title = html.unescape(heading.group(1)).strip()
        title = re.sub(r'\s*\|\s*Pinterest.*$', '', title, flags=re.I)
        if ' | ' in title:
            title = title.split(' | ', 1)[0].strip()
        title = title[:140]
    medias = _pinterest_videos(body, quality) or _pinterest_images(body)
    if not medias:
        return None
    fallback_ext = 'mp4' if medias and '.mp4' in medias[0].lower() else 'jpg'
    assets = [{'name': _name_from_url(media, index, fallback_ext), 'upstream': media, 'size': 0}
              for index, media in enumerate(medias, 1)]
    return {'title': title, 'assets': assets}


# ------------------------------------------------------------------ X (Twitter) fallback
X_STATUS_RE = re.compile(r'^https?://(?:www\.|mobile\.)?(?:x|twitter|fxtwitter|vxtwitter)\.com/[^/?#]+/status(?:es)?/(\d+)'
                         r'(?:/(video|photo)/(\d+))?', re.I)
X_FALLBACK_API = 'https://api.fxtwitter.com/i/status/{id}'
FALLBACK_UA = 'BulkMediaDownloader/1.0 (+https://bulkmediadownloader.com)'


def _x_variant_pick(video, cap):
    """The best MP4 of one X video that fits the quality cap (by the shorter side, so tall videos are not penalised)."""
    rows = []
    for fmt in video.get('formats') or []:
        address = fmt.get('url') or ''
        if (fmt.get('container') or '').lower() != 'mp4' or not address:
            continue
        m = re.search(r'/(\d{2,5})x(\d{2,5})/', address)
        side = min(int(m.group(1)), int(m.group(2))) if m else 0
        rows.append((side, int(fmt.get('bitrate') or 0), address))
    if not rows and video.get('url') and '.mp4' in video['url']:
        return video['url']
    if not rows:
        return ''
    fits = [r for r in rows if not cap or not r[0] or r[0] <= cap]
    pool = fits or [min(rows)]
    return max(pool, key=lambda r: (r[0], r[1]))[2]


def _x_plan(url, quality, photos_too, fetch=None):
    """Media of an X post from the public FixTweet API, for posts yt-dlp cannot read (sensitive posts, posts
    with several videos). -> {'title', 'assets'} or None. Deleted or private posts stay an error."""
    m = X_STATUS_RE.match(url or '')
    if not m or quality == 'audio':
        return None
    tweet_id, kind, index = m.group(1), (m.group(2) or '').lower(), int(m.group(3) or 0)
    try:
        if fetch:
            data = fetch(tweet_id)
        else:
            req = Request(X_FALLBACK_API.format(id=tweet_id), headers={'User-Agent': FALLBACK_UA, 'Accept': 'application/json'})
            with urlopen(req, timeout=15) as response:
                data = json.loads(response.read(2_000_000).decode('utf-8', 'replace'))
    except Exception as error:
        print('x fallback:', type(error).__name__, flush=True)
        return None
    tweet = (data or {}).get('tweet') or {}
    media = tweet.get('media') or {}
    try:
        cap = int(quality)
    except (TypeError, ValueError):
        cap = 0
    videos = [v for v in media.get('all') or [] if v.get('type') in ('video', 'gif')]
    photos = [v for v in media.get('all') or [] if v.get('type') == 'photo']
    if kind == 'video' and index:
        videos = videos[index - 1:index]
        photos = []
    elif kind == 'photo' and index:
        photos = photos[index - 1:index]
        videos = []
    addresses = [_x_variant_pick(v, cap) for v in videos]
    if photos_too or not addresses:
        for photo in photos:
            address = photo.get('url') or ''
            if address:
                if 'pbs.twimg.com' in address:
                    address += ('&' if '?' in address else '?') + 'name=orig'
                addresses.append(address)
    addresses = [a for a in addresses if a]
    if not addresses:
        return None
    title = re.sub(r'\s+', ' ', str(tweet.get('text') or '')).strip()
    title = re.sub(r'https?://\S+', '', title).strip()[:100] or str((tweet.get('author') or {}).get('screen_name') or 'X post')
    who = re.sub(r'[^\w.-]+', '', str((tweet.get('author') or {}).get('screen_name') or 'x'))[:30] or 'x'
    assets = []
    for i, a in enumerate(addresses, 1):
        ext = 'mp4' if '.mp4' in a else 'jpg'
        assets.append({'name': f'{who}-{tweet_id}-{i}.{ext}' if len(addresses) > 1 else f'{who}-{tweet_id}.{ext}',
                       'upstream': a, 'size': 0})
    print(f'x fallback: {url} -> {len(assets)} file(s)', flush=True)
    return {'title': title, 'assets': assets}


# ------------------------------------------------------------------ Wikimedia fallback
WIKI_HOST_RE = re.compile(r'(?:^|\.)(?:wikipedia|wikimedia)\.org$', re.I)


def _wikimedia_plan(url, fetch=None):
    """The original file of a Wikipedia/Commons file page through the MediaWiki API, with the identifying
    User-Agent Wikimedia asks for. Their pages answer a browser-like agent from a server with HTTP 429."""
    parts = urlparse(url or '')
    host = (parts.hostname or '').lower()
    if not WIKI_HOST_RE.search(host):
        return None
    m = re.match(r'^/wiki/([^/:]+:[^/]+)$', parts.path)
    title = unquote(m.group(1)) if m else ''
    if not title:
        from urllib.parse import parse_qs
        title = (parse_qs(parts.query).get('title') or [''])[0]
        if ':' not in title:
            return None
    try:
        from urllib.parse import urlencode
        api = f'https://{host}/w/api.php?' + urlencode({'action': 'query', 'format': 'json', 'prop': 'imageinfo',
                                                        'iiprop': 'url|mime', 'titles': title})
        if fetch:
            data = fetch(api)
        else:
            req = Request(api, headers={'User-Agent': FALLBACK_UA, 'Accept': 'application/json'})
            with urlopen(req, timeout=15) as response:
                data = json.loads(response.read(1_000_000).decode('utf-8', 'replace'))
    except Exception as error:
        print('wikimedia api:', type(error).__name__, flush=True)
        return None
    for page in ((data or {}).get('query') or {}).get('pages', {}).values():
        info = (page.get('imageinfo') or [{}])[0]
        address = info.get('url') or ''
        if address:
            return {'title': title.split(':', 1)[1].rsplit('.', 1)[0].replace('_', ' ')[:140],
                    'assets': [{'name': _name_from_url(address, 1, 'bin'), 'upstream': address, 'size': 0}]}
    return None


FLICKR_MEDIA_EXT = ('jpg', 'jpeg', 'png', 'webp', 'gif', 'avif', 'heic', 'mp4')


def _flickr_plan(url, proxy=None, source_address=None, limit=4, run=None):
    """The picture or video of one Flickr photo page, read with gallery-dl. yt-dlp's Flickr extractor asks
    Flickr's photos.getInfo API with an anonymous key, and that call now answers 502 for every photo and video;
    gallery-dl uses another public key and still gets the largest public size (or the 720p video file)."""
    if engine_platform(url) != 'flickr':
        return None
    cmd = [
        sys.executable, '-m', 'gallery_dl',
        '--quiet', '--no-input', '--no-colors', '--retries', '2', '--http-timeout', '25',
        '--range', f'1-{int(limit)}', '--filesize-min', '2k',
        '--filter', 'extension in (%s)' % ', '.join(repr(e) for e in FLICKR_MEDIA_EXT),
        '--get-urls',
    ]
    if proxy:
        cmd.extend(['--proxy', proxy])
    elif source_address:
        cmd.extend(['--source-address', source_address])
    cmd.append(url)
    try:
        result = (run or subprocess.run)(cmd, capture_output=True, text=True, timeout=90)
    except Exception as error:
        print('flickr gallery-dl:', type(error).__name__, flush=True)
        return None
    found = [line.strip() for line in (result.stdout or '').splitlines() if line.startswith('http')]
    found = [media for media in found if not _old_revision(media)][:limit]
    if not found:
        return None
    videos = [m for m in found if '.mp4' in m.split('?', 1)[0].lower()]
    medias = videos[:1] or found
    fallback_ext = 'mp4' if videos else 'jpg'
    return {'title': '', 'assets': [{'name': _name_from_url(media, index, fallback_ext), 'upstream': media, 'size': 0}
                                    for index, media in enumerate(medias, 1)]}


def engine_platform(url):
    import engine
    return engine.platform(url)


def plan(url, quality, photos_too, proxy=None, cookies=None, match_filter=None, source_address=None, notes=None):
    """-> {title, assets:[{name, upstream, delivery, size}]}. Raises when nothing can be found."""
    import engine
    url = engine.resolve_tiktok_short(url)
    reddit_page = False
    reddit_empty = None
    if quality != 'audio' and REDDIT_POST_RE.match(url or ''):
        found = _reddit_plan(url, quality, proxy, match_filter)
        if found and found.get('assets'):
            return found
        if found and found.get('_reddit_empty'):
            reddit_empty = found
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
            title, medias, needs_server, meta = _take(video_choice(url, quality, proxy, match_filter, cookies=None,
                                                                    source_address=source_address, notes=notes))
            video_error = None
            break
        except Exception as error:
            video_error = error
            needs_server = False
            medias = []
            # One short anonymous retry for Instagram's bare 400 before the account is used.
            # TikTok sometimes lists only the watermarked copy for one request; the next lookup usually has the clean files.
            if attempt or not (bad_request(error) or watermark_only(error)):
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
            title, medias, needs_server, meta = _take(video_choice(url, quality, proxy, match_filter, cookies=cookies,
                                                                    source_address=source_address, notes=notes))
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
        extra = _pinterest_plan(url, quality, proxy)
        if extra:
            title = title or extra.get('title') or ''
            assets = extra['assets']
    if not medias and not needs_server and engine.platform(url) in ('x', 'wikimedia'):
        # yt-dlp and gallery-dl found no video: sensitive X posts and posts with several videos, and Wikimedia
        # pages that answer a server with 429, still have their files in a public API.
        extra = _x_plan(url, quality, photos_too) if engine.platform(url) == 'x' else _wikimedia_plan(url)
        if extra and extra.get('assets'):
            title = title or extra.get('title') or ''
            assets = extra['assets']
            video_error = None
    if not assets and not needs_server and quality != 'audio' and engine_platform(url) == 'flickr':
        # yt-dlp's Flickr extractor fails (502) on photos and videos alike, and a video-only request never asked
        # gallery-dl for the picture: read the page's file with gallery-dl.
        extra = _flickr_plan(url, proxy, source_address)
        if extra and extra.get('assets'):
            title = title or extra.get('title') or ''
            assets = extra['assets']
            video_error = None
    if not assets:
        if reddit_empty:
            raise RuntimeError(_reddit_empty_message(reddit_empty))
        if reddit_page:
            raise RuntimeError('Nothing to download was found in this Reddit post.')
        if video_error:
            import engine
            if engine.platform(url) == 'facebook' and _facebook_no_formats(video_error):
                raise RuntimeError(FACEBOOK_NO_FILE) from video_error
            raise video_error
        raise RuntimeError('Nothing to download was found in this post.')
    try:
        return _finish(title, assets, url, proxy, meta)
    except RuntimeError as err:
        if 'refused to send' in str(err).lower() and _facebook_not_a_post(url):
            raise RuntimeError(FACEBOOK_NOT_A_POST) from err
        extra = _pinterest_plan(url, quality, proxy)
        if extra and extra.get('assets') and (
            'refused to send' in str(err).lower() or 'http 403' in str(err).lower()
        ):
            return _finish(title or extra.get('title') or '', extra['assets'], url, proxy, meta)
        raise


def _human_title(title, url, assets=None):
    text = (title or '').strip()
    if text and not text.lower().startswith(('http://', 'https://')):
        return text[:140]
    named = ''
    if assets:
        named = (assets[0].get('name') or '').strip()
        if named.lower().startswith(('http://', 'https://')):
            named = ''
    return (title_from_url(url) or named or text)[:140]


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
    return {'title': _human_title(title, url, assets), 'delivery': delivery, 'assets': assets, 'reason': '',
            'duration': meta.get('duration') or 0, 'bytes': meta.get('bytes') or 0}


def _verify_imgur(asset, page_url, proxy=None):
    """A 1 KB range request can succeed when a full GET later returns 502. Confirm without a Range header."""
    headers = asset.get('headers') or _browser_headers(page_url)
    tried = []
    for use in (None, proxy or PROBE_PROXY):
        if use in tried:
            continue
        tried.append(use)
        status, cors, ok = _probe(asset['upstream'], headers, use, use_range=False)
        if ok:
            asset['headers'] = headers
            if use:
                asset['proxy_ok'] = True
            return True
        if status:
            asset['refused'] = status
    return False


def _readable(assets, page_url, proxy=None, keep_unreadable=False):
    """Set each asset's delivery. A file nothing can read is dropped, so the post is not marked done for it."""
    # Check each URL. Files on the same CDN can still differ (one Pinimg original may 403).
    seen = {}
    host_hints = {}
    kept = []
    for asset in assets:
        upstream = asset['upstream']
        host = _host(upstream)
        if upstream not in seen:
            if host in host_hints:
                for key in ('headers', 'proxy_ok'):
                    if key in host_hints[host] and key not in asset:
                        asset[key] = host_hints[host][key]
            delivery = _deliver(asset, page_url, proxy)
            if delivery == 'tunnel' and host.endswith('imgur.com') and not _verify_imgur(asset, page_url, proxy):
                delivery = None
            seen[upstream] = delivery
            host_hints[host] = {key: asset[key] for key in ('headers', 'proxy_ok') if key in asset}
        delivery = seen[upstream]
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
