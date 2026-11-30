"""HikerAPI lookup for Instagram posts that Instagram shows only to logged-in adults.

HikerAPI bills every answer that is not a 5xx, so it is called only when the normal,
free lookup cannot work: an age or login gate, or every other way already failed.
One answer is kept per shortcode until shortly before its CDN links expire (at most an
hour), so the same post asked for twice costs one request.
"""
import json, os, re, threading, time
from collections import defaultdict, deque
from urllib.parse import parse_qs, quote, urlparse
from urllib.request import Request, urlopen
from urllib.error import HTTPError, URLError

API = 'https://api.hikerapi.com/v1/media/by/url'
TIMEOUT = 15
CACHE_SECONDS = 3600
FREE_PER_HOUR = int(os.environ.get('HIKERAPI_FREE_PER_HOUR') or 5)
LIMIT_MESSAGE = ('This Instagram post is age-restricted. Free limit for restricted posts reached '
                 f'({FREE_PER_HOUR}/hour) - try later or upgrade to Premium.')
SHORTCODE_RE = re.compile(r'instagram\.com/(?:[\w.]+/)?(?:p|reel|reels|tv)/([A-Za-z0-9_-]{5,})', re.I)

_lock = threading.Lock()
_cache = {}                       # shortcode -> (until, data)
_used = defaultdict(deque)        # visitor address -> times of charged lookups
calls = {'requests': 0, 'cache_hits': 0, 'errors': 0}


class LimitReached(Exception):
    pass


def key():
    return (os.environ.get('HIKERAPI_KEY') or '').strip()


def enabled():
    return bool(key())


def shortcode(url):
    match = SHORTCODE_RE.search(str(url or ''))
    return match.group(1) if match else ''


def _expiry(url):
    """Unix time an Instagram CDN link stops working (the hex 'oe' value), or 0."""
    raw = (parse_qs(urlparse(url or '').query).get('oe') or [''])[0]
    try:
        return int(raw, 16) if raw else 0
    except ValueError:
        return 0


def _media_urls(data):
    out = []
    for item in [data] + list(data.get('resources') or []):
        if isinstance(item, dict):
            for name in ('video_url', 'thumbnail_url'):
                if item.get(name):
                    out.append(item[name])
    return out


def ttl_for(data, now=None):
    now = time.time() if now is None else now
    stamps = [s for s in (_expiry(u) for u in _media_urls(data)) if s > 1_000_000_000]
    if not stamps:
        return CACHE_SECONDS
    return max(0, int(min(CACHE_SECONDS, min(stamps) - now - 60)))


def over_limit(who, now=None):
    now = time.time() if now is None else now
    with _lock:
        seen = _used[who]
        while seen and now - seen[0] > 3600:
            seen.popleft()
        return len(seen) >= FREE_PER_HOUR


def _note_use(who, now=None):
    with _lock:
        _used[who].append(time.time() if now is None else now)


def cached(sc, now=None):
    now = time.time() if now is None else now
    with _lock:
        entry = _cache.get(sc)
        if entry and entry[0] > now:
            return entry[1]
        _cache.pop(sc, None)
    return None


def _request(url):
    req = Request(f'{API}?url={quote(url, safe="")}', headers={
        'x-access-key': key(), 'accept': 'application/json', 'User-Agent': 'bmd-server/1'})
    with urlopen(req, timeout=TIMEOUT) as response:
        return json.loads(response.read().decode('utf-8', 'replace'))


def lookup(url, who='?', premium=False, now=None):
    """-> HikerAPI media dict. Raises LimitReached, or RuntimeError when it gives nothing usable."""
    sc = shortcode(url)
    if not sc or not enabled():
        raise RuntimeError('HikerAPI is not available for this link.')
    data = cached(sc, now)
    if data is not None:
        calls['cache_hits'] += 1
        print(f'hikerapi used: {sc} (cache)', flush=True)
        return data
    if not premium and over_limit(who, now):
        raise LimitReached(LIMIT_MESSAGE)
    clean = f'https://www.instagram.com/p/{sc}/'
    calls['requests'] += 1
    _note_use(who, now)
    try:
        data = _request(clean)
    except HTTPError as error:
        calls['errors'] += 1
        print(f'hikerapi used: {sc} -> HTTP {error.code}', flush=True)
        raise RuntimeError(f'HikerAPI HTTP {error.code}')
    except (URLError, TimeoutError, OSError, ValueError) as error:
        calls['errors'] += 1
        print(f'hikerapi used: {sc} -> {type(error).__name__}', flush=True)
        raise RuntimeError('HikerAPI did not answer')
    if isinstance(data, list):
        data = data[0] if data and isinstance(data[0], dict) else {}
    if not isinstance(data, dict) or not data.get('media_type'):
        calls['errors'] += 1
        print(f'hikerapi used: {sc} -> no media', flush=True)
        raise RuntimeError('HikerAPI returned no media')
    print(f'hikerapi used: {sc} media_type {data.get("media_type")}', flush=True)
    ttl = ttl_for(data, now)
    if ttl > 0:
        with _lock:
            if len(_cache) > 500:
                _cache.pop(min(_cache, key=lambda k: _cache[k][0]), None)
            _cache[sc] = ((time.time() if now is None else now) + ttl, data)
    return data


def _best_image(item):
    candidates = []
    versions = item.get('image_versions') or item.get('image_versions2') or []
    if isinstance(versions, dict):
        versions = versions.get('candidates') or []
    for entry in versions:
        if isinstance(entry, dict) and str(entry.get('url') or '').startswith('http'):
            candidates.append(entry)
    if candidates:
        best = max(candidates, key=lambda c: int(c.get('width') or 0) * int(c.get('height') or 0))
        return best['url']
    thumb = item.get('thumbnail_url') or ''
    return thumb if str(thumb).startswith('http') else ''


def _video(item):
    url = item.get('video_url') or ''
    if not str(url).startswith('http'):
        for entry in item.get('video_versions') or []:
            if isinstance(entry, dict) and str(entry.get('url') or '').startswith('http'):
                return entry['url']
        return ''
    return url


def media_items(data, photos_too=True):
    """-> [(url, ext)] in post order: videos as mp4, pictures as jpg."""
    kind = int(data.get('media_type') or 0)
    parts = [r for r in (data.get('resources') or []) if isinstance(r, dict)] if kind == 8 else [data]
    found = []
    for part in parts:
        video = _video(part) if int(part.get('media_type') or kind) == 2 or part.get('video_url') else ''
        if video:
            found.append((video, 'mp4'))
            continue
        picture = _best_image(part)
        if picture:
            found.append((picture, 'jpg'))
    has_video = any(ext == 'mp4' for _, ext in found)
    if has_video and not photos_too:
        found = [pair for pair in found if pair[1] == 'mp4']
    return found


def title_for(data):
    caption = str(data.get('caption_text') or '').strip().splitlines()
    if caption and caption[0].strip():
        return caption[0].strip()[:140]
    user = (data.get('user') or {}).get('username') or ''
    return f'Post by {user}' if user else str(data.get('code') or 'Instagram post')


def duration(data):
    try:
        return int(float(data.get('video_duration') or 0))
    except (TypeError, ValueError):
        return 0
