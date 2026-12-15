"""Downloads for Bulk Media Downloader.

Videos come through yt-dlp (Instagram, TikTok, YouTube and many more sites). Photos of Instagram posts come from the same
yt-dlp answer (the full-size picture of every slide); TikTok photo posts are read from the post's page.
Everything is fetched from the user's own connection, without logging in: only public posts.
"""
import copy, os, re, json, time, zipfile, threading, itertools, shutil, types
from concurrent.futures import ThreadPoolExecutor
from urllib.parse import parse_qsl, urlencode, urlsplit, urlunsplit

MAX_LINKS = 100
URL_RE = re.compile(r'https?://[^\s<>"\'`]+', re.I)
ANSI_RE = re.compile(r'\x1b\[[0-9;]*m')
# Invisible characters that chat apps and share sheets append to a pasted link.
ZERO_WIDTH_RE = re.compile('[\u200b\u200c\u200d\u2060\ufeff]')

INSTALL = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BIN = os.path.join(INSTALL, 'bin')

QUALITIES = {
    'best': 'Best quality',
    '1080': 'Up to 1080p',
    '720': 'Up to 720p',
    'audio': 'Audio only (MP3)',
}


def safe_deepcopy(obj, memo=None):
    """Deep-copy a yt-dlp info dict, including playlist `entries` that come back as a generator.

    copy.deepcopy() raises TypeError: cannot pickle 'generator' object, which used to fail a
    YouTube playlist link mid-batch. Generators are turned into lists so the copy can be processed
    again; other values fall back to copy.deepcopy.
    """
    if memo is None:
        memo = {}
    oid = id(obj)
    if oid in memo:
        return memo[oid]
    typ = type(obj)
    if typ is dict:
        out = {}
        memo[oid] = out
        for key, value in obj.items():
            out[key] = safe_deepcopy(value, memo)
        return out
    if typ is list:
        out = []
        memo[oid] = out
        out.extend(safe_deepcopy(value, memo) for value in obj)
        return out
    if typ is tuple:
        items = [safe_deepcopy(value, memo) for value in obj]
        return tuple(items)
    if typ is types.GeneratorType:
        return [safe_deepcopy(value, memo) for value in obj]
    try:
        return copy.deepcopy(obj)
    except Exception:
        return obj

IMAGE_EXT = {'image/jpeg': '.jpg', 'image/jpg': '.jpg', 'image/png': '.png', 'image/webp': '.webp', 'image/heic': '.heic', 'image/avif': '.avif'}
UA = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36'


# Share links add these. They are not part of the post address.
_TRACKING_KEYS = {
    'igsh', 'igshid', 'ig_rid', 'ig_cache_key', 'fbclid', 'gclid', 'mc_eid', 'mibextid',
    'si', 'feature', 'pp', 'ref', 'ref_src', 'ref_url',
}


def _host(url):
    host = (urlsplit(url).hostname or '').lower()
    return host[4:] if host.startswith('www.') else host


MOBILE_HOSTS = {
    'm.facebook.com': 'www.facebook.com', 'mbasic.facebook.com': 'www.facebook.com',
    'touch.facebook.com': 'www.facebook.com', 'web.facebook.com': 'www.facebook.com',
    'mobile.facebook.com': 'www.facebook.com', 'free.facebook.com': 'www.facebook.com',
    'mobile.twitter.com': 'x.com', 'm.twitter.com': 'x.com', 'mobile.x.com': 'x.com',
    'm.youtube.com': 'www.youtube.com', 'm.vk.com': 'vk.com', 'm.imgur.com': 'imgur.com',
}


def desktop_link(url):
    """A mobile host (m.facebook.com and similar) becomes the normal desktop host before the lookup."""
    try:
        parts = urlsplit(url)
    except ValueError:
        return url
    host = (parts.hostname or '').lower()
    new = MOBILE_HOSTS.get(host)
    if not new:
        return url
    return urlunsplit((parts.scheme or 'https', new, parts.path, parts.query, parts.fragment))


def clean_link(url):
    """Drop tracking query parameters. An Instagram shortcode lives in the path, so share params go too."""
    url = desktop_link(url)
    parts = urlsplit(url)
    host = _host(url)
    instagram = host.endswith('instagram.com') or host == 'instagr.am'
    kept = []
    for key, value in parse_qsl(parts.query, keep_blank_values=True):
        name = key.lower()
        if instagram:
            if name == 'img_index':
                kept.append((key, value))
            continue
        if name in _TRACKING_KEYS or name.startswith('utm_') or name.startswith('ig_'):
            continue
        kept.append((key, value))
    return urlunsplit((parts.scheme, parts.netloc, parts.path, urlencode(kept), '' if instagram else parts.fragment))


# ------------------------------------------------------------------ links
def links_in(text, limit=None):
    """Every link in the pasted text, once each, in order (at most MAX_LINKS, or limit)."""
    out, seen = [], set()
    text = ZERO_WIDTH_RE.sub('', text or '')
    for m in URL_RE.finditer(text):
        url = clean_link(m.group(0).rstrip('.,;:!?)]}>'))
        key = url.split('#')[0]
        if key not in seen:
            seen.add(key)
            out.append(url)
    return out[: MAX_LINKS if limit is None else limit]


# Every video is pasted on its own. A link to a collection (a playlist, channel, profile, user page,
# hashtag or sound page, showcase, set, board...) is refused on its own row instead of being walked.
# A post with several videos or photos (an X post, an Instagram carousel, an Imgur album) is one post,
# not a collection, and still saves everything in it. A watch?v=...&list=... link saves that one video.
COLLECTION_MESSAGE = "Collections aren't supported. Paste each video link separately."
_YT_ID_RE = re.compile(r'^[0-9A-Za-z_-]{11}$')
_YT_PATH_ID_RE = re.compile(r'/(?:shorts|embed|live|v)/([0-9A-Za-z_-]{11})(?:/|$)', re.I)


class TooManyLinks(ValueError):
    """More pasted links than the job cap."""


def youtube_video_id(url):
    """The 11-character video id if this URL points at one video, else ''."""
    parts = urlsplit(url or '')
    host = (parts.hostname or '').lower()
    if not (host.endswith('youtube.com') or host.endswith('youtu.be') or host.endswith('youtube-nocookie.com')):
        return ''
    query = dict(parse_qsl(parts.query, keep_blank_values=True))
    video = query.get('v') or query.get('video_id') or ''
    if _YT_ID_RE.fullmatch(video):
        return video
    path = parts.path or ''
    if host.endswith('youtu.be'):
        seg = path.strip('/').split('/')[0] if path.strip('/') else ''
        if _YT_ID_RE.fullmatch(seg):
            return seg
    m = _YT_PATH_ID_RE.search(path)
    return m.group(1) if m else ''


def is_youtube_playlist_page(url):
    """True for an official playlist page (no video id). watch?v=...&list=... is False."""
    if platform(url) != 'youtube' or youtube_video_id(url):
        return False
    parts = urlsplit(url or '')
    path = (parts.path or '').lower()
    query = dict(parse_qsl(parts.query, keep_blank_values=True))
    if '/playlist' in path:
        return True
    # A bare ?list= on /watch or / without a video id is still a playlist page.
    if query.get('list'):
        return True
    return False


_IG_SINGLE = ('p', 'reel', 'reels', 'tv', 'share')
_IG_RESERVED = {'explore', 'accounts', 'about', 'developer', 'legal', 'direct', 'stories', 'web', 'api', 'graphql'}
_SC_LISTS = {'sets', 'tracks', 'likes', 'reposts', 'albums', 'popular-tracks', 'followers', 'following', 'comments',
             'spotlight', 'toptracks'}
_SC_RESERVED = {'discover', 'search', 'stream', 'charts', 'you', 'upload', 'stations', 'feed', 'tags', 'people'}
_X_RESERVED_SINGLE = ('i/broadcasts/', 'i/spaces/', 'i/web/status/')


def is_collection_link(url):
    """True when a link points at many videos or posts rather than one post."""
    parts = urlsplit(url or '')
    host = (parts.hostname or '').lower()
    host = host[4:] if host.startswith('www.') else host
    host = host[2:] if host.startswith('m.') else host
    path = parts.path or '/'
    segs = [s for s in path.split('/') if s]
    low = [s.lower() for s in segs]
    plat = platform(url)
    if plat == 'youtube':
        if youtube_video_id(url):
            return False
        if host.endswith('youtu.be'):
            return False   # malformed short link: let the lookup say what is wrong
        if low and low[0] in ('clip', 'post', 'attribution_link', 'redirect', 'oembed'):
            return False
        return True        # playlist, channel, @handle, /c/, /user/, search, feed, home
    if plat == 'tiktok':
        if is_tiktok_short(url) or host.startswith(('vm.', 'vt.')):
            return False
        if any(s in ('video', 'photo') for s in low) or (low and low[0] in ('embed', 'player', 'v')):
            return False
        if low and (low[0].startswith('@') or low[0] in ('tag', 'music', 'discover', 'search', 'channel', 'explore',
                                                        'collection', 'live', 'foryou', 'following')):
            return True
        return False
    if plat == 'instagram':
        if any(s in _IG_SINGLE and i + 1 < len(low) for i, s in enumerate(low)):
            return False   # /p/<id>, /reel/<id>, /reels/<id>, /tv/<id>, /share/<id>
        if low[:1] == ['stories']:
            # /stories/<user>/<id>/ is one story; /stories/<user>/ is all of them.
            return len(low) < 3
        if low[:2] == ['explore', 'tags'] or low[:2] == ['explore', 'locations']:
            return True
        if low and low[0] not in _IG_RESERVED:
            return True    # a profile, or its /reels/, /tagged/ or /saved/ tab
        return False
    if plat == 'x':
        if 'status' in low or 'statuses' in low:
            return False
        joined = '/'.join(low) + '/'
        if any(joined.startswith(p) for p in _X_RESERVED_SINGLE):
            return False
        return bool(low)   # a profile, its media tab, a list, a hashtag or a search
    if plat == 'vimeo':
        if host.startswith('player.'):
            return False
        if any(s.isdigit() and len(s) >= 5 for s in segs):
            return False
        return bool(low)   # showcase, album, channel, group, user page
    if plat == 'dailymotion':
        if host == 'dai.ly' or 'video' in low or 'embed' in low:
            return False
        return bool(low)   # playlist or user page
    if plat == 'pinterest':
        if host.endswith('pin.it') or 'pin' in low:
            return False
        return bool(low)   # a profile or a board
    if plat == 'reddit':
        if host.endswith('redd.it') or 'comments' in low or 'gallery' in low or (len(low) >= 4 and low[2] == 's'):
            return False
        return bool(low) and low[0] in ('r', 'u', 'user')
    if plat == 'flickr':
        if host.endswith('flic.kr'):
            return False
        if low[:1] == ['photos'] and len(low) >= 3 and low[2].isdigit():
            return False
        return low[:1] in (['photos'], ['groups'], ['people'], ['search'])
    if host.endswith('soundcloud.com'):
        if host.startswith('on.'):
            return False
        if not low or low[0] in _SC_RESERVED:
            return bool(low)
        if len(low) == 1:
            return True    # an artist page
        return low[1] in _SC_LISTS
    if host.endswith('imgur.com'):
        return low[:1] == ['user']
    if host.endswith('twitch.tv'):
        return not ('videos' in low and len(low) >= 2 and low[-1].isdigit()) and 'clip' not in low and not host.startswith('clips.')
    if host.endswith('bandcamp.com'):
        return 'track' not in low
    return False


# yt-dlp extractors that walk a list of videos. A post with several videos or photos comes back as a
# playlist too, from a post extractor (Twitter, Instagram, Imgur album, Reddit), so only these are refused.
COLLECTION_EXTRACTOR_RE = re.compile(
    r'(Playlist|Tab|Channel|User|Profile|Showcase|Search|Hashtag|Tag$|Music|Sound$|Collection|Board|Feed|'
    r'Subreddit|Likes|Favou?rites|Series|Season|Category|Stories|Set$|Sets$)', re.I)
COLLECTION_EXTRACTORS = {'vimeoalbum', 'bandcampalbum', 'soundcloudset', 'soundclouduser', 'soundcloudplaylist'}


def is_collection_info(info):
    """True when a yt-dlp lookup (process=False) is a list of videos from a collection extractor."""
    if not isinstance(info, dict) or info.get('_type') not in ('playlist', 'url', 'url_transparent'):
        return False
    if info.get('_type') != 'playlist':
        return False
    key = str(info.get('extractor_key') or info.get('ie_key') or info.get('extractor') or '')
    if key.lower().replace(':', '') in COLLECTION_EXTRACTORS:
        return True
    return bool(COLLECTION_EXTRACTOR_RE.search(key))


def expand_job_links(text, limit, lookup=None):
    """Pasted links, capped at `limit`. Collections are no longer expanded: each becomes one row that is
    refused with COLLECTION_MESSAGE. Raises TooManyLinks above the cap. Returns (links, notice)."""
    pasted = links_in(text, limit=limit + 1)
    if not pasted:
        return [], ''
    if len(pasted) > limit:
        raise TooManyLinks('too many links')
    return pasted, ''


TIKTOK_SHORT_HOSTS = ('vm.tiktok.com', 'vt.tiktok.com')


def is_tiktok_short(url):
    parts = urlsplit(url or '')
    host = (parts.hostname or '').lower()
    return host in TIKTOK_SHORT_HOSTS or (host in ('tiktok.com', 'www.tiktok.com') and parts.path.startswith('/t/'))


def resolve_tiktok_short(url, timeout=15):
    """The full tiktok.com address behind a vm./vt. short link, or the link itself when it cannot be read.

    gallery-dl and yt-dlp treat a short link as a redirect only, so a photo post behind it was never found.
    """
    url = ZERO_WIDTH_RE.sub('', url or '')
    if not is_tiktok_short(url):
        return url
    import urllib.request
    try:
        req = urllib.request.Request(url, headers={'User-Agent': UA}, method='GET')
        with urllib.request.urlopen(req, timeout=timeout) as r:
            final = r.geturl()
    except Exception as e:
        print('tiktok short link not resolved:', type(e).__name__, flush=True)
        return url
    parts = urlsplit(final)
    if (parts.hostname or '').lower().endswith('tiktok.com') and not is_tiktok_short(final) and '/@' in parts.path:
        return urlunsplit((parts.scheme, parts.netloc, parts.path, '', ''))
    return url


def platform(url):
    host = re.sub(r'^https?://', '', url.lower()).split('/')[0].split(':')[0]
    if host.endswith('instagram.com') or host == 'instagr.am':
        return 'instagram'
    if host.endswith('tiktok.com'):
        return 'tiktok'
    if host.endswith('youtube.com') or host.endswith('youtu.be') or host.endswith('youtube-nocookie.com'):
        return 'youtube'
    if host.endswith('twitter.com') or host == 'x.com' or host.endswith('.x.com'):
        return 'x'
    if host.endswith('facebook.com') or host.endswith('fb.watch') or host.endswith('fb.com'):
        return 'facebook'
    if host.endswith('vimeo.com'):
        return 'vimeo'
    if host.endswith('dailymotion.com') or host == 'dai.ly':
        return 'dailymotion'
    if 'pinterest.' in host or host.endswith('pin.it'):
        return 'pinterest'
    if host.endswith('reddit.com') or host in ('redd.it', 'v.redd.it') or host.endswith('.redd.it'):
        return 'reddit'
    if host.endswith('wikimedia.org') or host.endswith('wikipedia.org'):
        return 'wikimedia'
    if host.endswith('imgur.com'):
        return 'imgur'
    if host.endswith('flickr.com') or host.endswith('flic.kr'):
        return 'flickr'
    return 'other'


def batch_limit_message(max_job_bytes):
    """The sentence shown when one batch reaches the free size limit (MAX_JOB_BYTES)."""
    gb = max_job_bytes / 1_000_000_000
    label = f'{gb:g} GB' if gb >= 1 else f'{max_job_bytes // 1_000_000} MB'
    return f'This batch reached the free {label} size limit. Split the links into a smaller job.'


def friendly(msg):
    """yt-dlp's error -> one sentence a person understands."""
    msg = ANSI_RE.sub('', str(msg or '')).replace('ERROR: ', '').strip()
    m = msg.lower().replace('’', "'").replace('‘', "'")
    first = msg.splitlines()[0] if msg else 'Unknown error'
    # Our own RuntimeError sentences are already written for a person. Keep them.
    if first.startswith('This ') and 'ERROR:' not in first and not first.startswith('This content '):
        if 'free size limit' in m or 'reached the free' in m:
            if 'batch' in m or ' gb' in m:
                return first[:220] if first.startswith('This batch reached') else batch_limit_message(3_000_000_000)
            return first[:220]
        return first[:220]
    if 'traffic_exhausted' in m or 'traffic exhausted' in m:
        return 'Downloads from this site are paused for a short while on our side. Please try again later.'
    if 'rate-limit' in m or 'rate limit' in m or 'too many requests' in m or ' 429' in m:
        return 'The site is limiting downloads right now. Wait a few minutes and retry this link.'
    if 'sign in to confirm' in m and 'bot' in m:
        return 'YouTube asked to confirm you are not a bot. Wait a while and retry this link.'
    if 'sign in to confirm your age' in m or 'age-restricted' in m or 'age restricted' in m:
        return 'This video is age-restricted, so it needs a login. Only public videos can be downloaded.'
    if ('certain audiences' in m or "isn't available to everyone" in m or 'not available to everyone' in m
            or 'empty media response' in m):
        return 'Instagram blocked or restricted this post. Try again later, or use a public post that opens without logging in.'
    if ' 401' in m or m.startswith('401') or 'unauthorized' in m or 'password-protected' in m or 'password protected' in m:
        return 'This video is private or password-protected. Only public videos can be downloaded.'
    if 'private' in m or 'registered users' in m or 'logged-in' in m or 'logged in' in m or 'login required' in m or 'log in' in m or 'login' in m or 'cookies' in m:
        return 'This post is private or needs a login. Only public posts can be downloaded.'
    if 'unsupported url' in m:
        return 'This link is not supported. Use a link to a single post, reel or video.'
    if 'unavailable' in m or 'not available' in m or 'removed' in m or 'does not exist' in m or '404' in m:
        return 'This post is not available: deleted, private, or blocked in your country.'
    if 'no video' in m or 'no media' in m:
        return 'Nothing to download was found in this post.'
    if 'timed out' in m or 'connection' in m or 'network' in m or 'getaddrinfo' in m:
        return 'The connection failed. Check your internet and retry this link.'
    if 'max-filesize' in m or 'max filesize' in m or 'larger than max' in m or 'free size limit' in m or 'reached the free' in m:
        if 'batch' in m or ' gb' in m:
            return first[:220] if first.startswith('This batch') else batch_limit_message(3_000_000_000)
        return 'This file is larger than the free size limit.'
    return re.sub(r'^\[[^\]]+\]\s*[\w-]+:\s*', '', first)[:220]


# ------------------------------------------------------------------ folders
def downloads_dir():
    """The user's Downloads folder (wherever Windows keeps it)."""
    if os.name == 'nt':
        try:
            import ctypes, uuid
            from ctypes import wintypes
            guid = uuid.UUID('{374DE290-123F-4565-9164-39C4925E467B}')

            class GUID(ctypes.Structure):
                _fields_ = [('Data1', wintypes.DWORD), ('Data2', wintypes.WORD), ('Data3', wintypes.WORD), ('Data4', wintypes.BYTE * 8)]
            g = GUID(guid.fields[0], guid.fields[1], guid.fields[2], (wintypes.BYTE * 8).from_buffer_copy(guid.bytes[8:]))
            p = ctypes.c_wchar_p()
            if ctypes.windll.shell32.SHGetKnownFolderPath(ctypes.byref(g), 0, None, ctypes.byref(p)) == 0:
                path = p.value
                ctypes.windll.ole32.CoTaskMemFree(p)
                if path and os.path.isdir(path):
                    return path
        except Exception:
            pass
    return os.path.join(os.path.expanduser('~'), 'Downloads')


def default_folder():
    return os.path.join(downloads_dir(), 'Bulk Media Downloader')


def _new_batch_folder(base):
    stamp = time.strftime('%Y-%m-%d %H-%M')
    path = os.path.join(base, stamp)
    for n in itertools.count(2):
        if not os.path.exists(path):
            break
        path = os.path.join(base, f'{stamp} ({n})')
    os.makedirs(path)
    return path


# ------------------------------------------------------------------ batches
BATCHES = {}
_LOCK = threading.Lock()
_ids = itertools.count(1)
_POOL = ThreadPoolExecutor(max_workers=3, thread_name_prefix='dl')
_INSTAGRAM = ThreadPoolExecutor(max_workers=1, thread_name_prefix='ig')     # one Instagram post at a time: it limits anonymous visitors


def start(text, quality='best', folder=None, make_zip=False):
    """-> batch id; the downloads run in the background."""
    links = links_in(text)
    if not links:
        raise ValueError('No links found. Paste links that start with https://')
    quality = quality if quality in QUALITIES else 'best'
    base = folder or default_folder()
    os.makedirs(base, exist_ok=True)
    bid = str(next(_ids))
    batch = {'id': bid, 'created': time.time(), 'folder': _new_batch_folder(base), 'quality': quality, 'zip': bool(make_zip),
             'zip_path': None, 'zip_error': None, 'done': False,
             'items': [{'n': i, 'url': u, 'platform': platform(u), 'state': 'waiting', 'percent': 0, 'title': '', 'files': [], 'error': ''}
                       for i, u in enumerate(links)]}
    with _LOCK:
        BATCHES[bid] = batch
    for item in batch['items']:
        _queue(batch, item)
    return bid


def retry(bid, n):
    batch = BATCHES.get(bid)
    if not batch or not 0 <= n < len(batch['items']):
        raise ValueError('No such download')
    item = batch['items'][n]
    if item['state'] != 'failed':
        return
    item.update(state='waiting', percent=0, error='', files=[])
    batch['done'] = False
    _queue(batch, item)


def _queue(batch, item):
    pool = _INSTAGRAM if item['platform'] == 'instagram' else _POOL
    pool.submit(_run, batch, item)


def busy():
    return any(i['state'] in ('waiting', 'working') for b in list(BATCHES.values()) for i in b['items'])


def snapshot():
    with _LOCK:
        return [json.loads(json.dumps(b)) for b in sorted(BATCHES.values(), key=lambda b: -b['created'])]


def forget_finished():
    with _LOCK:
        for bid in [b['id'] for b in BATCHES.values() if b['done']]:
            BATCHES.pop(bid, None)


def known_path(path):
    """Is this a folder or file one of our batches made? (only those can be opened from the window)"""
    path = os.path.normcase(os.path.abspath(path))
    for b in BATCHES.values():
        roots = [b['folder']] + ([b['zip_path']] if b['zip_path'] else [])
        for r in roots:
            r = os.path.normcase(os.path.abspath(r))
            if path == r or path.startswith(r + os.sep):
                return True
    return False


def _run(batch, item):
    item['state'] = 'working'
    try:
        if item['platform'] == 'instagram':
            time.sleep(2)                               # gentle with Instagram: a short pause before each post
        _download(item, batch['quality'], batch['folder'])
        item['state'] = 'done' if item['files'] else 'failed'
        if item['files']:
            item['error'] = ''
        else:
            item['error'] = item['error'] or 'Nothing to download was found in this post.'
        item['percent'] = 100 if item['files'] else item['percent']
    except Exception as e:                              # one bad link never stops the others
        item['state'], item['error'] = 'failed', friendly(e)
        print('failed:', item['url'], '->', str(e)[:500], flush=True)
    finally:
        _finish_if_all_done(batch)


def _finish_if_all_done(batch):
    with _LOCK:
        if batch['done'] or any(i['state'] in ('waiting', 'working') for i in batch['items']):
            return
        batch['done'] = True
    if batch['zip'] and any(i['files'] for i in batch['items']):
        try:
            batch['zip_path'] = make_zip(batch['folder'])
        except Exception as e:
            batch['zip_error'] = f'The ZIP file could not be made: {e}'


def make_zip(folder):
    """All files of a batch in one ZIP next to its folder (stored, not compressed: videos do not get smaller)."""
    path = folder.rstrip('\\/') + '.zip'
    tmp = path + '.part'
    with zipfile.ZipFile(tmp, 'w', zipfile.ZIP_STORED, allowZip64=True) as z:
        for root, _, files in os.walk(folder):
            for f in sorted(files):
                full = os.path.join(root, f)
                z.write(full, os.path.relpath(full, folder))
    os.replace(tmp, path)
    return path


# ------------------------------------------------------------------ one link
VERBOSE = False
EXTRA_OPTS = {}          # the web server adds its limits here (largest file, longest video)


class _Log:
    """yt-dlp's messages: errors and warnings are kept (a warning may be the only reason a post had nothing to download)."""
    def __init__(self, item):
        self.item = item
        self.warnings = []

    def debug(self, msg):
        if VERBOSE:
            print(msg, flush=True)

    def info(self, msg):
        if VERBOSE:
            print(msg, flush=True)

    def warning(self, msg):
        self.warnings.append(str(msg))
        if VERBOSE:
            print('WARNING:', msg, flush=True)

    def error(self, msg):
        self.item['error'] = friendly(msg)
        if VERBOSE:
            print(msg, flush=True)


def _tool(name):
    """ffmpeg or deno: beside the app (Windows build) or on PATH (the web server image)."""
    for p in (os.path.join(BIN, name + '.exe'), os.path.join(BIN, name)):
        if os.path.isfile(p):
            return p
    return shutil.which(name)


# yt-dlp's own default client set (kept current by yt-dlp, with PO tokens from the bgutil plugin), then a
# second set for a video those refuse for a reason other than a bot check. No account cookies.
YOUTUBE_CLIENTS = [c.strip() for c in os.environ.get('YOUTUBE_CLIENTS', 'default').split(',') if c.strip()]
YOUTUBE_FETCH_POT = os.environ.get('YOUTUBE_FETCH_POT', 'always').strip()   # always / auto / never ('' = yt-dlp default)
YOUTUBE_FALLBACK_CLIENTS = [c.strip() for c in os.environ.get('YOUTUBE_FALLBACK_CLIENTS', 'tv_simply,mweb,web_safari').split(',') if c.strip()]

# Long videos: up to FULL_QUALITY_SECONDS a video keeps the asked quality (720p on the website). Longer ones,
# up to the hard length limit (3 hours on the website), are saved at LONG_VIDEO_HEIGHT to keep them small.
FULL_QUALITY_SECONDS = int(os.environ.get('FULL_QUALITY_SECONDS', '600') or 600)
LONG_VIDEO_HEIGHT = int(os.environ.get('LONG_VIDEO_HEIGHT', '360') or 360)
LONG_VIDEO_NOTE = f'Long video: saved at {LONG_VIDEO_HEIGHT}p to keep the file small.'


def long_video_quality(quality, duration):
    """-> (quality to use, reduced). Audio is never changed. A video over FULL_QUALITY_SECONDS goes to LONG_VIDEO_HEIGHT."""
    try:
        duration = float(duration or 0)
    except (TypeError, ValueError):
        duration = 0
    quality = str(quality or 'best')
    if quality == 'audio' or not FULL_QUALITY_SECONDS or duration <= FULL_QUALITY_SECONDS:
        return quality, False
    try:
        asked = int(quality)
    except (TypeError, ValueError):
        asked = 10 ** 6   # 'best'
    if asked <= LONG_VIDEO_HEIGHT:
        return quality, False
    return str(LONG_VIDEO_HEIGHT), True


def capped_format(height, missing_ok=False):
    """A yt-dlp format string capped on the short side of the picture.

    A vertical video (width < height) is capped on its width, any other on its height, so "up to 720p"
    means 720x1280 for a Short and 1280x720 for a landscape video. missing_ok keeps a format whose size
    is unknown (some sites never say); a known larger format is still refused.
    """
    op = '<=?' if missing_ok else '<='
    vertical = f'[aspect_ratio<1][width{op}{height}]'
    flat = f'[height{op}{height}]'
    return f'bv*{vertical}+ba/bv*{flat}+ba/b{vertical}/b{flat}'


VIMEO_RE = re.compile(r'^https?://(?:www\.)?vimeo\.com/(?:(?:channels/[^/?#]+|groups/[^/?#]+/videos)/)?(\d+)(?:/([0-9a-f]{6,}))?/?(?:[?#].*)?$', re.I)


def ytdlp_url(url):
    """The address yt-dlp should read for a pasted link.

    vimeo.com/<id> pages now answer anonymous lookups with "The web client only works when logged-in".
    The public player page (player.vimeo.com/video/<id>) still gives the same video without a login.
    """
    m = VIMEO_RE.match(url or '')
    if m:
        player = f'https://player.vimeo.com/video/{m.group(1)}'
        return player + (f'?h={m.group(2)}' if m.group(2) else '')
    return url


# ------------------------------------------------------------------ TikTok: never the watermarked copy
TIKTOK_WATERMARK_MESSAGE = ('This TikTok video came back only with the TikTok watermark, so it was not saved. '
                            'Please try again in a minute.')


def tiktok_watermarked(fmt):
    """True for the copy TikTok stamps with its logo and @name. yt-dlp calls it `download` (web page) or
    `download_addr` (app API) and labels it "watermarked". The clean copy is the player's own `play` file,
    which yt-dlp lists as `play` or as h264_*/bytevc1_* rungs with no label at all, so a missing label never
    means "watermarked" and a missing label never proves a file is clean either: only the allow-list below does."""
    note = str(fmt.get('format_note') or '').lower()
    ident = str(fmt.get('format_id') or '').lower()
    return 'watermark' in note or ident == 'download' or ident.startswith('download_addr')


def _tiktok_height(fmt):
    """The picture size as people name it (540p, 720p, 1080p): the short side, since most TikToks are portrait."""
    try:
        height, width = int(fmt.get('height') or 0), int(fmt.get('width') or 0)
    except (TypeError, ValueError):
        return 0
    return min(height, width) if height and width else (height or width)


def tiktok_clean_formats(formats):
    """Playable video files (https, with sound) that are not the watermarked copy and not an unplayable codec."""
    clean = []
    for fmt in formats or []:
        if not fmt.get('url') or tiktok_watermarked(fmt):
            continue
        if str(fmt.get('vcodec') or '') in ('none', 'bytevc2') or str(fmt.get('acodec') or '') == 'none':
            continue
        if 'unplayable' in str(fmt.get('format_note') or '').lower():
            continue
        if not str(fmt.get('protocol') or 'https').startswith('http') or 'm3u8' in str(fmt.get('protocol') or ''):
            continue
        clean.append(fmt)
    return clean


def tiktok_best_clean(formats):
    """The clean file to save. h264 plays everywhere (HEVC does not on many Windows and Firefox setups), so an h264
    copy wins when it is at least 720p tall (or as tall as anything on offer); a lower h264 rung loses to a taller one."""
    clean = tiktok_clean_formats(formats)
    if not clean:
        return None

    def rank(fmt):
        return (_tiktok_height(fmt), float(fmt.get('tbr') or 0), float(fmt.get('filesize') or 0))

    def is_h264(fmt):
        return str(fmt.get('vcodec') or '').lower().startswith(('h264', 'avc'))

    tallest = max(_tiktok_height(f) for f in clean)
    h264 = [f for f in clean if is_h264(f) and _tiktok_height(f) >= min(720, tallest)]
    return max(h264 or clean, key=rank)


def tiktok_format_selector(ctx):
    """yt-dlp format selector for TikTok. Yields exactly one clean video file, never the watermarked one.

    Raises (instead of falling back to "best") when TikTok listed video files but every one of them has the
    watermark. A post with no video at all (a photo slideshow: only the music track) keeps working as before.
    """
    from yt_dlp.utils import ExtractorError
    formats = list(ctx.get('formats') or [])
    best = tiktok_best_clean(formats)
    if best:
        yield best
        return
    if any(str(f.get('vcodec') or 'none') not in ('none',) and f.get('url') for f in formats):
        raise ExtractorError(TIKTOK_WATERMARK_MESSAGE, expected=True)
    # Nothing but sound (a slideshow's music) or nothing at all: the old behaviour, the best that is not marked.
    rest = [f for f in formats if f.get('url') and not tiktok_watermarked(f)]
    if rest:
        yield rest[-1]


def _options(quality, folder, item, done_files, log, overrides=None):
    def progress(d):
        if d.get('status') == 'downloading':
            total = d.get('total_bytes') or d.get('total_bytes_estimate') or 0
            if total:
                item['percent'] = max(1, min(99, int(d.get('downloaded_bytes', 0) * 100 / total)))
        elif d.get('status') == 'finished' and d.get('filename'):
            done_files.append(d['filename'])
        info = d.get('info_dict') or {}
        if info.get('title') and not item['title']:
            item['title'] = str(info['title'])[:140]

    def after(d):
        if d.get('status') == 'finished':
            p = (d.get('info_dict') or {}).get('filepath')
            if p:
                done_files.append(p)

    opts = {
        'outtmpl': {'default': os.path.join(folder, '%(uploader,channel,creator,uploader_id|unknown).40B - %(title,description|post).60B [%(id)s].%(ext)s')},
        'windowsfilenames': True,
        'noplaylist': True,                 # a video link inside a playlist: only that video
        'playlist_items': '1:33',           # safety cap if a raw playlist URL is not expanded first
        'ignore_no_formats_error': item['platform'] == 'instagram',    # Instagram photo slides have no video: we take their pictures ourselves
        'quiet': True, 'no_warnings': True, 'noprogress': True,
        'logger': log,
        'progress_hooks': [progress], 'postprocessor_hooks': [after],
        'retries': 3, 'fragment_retries': 3, 'concurrent_fragment_downloads': 4,
        'socket_timeout': 30,
        'http_headers': {'User-Agent': UA},
        'remote_components': ['ejs:github'],   # YouTube's player puzzle solver, if the bundled one is out of date
    }
    ffmpeg = _tool('ffmpeg')
    if ffmpeg:
        opts['ffmpeg_location'] = os.path.dirname(ffmpeg)
    deno = _tool('deno')
    if deno:
        opts['js_runtimes'] = {'deno': {'path': deno}}
    opts.update(EXTRA_OPTS)
    platform = item.get('platform')
    extractor_args = dict(opts.get('extractor_args') or {})
    if platform == 'youtube':
        # web_embedded is the client that returns a progressive googlevideo file and the muxed HLS ladder.
        # The other clients only add round trips (their https formats are SABR-only), so they are a
        # second attempt for a video web_embedded refuses (extract.video_choice), not part of every lookup.
        extractor_args['youtube'] = {'player_client': list(item.get('yt_clients') or YOUTUBE_CLIENTS)}
        # Send a PO token on every YouTube request, not only where yt-dlp thinks one is required: fewer
        # "confirm you're not a bot" checks. Tokens come from the local bgutil server (potserver.py), else its script.
        if YOUTUBE_FETCH_POT:
            extractor_args['youtube']['fetch_pot'] = [YOUTUBE_FETCH_POT]
        pot_home = os.environ.get('BGUTIL_SERVER_HOME', '/opt/bgutil-ytdlp-pot-provider/server')
        if os.path.isdir(pot_home):
            extractor_args['youtubepot-bgutilscript'] = {'server_home': [pot_home]}
    if extractor_args:
        opts['extractor_args'] = extractor_args
    if quality == 'audio':
        # YouTube always has an audio-only stream: never fetch the whole video just to keep its sound.
        opts['format'] = 'ba[ext=m4a]/ba' if platform == 'youtube' else 'ba/b'
        opts['postprocessors'] = [{'key': 'FFmpegExtractAudio', 'preferredcodec': 'mp3', 'preferredquality': '192'}]
    else:
        opts['merge_output_format'] = 'mp4'
        opts['postprocessors'] = [{'key': 'FFmpegVideoRemuxer', 'preferedformat': 'mp4'}]
        height = {'1080': 1080, '720': 720, '480': 480, '360': 360}.get(quality)
        if height and height <= LONG_VIDEO_HEIGHT and item.get('reduced') and platform not in ('tiktok', 'facebook', 'instagram'):
            # A long video at the small size: the lightest file at that height. TikTok keeps its own selector
            # (never the watermarked copy); Facebook and Instagram keep theirs.
            opts['format'] = capped_format(height, missing_ok=platform != 'youtube')
            opts['format_sort'] = [f'res:{height}', 'vcodec:h264', '+size', 'ext:mp4:m4a']
        elif platform == 'youtube' and height:
            # The cap is on the short side, so a vertical Short gets 720x1280 like a landscape video gets 1280x720.
            # Highest resolution under the cap first; h264 and a plain https file only break ties at that size.
            opts['format'] = capped_format(height)
            opts['format_sort'] = [f'res:{height}', 'vcodec:h264:vp9', 'proto:https', 'lang', '+size', 'ext:mp4:m4a']
        elif platform == 'facebook':
            opts['format'] = 'hd/sd/b[ext=mp4][protocol^=http][protocol!*=m3u8]/b'
            opts['format_sort'] = ['proto:https', 'ext:mp4']
        elif platform == 'instagram':
            opts['format'] = 'best[ext=mp4][protocol=https]/best[protocol=https]/best'
            opts['format_sort'] = ['proto:https', 'ext:mp4', 'res']
        elif platform == 'tiktok':
            # Only ever the copy without the TikTok watermark. A format string such as
            # b[format_note!*=watermark] cannot promise that: the clean files carry no label, and a trailing
            # "/b" quietly hands over the watermarked one when nothing else matches. This selector never does.
            opts['format'] = tiktok_format_selector
            opts['format_sort'] = ['proto:https', 'ext:mp4']
        elif height:
            # A hard cap: "up to 720p" must not fall through to a taller format.
            # <=? keeps a format whose height is missing (some sites never say). A known taller format is still refused.
            opts['format'] = capped_format(height, missing_ok=True)
            opts['format_sort'] = [f'res:{height}', 'vcodec:h264', 'ext:mp4:m4a']
        else:
            opts['format'] = 'bv*+ba/b'
            opts['format_sort'] = ['res', 'ext:mp4:m4a']
    if overrides:
        opts.update(overrides)
    # Through a WARP SOCKS exit YouTube is asked over IPv4 only. Over IPv6 the same exits are bot-checked far
    # more often (measured: the IPv6 side of a WARP exit passes 1 in 5 lookups, its IPv4 side 5 in 5).
    if (item.get('platform') == 'youtube' and str(opts.get('proxy') or '').lower().startswith('socks')
            and not opts.get('source_address')):
        opts['source_address'] = '0.0.0.0'
    return opts


def _entries(info):
    if not info:
        return []
    if info.get('_type') in ('playlist', 'multi_video') or info.get('entries') is not None:
        return [e for e in (info.get('entries') or []) if e]
    return [info]


def _download(item, quality, folder, overrides=None, info=None):
    """Look first, then fetch: every video slide through yt-dlp, every photo slide as its full-size picture.

    overrides is an extra yt-dlp options dict (the web server uses it for a proxy fallback).
    """
    try:
        return _download_once(item, quality, folder, overrides, info)
    except Exception as error:
        if info is None and youtube_retry_clients(item, error):
            retry = dict(item, yt_clients=YOUTUBE_FALLBACK_CLIENTS)
            _download_once(retry, quality, folder, overrides, None)
            item['files'] = retry.get('files') or []
            if retry.get('title') and not item.get('title'):
                item['title'] = retry['title']
            return
        raise


def youtube_retry_clients(item, error):
    """True when a YouTube lookup with the default clients failed for a reason other clients may not have.

    A bot check, a 403/429 or a length limit is the same for every client, so those are not retried here
    (the caller moves to a proxy instead).
    """
    if item.get('platform') != 'youtube' or item.get('yt_clients') or not YOUTUBE_FALLBACK_CLIENTS:
        return False
    text = str(error or '').lower().replace('\u2019', "'")
    same_everywhere = ('not a bot', 'sign in to confirm', '403', '429', 'too many requests', 'rate-limit',
                       'longer than', 'live stream', 'private video', 'has been removed', 'does not exist')
    return not any(word in text for word in same_everywhere)


def download_info(item, quality, folder, info, overrides=None):
    """Save a video from a lookup that was already made (no second extraction)."""
    return _download(item, quality, folder, overrides, info=info)


def _download_once(item, quality, folder, overrides=None, info=None):
    from yt_dlp import YoutubeDL
    done, files, errors, log = [], [], [], _Log(item)
    with YoutubeDL(_options(quality, folder, item, done, log, overrides)) as ydl:
        if info is not None:
            # A saved lookup: yt-dlp picks the format again from its list and downloads, with no page requests.
            info = ydl.process_ie_result(safe_deepcopy(info), download=False)
        else:
            try:
                info = ydl.extract_info(ytdlp_url(item['url']), download=False)
            except Exception:
                if item['platform'] == 'tiktok' and _tiktok_photos(ydl, item, folder):
                    return
                raise
        if info and info.get('title') and not item['title']:
            item['title'] = str(info['title'])[:140]
        entries = _entries(info)
        videos = [e for e in entries if e.get('url') or e.get('requested_formats')]
        pictures = ([e for e in entries if e not in videos and e.get('thumbnails')]           # photo posts and slides: Instagram only
                    if quality != 'audio' and item['platform'] == 'instagram' else [])
        for e in videos:
            try:
                before = len(done)
                ydl.process_info(dict(e))
                got = [p for p in dict.fromkeys(done[before:]) if os.path.isfile(p)]
                files += [p for p in got if p not in files]
            except Exception as err:
                errors.append(err)
        for k, e in enumerate(pictures, 1):
            try:
                stem = os.path.splitext(ydl.prepare_filename(e))[0] + (f' {k}' if len(pictures) > 1 else '')
                p = None
                for url in _pictures(e):
                    try:
                        p = _save_picture(ydl, url, stem)
                    except Exception as err:
                        errors.append(err)
                    if p:
                        files.append(p)
                        break
            except Exception as err:
                errors.append(err)
        files = [p for p in files if os.path.isfile(p)]
        if not files and item['platform'] == 'tiktok' and _tiktok_photos(ydl, item, folder):
            return
        item['files'] = files
        if not files:
            reason = next((w for w in log.warnings if 'format' not in w.lower() or 'sign in' in w.lower()), None) or (log.warnings[-1] if log.warnings else None)
            if errors:
                raise errors[0]
            if reason:
                raise RuntimeError(reason)


def _picture_size(t):
    """How big a picture is: its width x height when given, else read from Instagram's URL (stp=..._s640x640_...);
    a URL with no size in it is the original, full-size picture. Cropped versions (c53.0.613.613a_...) come last."""
    if t.get('width') and t.get('height'):
        return t['width'] * t['height'], 1
    from urllib.parse import urlparse, parse_qs
    stp = ','.join(parse_qs(urlparse(t['url']).query).get('stp', []))
    m = re.search(r'(?:^|_)[sp](\d+)x(\d+)(?:_|$)', stp)
    cropped = 0 if re.search(r'(?:^|_)c[\d.]+a?(?:_|$)', stp) else 1
    if m:
        return int(m.group(1)) * int(m.group(2)), cropped
    return (10 ** 9 if stp else 0), cropped


def _pictures(entry):
    """The post's picture URLs, largest first (a large one can be missing; then the next one is tried)."""
    thumbs = [t for t in entry.get('thumbnails') or [] if t.get('url')]
    thumbs.sort(key=lambda t: (_picture_size(t)[1], _picture_size(t)[0], t.get('preference') or 0), reverse=True)
    return [t['url'] for t in thumbs[:4]]


def _save_picture(ydl, url, stem):
    if not url:
        return None
    from yt_dlp.networking import Request
    with ydl.urlopen(Request(url, headers={'User-Agent': UA})) as r:
        data = r.read()
        ctype = (r.headers.get('Content-Type') or '').split(';')[0].strip().lower()
    if len(data) < 500:
        return None
    ext = IMAGE_EXT.get(ctype) or os.path.splitext(url.split('?')[0])[1][:5] or '.jpg'
    path = stem + ext
    with open(path, 'wb') as f:
        f.write(data)
    return path


def _tiktok_photos(ydl, item, folder):
    """TikTok photo posts (slideshows): the pictures from the post's page. -> True when it saved some."""
    from yt_dlp.networking import Request
    try:
        with ydl.urlopen(Request(item['url'], headers={'User-Agent': UA})) as r:
            html = r.read().decode('utf-8', 'replace')
        m = re.search(r'<script[^>]+id="__UNIVERSAL_DATA_FOR_REHYDRATION__"[^>]*>(.+?)</script>', html, re.S)
        data = json.loads(m.group(1)) if m else {}
        post = (((data.get('__DEFAULT_SCOPE__') or {}).get('webapp.video-detail') or {}).get('itemInfo') or {}).get('itemStruct') or {}
        images = ((post.get('imagePost') or {}).get('images')) or []
        if not images:
            return False
        author = ((post.get('author') or {}).get('uniqueId') or 'tiktok')[:40]
        desc = re.sub(r'[\\/:*?"<>|\r\n\t]+', ' ', post.get('desc') or 'photo post')[:60].strip()
        files = []
        for k, im in enumerate(images, 1):
            urls = ((im.get('imageURL') or {}).get('urlList')) or []
            stem = os.path.join(folder, f'{author} - {desc} [{post.get("id", "")}] {k}')
            for u in urls:
                try:
                    p = _save_picture(ydl, u, stem)
                except Exception:
                    p = None
                if p:
                    files.append(p)
                    break
        item['files'] = files
        item['title'] = item['title'] or desc
        if files:
            item['error'] = ''
        return bool(files)
    except Exception as e:
        print('tiktok photos:', item['url'], e, flush=True)
        return False


def engine_version():
    try:
        from yt_dlp.version import __version__
        return __version__
    except Exception:
        return '?'
