"""Bulk Media Downloader on the web (Railway): the website sends links here, this server downloads them, packs a ZIP
and hands back a download link. Files are kept for about one hour after the ZIP is ready.

    POST /api/jobs        {"text", "format": "auto|mp4|mp3", "quality": "720|480|360", "turnstile"?}
                          -> {"id"}
    GET  /api/jobs/<id>   -> per-link state: queued | downloading | done | error, plus the ZIP when ready
    GET  /api/config      -> public limits and the Turnstile site key (never the secret)
    GET  /files/<id>/zip  -> the ZIP (successful files, plus failures.txt when some links failed)
    GET  /healthz         -> {"ok", "yt_dlp", "deno", "bucket", "jobs"}
    GET  /stats           -> private password-protected stats page (off when STATS_PASSWORD is unset)
    GET  /api/admin/stats -> token-protected download stats (off when ADMIN_STATS_TOKEN is unset)

Failed links do not cancel the batch. There is no hours_left countdown: that field belonged to a temporary
probe process (server/probe.py, removed) which shut itself off 48 hours after boot. It is not a download limit.
"""
import os, re, json, time, uuid, shutil, threading, mimetypes, urllib.request, urllib.parse, hashlib, hmac
from collections import defaultdict, deque
from http.server import ThreadingHTTPServer, BaseHTTPRequestHandler
from urllib.parse import urlparse, quote

import engine
import extract
import extractcache
import hikerapi
import photos
import proxycount
import ipv6pool
import proton
import potserver
import warp
import auth
import fastspring
import stripepay
import tiers
import updater
import geo
import meta
import stats
import visitors
import dashboard


def _int_env(name, default):
    raw = os.environ.get(name, '').strip()
    try:
        return int(raw or default)
    except ValueError:
        return int(default)


MAX_LINKS = _int_env('MAX_LINKS', 33)
KEEP = _int_env('KEEP_SECONDS', 3600)
LINKS_PER_HOUR = _int_env('LINKS_PER_HOUR', 120)
# Hard length limit. Videos longer than engine.FULL_QUALITY_SECONDS (10 minutes) and up to this one are
# saved at engine.LONG_VIDEO_HEIGHT (360p); MP3 is audio only at any allowed length.
MAX_DURATION = _int_env('MAX_DURATION_SECONDS', 10800)
YOUTUBE_FREE_MAX_HEIGHT = _int_env('YOUTUBE_FREE_MAX_HEIGHT', 720)
YOUTUBE_FREE_MAX_MB = _int_env('YOUTUBE_FREE_MAX_MB', 3000)
MAX_FILE_BYTES = _int_env('MAX_FILE_BYTES', 3_000_000_000)
MAX_JOB_BYTES = _int_env('MAX_JOB_BYTES', 3_000_000_000)
MAX_QUALITY = _int_env('MAX_QUALITY', 720)
WORKERS = max(1, _int_env('WORKERS', 2))
WORK = os.environ.get('WORK_DIR', '/tmp/bmd')
# PROXY_URL is the old name. It is the cheap proxy when PROXY_URL_CHEAP is unset.
CHEAP_UPSTREAM = (os.environ.get('PROXY_URL_CHEAP') or os.environ.get('PROXY_URL') or '').strip()
RES_UPSTREAM = (os.environ.get('PROXY_URL_RESIDENTIAL') or '').strip()
# Platforms that may fall back to the residential proxy after the cheap one.
RES_PLATFORMS = {p.strip().lower() for p in os.environ.get('PROXY_PLATFORMS', 'instagram,youtube').split(',') if p.strip()}
# Platforms whose lookups start on the cheap proxy. YouTube is not one of them any more: it starts on this
# server's own address (a random IPv6 address from its free /64 per link) and uses the proxy only after a
# bot check or a 403.
PROXY_FIRST_PLATFORMS = {p.strip().lower() for p in os.environ.get('PROXY_FIRST_PLATFORMS', 'instagram').split(',') if p.strip()}
# Platforms whose links each get their own random IPv6 source address (when the server has a /64).
ROTATE_PLATFORMS = {p.strip().lower() for p in os.environ.get('ROTATE_PLATFORMS', 'youtube').split(',') if p.strip()}
# Sites that have no free pool of their own (everything except YouTube and Instagram) try, after this server's own
# address, up to this many WARP exits, then this many Proton exits, then a random IPv6 address from the server's /64,
# and only then the paid proxy. SHARED_IPV6=0 skips the IPv6 step.
SHARED_WARP_HOPS = max(0, _int_env('SHARED_WARP_HOPS', 2))
SHARED_PROTON_HOPS = max(0, _int_env('SHARED_PROTON_HOPS', 2))
SHARED_IPV6 = os.environ.get('SHARED_IPV6', '1').strip().lower() not in ('0', 'false', 'no', 'off')
PROXY_CAP_MESSAGE = ('This link needed more than {mb} MB through our backup connection, so it was stopped to keep '
                     'costs down. Try it again later.')
EXTRACT_CACHE_SECONDS = _int_env('EXTRACT_CACHE_SECONDS', 600)
PROXY_FRAGMENT_THREADS = max(1, _int_env('PROXY_FRAGMENT_THREADS', 16))
CHEAP_LOCAL = ''
RES_LOCAL = ''
COUNTERS = {}
LICENSES = tiers.LicenseStore()
CACHE = extractcache.ExtractCache()
COOKIES_FILE = (os.environ.get('COOKIES_FILE') or '').strip()
TURNSTILE_SECRET = (os.environ.get('TURNSTILE_SECRET') or '').strip()
TURNSTILE_SITE_KEY = (os.environ.get('TURNSTILE_SITE_KEY') or '').strip()
TURNSTILE_HOSTNAMES = {h.strip().lower() for h in os.environ.get(
    'TURNSTILE_HOSTNAMES', 'bulkmediadownloader.com,www.bulkmediadownloader.com').split(',') if h.strip()}
ORIGINS = {o.strip().rstrip('/') for o in os.environ.get(
    'ALLOWED_ORIGINS', 'https://bulkmediadownloader.com,https://www.bulkmediadownloader.com').split(',') if o.strip()}
HEIGHTS = (360, 480, 720, 1080)
RETRY_AFTER = [60, 180]
RATE_WORDS = ('limiting downloads', 'too many requests', 'rate limit', 'rate-limit')
# A link that failed for a reason the route may cause (dead exit, timeout, bot check, 403/429, geo block...) is tried
# again through every other route the server has; a final answer (private, deleted, unsupported, too long, no media,
# collection link) is never retried. LINK_ROUTE_SECONDS caps the time one link may spend moving between routes.
LINK_ROUTE_SECONDS = _int_env('LINK_ROUTE_SECONDS', 600)
RETRYABLE_WORDS = (
    'connection refused', 'timed out', 'timeout', 'failed to establish', 'connection reset', 'connection aborted',
    'remote end closed', 'network is unreachable', 'no route to host', 'unable to download api page',
    'unable to download webpage', 'unable to download json metadata', 'unable to download video data',
    'transporterror', 'proxyerror', 'socks', 'eof occurred', 'ssl:', 'http error 403', 'http error 429',
    'http error 5', '403: forbidden', '429', 'too many requests', 'rate limit', 'rate-limit', 'refused to send',
    'not available in your country', 'geo restrict', 'geo-restrict', 'georestrict', 'blocked it in your country',
    'not made this video available in your country', 'confirm you', 'not a bot', 'sign in to confirm',
    'source address', 'no remote ipv6', 'cannot assign requested address', 'address family',
    'the connection failed', 'temporarily unavailable', 'try again later', 'requested format is not available',
    'nothing to download', 'no video formats found', 'is not a video or animated image',
)
FINAL_WORDS = (
    'unsupported url', 'is not supported', 'private', 'has been removed', 'been deleted', 'was deleted',
    'no longer available', 'does not exist', "doesn't exist", 'not found (404)', 'http error 404', 'http error 410',
    'longer than', 'too long', 'collection', "aren't supported", 'no video could be found in this tweet',
    'not a public video', 'age-restricted', 'age restricted', 'members-only', 'members only', 'premieres in',
    'live event will begin', 'copyright', 'terminated', 'proxy_job_cap',
)


def _final_failure(raw, msg):
    low = f'{raw or ""} {msg or ""}'.lower()
    return any(w in low for w in FINAL_WORDS)


def _retryable(raw, msg):
    """A failure another route may fix (and not a final answer from the site)."""
    if _final_failure(raw, msg):
        return False
    low = f'{raw or ""} {msg or ""}'.lower()
    return any(w in low for w in RETRYABLE_WORDS)


def _route_time_left(it):
    start = it.setdefault('route_started', time.time())
    return time.time() - start < LINK_ROUTE_SECONDS


def _note_route(it, tier, ok=None):
    routes = it.setdefault('routes', [])
    name = tier or ('ipv6' if it.get('source_address') else 'direct')
    if not routes or routes[-1] != name:
        routes.append(name)
# YouTube and Instagram lookups start on the cheap proxy so this server's IP is never shown to them.
# Other sites still try a direct lookup first; the proxy is used when that is blocked.
# Media bytes use the proxy only when a direct download of the extracted URL fails (YouTube
# addresses from a proxy lookup are bound to that proxy, so they skip the direct try).
BLOCK_HINTS = (
    'not a bot', 'sign in to confirm', 'http error 403', '403 forbidden', 'forbidden', 'captcha',
    'too many requests', 'http error 429', 'rate-limit', 'rate limit', 'empty media response',
    'certain audiences', "isn't available to everyone", 'not available to everyone',
    'blocked by', 'blocked in your country', 'not available in your country', 'geo-restricted',
    'geo restricted', 'ip address has been blocked', 'access denied',
    # TikTok listed only the watermarked copy: another address (the cheap proxy) often gets the clean files.
    'only with the tiktok watermark',
)
ACTIVE = ('queued', 'extracting', 'downloading')

JOBS = {}

# ------------------------------------------------------------------ delivery events
# One JSON line per event, prefixed "evt ", so `docker logs | grep '^evt '` shows what each job did and
# whether a file was served. A visitor is only ever a salted hash (the salt is random per start and never
# written anywhere), a 2-letter country code (from the free DB-IP Lite Country database, or CF-IPCountry
# when the database has no match), and the browser language. Raw IP addresses and User-Agents are never logged.
EVENT_SALT = os.urandom(16)


def ip_hash(ip):
    return hashlib.sha256(EVENT_SALT + str(ip or '?').encode()).hexdigest()[:12]


def log_event(kind, **fields):
    """Write one `evt` line to stdout (and to the persistent log file once main() starts the tee).

    `kind` is the positional event name only. Do not pass kind= as a keyword (that raises TypeError
    at the call site and used to break /go/ redirects).
    """
    try:
        print('evt ' + json.dumps(dict({'t': int(time.time()), 'e': kind}, **fields), separators=(',', ':'), default=str),
              flush=True)
    except Exception:
        pass


LOG_DIR = (os.environ.get('LOG_DIR') or '').strip()
LOG_KEEP_DAYS = _int_env('LOG_KEEP_DAYS', 14)
_FILE_LOGS = []


class _RotatingTee:
    """Copy a stream to a dated log file under LOG_DIR, keeping LOG_KEEP_DAYS daily files."""

    def __init__(self, stream, directory, name, keep_days=14):
        self.stream = stream
        self.directory = directory
        self.name = name
        self.keep_days = max(1, int(keep_days))
        self.path = os.path.join(directory, name)
        self._day = None
        self._fh = None
        self._lock = threading.Lock()
        self._open()

    def _open(self):
        day = time.strftime('%Y-%m-%d', time.gmtime())
        if self._fh and self._day == day:
            return
        if self._fh and self._day and self._day != day:
            try:
                self._fh.close()
            except OSError:
                pass
            archived = os.path.join(self.directory, f'{self.name}.{self._day}')
            try:
                if os.path.exists(self.path) and not os.path.exists(archived):
                    os.replace(self.path, archived)
            except OSError:
                pass
            self._prune()
            self._fh = None
        if self._fh is None:
            os.makedirs(self.directory, exist_ok=True)
            self._fh = open(self.path, 'a', encoding='utf-8', buffering=1)
            self._day = day

    def _prune(self):
        prefix = self.name + '.'
        try:
            names = sorted(n for n in os.listdir(self.directory) if n.startswith(prefix))
        except OSError:
            return
        for name in names[:-self.keep_days]:
            try:
                os.remove(os.path.join(self.directory, name))
            except OSError:
                pass

    def write(self, data):
        self.stream.write(data)
        with self._lock:
            try:
                self._open()
                self._fh.write(data)
                self._fh.flush()
            except OSError:
                pass

    def flush(self):
        self.stream.flush()
        with self._lock:
            if self._fh:
                try:
                    self._fh.flush()
                except OSError:
                    pass

    def isatty(self):
        return False

    def fileno(self):
        return self.stream.fileno()


def start_file_logs(directory=None, keep_days=None):
    """Tee stdout and stderr to LOG_DIR/api.log (rotated daily, ~14 days). Safe to call once."""
    import sys
    directory = (directory if directory is not None else LOG_DIR) or '/data/logs'
    keep_days = LOG_KEEP_DAYS if keep_days is None else keep_days
    try:
        os.makedirs(directory, exist_ok=True)
        probe = os.path.join(directory, '.write-test')
        with open(probe, 'w') as fh:
            fh.write('')
        os.remove(probe)
    except OSError as e:
        print('file logs disabled:', directory, e, flush=True)
        return None
    if any(isinstance(s, _RotatingTee) for s in (sys.stdout, sys.stderr)):
        return directory
    sys.stdout = _RotatingTee(sys.stdout, directory, 'api.log', keep_days)
    sys.stderr = _RotatingTee(sys.stderr, directory, 'api.log', keep_days)
    _FILE_LOGS.append(directory)
    print(f'file logs on {directory}/api.log, keep {keep_days} days', flush=True)
    return directory


def harden_cookies_file(path=None):
    """Make the cookies file readable only by its owner (mode 600). The API container runs as root."""
    path = path if path is not None else COOKIES_FILE
    if not path or not os.path.isfile(path):
        return False
    try:
        os.chmod(path, 0o600)
        return True
    except OSError as e:
        print('cookies chmod:', e, flush=True)
        return False
LOCK = threading.Lock()
SEEN = defaultdict(deque)        # visitor address -> times of their links in the last hour
QUEUE = {kind: {'premium': deque(), 'free': deque()} for kind in ('instagram', 'other')}
WAKE = threading.Condition()


def _cap():
    return MAX_QUALITY if MAX_QUALITY in HEIGHTS else 720


def _duration_filter_for(limit):
    def filt(info, incomplete=False):
        if info.get('is_live'):
            return 'Live streams are not downloaded on the website.'
        dur = info.get('duration') or 0
        if limit and dur > limit:
            mins = max(1, int(limit) // 60)
            return f'This video is longer than {mins} minutes. The limit on this website is {mins} minutes.'
        return None
    return filt


def _duration_filter(info, incomplete=False):
    return _duration_filter_for(MAX_DURATION)(info, incomplete)


engine.EXTRA_OPTS.update({
    'max_filesize': MAX_FILE_BYTES,
    'match_filter': _duration_filter,
    'concurrent_fragment_downloads': 3,
})
if COOKIES_FILE and not os.path.isfile(COOKIES_FILE):
    print('COOKIES_FILE is set but the file is missing; continuing without cookies', flush=True)
elif COOKIES_FILE:
    harden_cookies_file(COOKIES_FILE)


def resolve_request(body, max_quality=None):
    """-> (yt-dlp quality, save pictures). Auto keeps the chosen video quality and also saves photos."""
    body = body or {}
    cap = max_quality if max_quality in HEIGHTS else _cap()
    fmt = str(body.get('format') or '').lower()
    q = str(body.get('quality') or '720').lower()
    pictures = fmt in ('auto', 'photos', 'photo', 'images')
    if fmt in ('mp3', 'audio') or q in ('audio', 'mp3'):
        return 'audio', False
    named = {'best': 1080, '1080': 1080, '720': 720, '480': 480, '360': 360}
    if q in named:
        h = named[q]
    else:
        try:
            h = int(q)
        except ValueError:
            h = cap
    choices = [x for x in HEIGHTS if x <= cap] or [360]
    h = min(h, cap)
    h = max((x for x in choices if x <= h), default=choices[0])
    return str(h), pictures


def resolve_quality(body):
    """The video quality only. Kept so older callers still get a string."""
    return resolve_request(body)[0]


def _still_frame(path):
    """True when the file is a single picture packed as a video (yt-dlp does this for some image pages)."""
    try:
        import subprocess
        result = subprocess.run(
            ['ffprobe', '-v', 'error', '-select_streams', 'v:0',
             '-show_entries', 'stream=codec_name:format=duration',
             '-of', 'json', path],
            capture_output=True, text=True, timeout=20)
        info = json.loads(result.stdout or '{}')
    except Exception:
        return False
    try:
        dur = float((info.get('format') or {}).get('duration') or 0)
    except (TypeError, ValueError):
        dur = 0
    codec = ((info.get('streams') or [{}])[0].get('codec_name') or '')
    return codec in ('png', 'mjpeg', 'webp', 'gif') or (dur and dur < 0.25)


def _blocked(text):
    m = (text or '').lower().replace('\u2019', "'").replace('\u2018', "'")
    return any(w in m for w in BLOCK_HINTS)


# ------------------------------------------------------------------ storage
def _env(*names):
    return next((os.environ[n] for n in names if os.environ.get(n)), None)


BUCKET = _env('BUCKET', 'S3_BUCKET', 'BUCKET_NAME', 'AWS_S3_BUCKET_NAME')
_s3 = None
if BUCKET:
    import boto3
    from botocore.config import Config
    _s3 = boto3.client('s3', endpoint_url=_env('ENDPOINT', 'S3_ENDPOINT', 'AWS_ENDPOINT_URL', 'AWS_ENDPOINT_URL_S3'),
                       region_name=_env('REGION', 'S3_REGION', 'AWS_REGION', 'AWS_DEFAULT_REGION') or 'auto',
                       aws_access_key_id=_env('ACCESS_KEY_ID', 'S3_ACCESS_KEY_ID', 'AWS_ACCESS_KEY_ID'),
                       aws_secret_access_key=_env('SECRET_ACCESS_KEY', 'S3_SECRET_ACCESS_KEY', 'AWS_SECRET_ACCESS_KEY'),
                       config=Config(signature_version='s3v4', s3={'addressing_style': 'path' if os.environ.get('S3_PATH_STYLE') else 'virtual'}))


def _put(path, key):
    _s3.upload_file(path, BUCKET, key, ExtraArgs={'ContentType': mimetypes.guess_type(path)[0] or 'application/octet-stream'})


def _link(key, name):
    return _s3.generate_presigned_url('get_object', ExpiresIn=KEEP, Params={
        'Bucket': BUCKET, 'Key': key, 'ResponseContentDisposition': f"attachment; filename*=UTF-8''{quote(name)}"})


def _delete_prefix(prefix):
    if not _s3:
        return
    try:
        keys = [o['Key'] for o in _s3.list_objects_v2(Bucket=BUCKET, Prefix=prefix).get('Contents', [])]
        if keys:
            _s3.delete_objects(Bucket=BUCKET, Delete={'Objects': [{'Key': k} for k in keys]})
    except Exception as e:
        print('bucket delete:', prefix, e, flush=True)


# ------------------------------------------------------------------ jobs
def _enqueue(kind, tier, pair, front=False):
    line = QUEUE[kind]['premium' if tier == 'premium' else 'free']
    if front:
        line.appendleft(pair)
    else:
        line.append(pair)


# Platforms in PROXY_FIRST_PLATFORMS (Instagram) always start on the cheap proxy.
# DIRECT_SKIP is for sites named in DIRECT_SKIP_PLATFORMS (none by default): after a refusal from this
# server's address, the next links of that platform skip the direct try for a while and go straight to free
# WARP (YouTube) or the cheap proxy. Without it, every YouTube link tries a fresh IPv6 address first.
DIRECT_SKIP_SECONDS = _int_env('DIRECT_SKIP_SECONDS', 900)
DIRECT_SKIP_PLATFORMS = {p.strip().lower() for p in os.environ.get('DIRECT_SKIP_PLATFORMS', '').split(',') if p.strip()}
# The cheap proxy hands out a new address per connection, so one more cheap try usually passes a bot check.
CHEAP_RETRY_PLATFORMS = {p.strip().lower() for p in os.environ.get('CHEAP_RETRY_PLATFORMS', 'youtube').split(',') if p.strip()}
DIRECT_REFUSED = {}


def _direct_refused(platform, now=None):
    until = DIRECT_REFUSED.get((platform or '').lower(), 0)
    return until > (time.time() if now is None else now)


def _note_direct_refused(platform):
    platform = (platform or '').lower()
    if platform in DIRECT_SKIP_PLATFORMS and DIRECT_SKIP_SECONDS > 0:
        DIRECT_REFUSED[platform] = time.time() + DIRECT_SKIP_SECONDS


def over_hour_limit(who, adding, now=None):
    """True when this many more links would pass the per-address hour limit."""
    now = time.time() if now is None else now
    seen = SEEN[who]
    while seen and now - seen[0] > 3600:
        seen.popleft()
    return len(seen) + int(adding) > LINKS_PER_HOUR


def new_job(text, quality, who, photos=False, tier='free', over_limit_ok=False, country='', lang='', vid='', prepared=None):
    limits = tiers.limits_for(tier, MAX_LINKS, _cap(), MAX_DURATION)
    if prepared is None:
        try:
            links, notice = engine.expand_job_links(text, limits['max_links'])
        except engine.TooManyLinks:
            raise ValueError(f'Up to {limits["max_links"]} links at once on the {limits["name"]} plan.')
    else:
        links, notice = prepared
    if not links:
        raise ValueError('No links found. Paste links that start with https://')
    if len(links) > limits['max_links']:
        raise ValueError(f'Up to {limits["max_links"]} links at once on the {limits["name"]} plan.')
    now = time.time()
    country = country or '?'
    lang = lang or '?'
    with LOCK:
        if over_hour_limit(who, len(links), now) and not over_limit_ok:
            raise PermissionError(f'You reached {LINKS_PER_HOUR} links per hour. Please wait a bit and try again.')
        SEEN[who].extend([now] * len(links))
        jid = uuid.uuid4().hex[:16]
        folder = os.path.join(WORK, jid)
        os.makedirs(folder, exist_ok=True)
        seen = visitors.remember(vid, when=now)
        job = {'id': jid, 'who': who, 'created': now, 'expires': now + KEEP, 'quality': quality, 'photos': bool(photos),
               'tier': limits['name'], 'limits': limits, 'folder': folder, 'country': country, 'lang': lang,
               'done': False, 'zip': None, 'zip_error': None, 'bytes': 0, 'notice': notice or '',
               'items': [{'n': i, 'url': u, 'platform': engine.platform(u), 'state': 'queued', 'percent': 0,
                          'title': '', 'files': [], 'links': [], 'assets': [], 'delivery': '',
                          'error': '', 'tries': 0, 'not_before': 0, 'use_proxy': False}
                         for i, u in enumerate(links)]}
        JOBS[jid] = job
        platforms = {}
        for it in job['items']:
            platforms[it['platform']] = platforms.get(it['platform'], 0) + 1
        created = {'job': jid, 'items': len(job['items']), 'platforms': platforms, 'quality': quality,
                   'photos': bool(photos), 'tier': limits['name'], 'country': country, 'lang': lang}
        if seen:
            # The anonymous id is never written next to an IP or an IP hash.
            job['vid'], job['first'] = seen['vid'], seen['first']
            created.update(vid=seen['vid'], first=seen['first'], returning=seen['returning'])
        else:
            # No bmd_vid (API clients, old pages, or blocked storage). Do not invent an identity
            # from the IP; those jobs are counted as unknown, not as new visitors.
            created['unknown'] = True
        log_event('job_created', **created)
        for it in job['items']:
            _enqueue('instagram' if it['platform'] == 'instagram' else 'other', job['tier'], (jid, it['n']))
    with WAKE:
        WAKE.notify_all()
    return jid


def _next(kind):
    """Premium jobs go first. Items waiting for a retry stay in their own line."""
    with LOCK:
        for level in ('premium', 'free'):
            q = QUEUE[kind][level]
            for _ in range(len(q)):
                jid, n = q.popleft()
                job = JOBS.get(jid)
                if not job:
                    continue
                it = job['items'][n]
                if it['not_before'] > time.time():
                    q.append((jid, n))
                    continue
                return job, it
    return None


def _local_proxy(tier, it=None):
    if tier == 'warp':
        return (it or {}).get('warp_exit')     # the exit this link was given (see _assign_warp)
    if tier == 'proton':
        return (it or {}).get('proton_exit')   # the Proton exit this link was given (see _assign_proton)
    if tier == 'direct':
        return None   # the server's own address, no rotated source
    if tier == 'ipv6':
        return None   # no proxy: the link keeps this server and uses a random source address (it['source_address'])
    if tier == 'cheap':
        return CHEAP_LOCAL or None
    if tier == 'residential':
        return RES_LOCAL or None
    return None


def _item_proxy(job, it, tier):
    """The local proxy for this link, tagged with the job and link so its bytes are counted and capped."""
    base = _local_proxy(tier, it)
    if not base or not job or it is None or tier in ('warp', 'proton'):
        return base   # WARP and Proton are not behind the paid counter, so they carry no tag
    return proxycount.tagged(base, job['id'], it['n'])


def _job_over_proxy_cap(job):
    return bool(job) and any(c.over_cap(job['id']) for c in COUNTERS.values())


def _proxy_cap_message():
    return PROXY_CAP_MESSAGE.format(mb=max(1, proxycount.JOB_CAP_BYTES // (1024 * 1024)))


# imgur.com answers a server address with 429, which reads here as an empty gallery or "not a video or animated image";
# the same link opens through WARP or Proton, so it takes the free hops like a block does.
EMPTY_MEANS_BLOCKED = ('erome.com', 'imgur.com')
EMPTY_MARKERS = ('nothing to download', 'is not a video or animated image')


def _empty_for_visitors(it, raw):
    host = (urllib.parse.urlsplit(it.get('url') or '').hostname or '').lower()
    low = (raw or '').lower()
    return (any(m in low for m in EMPTY_MARKERS) and any(host == h or host.endswith('.' + h) for h in EMPTY_MEANS_BLOCKED))


def _warp_for(it):
    """A free WARP exit this link has not tried yet, for platforms that use WARP."""
    platform = (it.get('platform') or '').lower()
    return warp.uses(platform) and warp.usable(platform, it.get('warp_tried') or ())


def _assign_warp(it):
    """Give the link the next ready WARP exit of its platform's pool (each exit at most once per link)."""
    tried = it.setdefault('warp_tried', [])
    platform = (it.get('platform') or '').lower()
    if warp.shared(platform) and len(tried) >= SHARED_WARP_HOPS:
        return False
    url = warp.pick(platform, tried)
    if not url:
        return False
    tried.append(url)
    it['warp_exit'] = url
    it['proxy_tier'] = 'warp'
    return True


def _assign_proton(it):
    """Give the link the next Proton exit of its platform (each exit at most once per link)."""
    tried = it.setdefault('proton_tried', [])
    platform = (it.get('platform') or '').lower()
    if proton.shared(platform) and len(tried) >= SHARED_PROTON_HOPS:
        return False
    url = proton.pick(platform, tried)
    if not url:
        return False
    tried.append(url)
    it['proton_exit'] = url
    it['proxy_tier'] = 'proton'
    return True


def _assign_ipv6(it):
    """Third free hop for a site without a pool of its own: a random source address from this server's IPv6 /64
    (once per link). YouTube already starts on such an address and Instagram is not offered it."""
    if not SHARED_IPV6 or it.get('ipv6_tried') or ipv6pool.network() is None:
        return False
    it['ipv6_tried'] = True
    it['proxy_tier'] = 'ipv6'
    return True


# A paid proxy that answered "407 TRAFFIC_EXHAUSTED" (no data left) is skipped for this long, then tried once
# again, so a top-up is noticed and a dead proxy does not cost every link a failed hop.
PROXY_EXHAUSTED_SKIP_SECONDS = _int_env('PROXY_EXHAUSTED_SKIP_SECONDS', 1800)


def _assign_direct(it):
    """The server's own address (no proxy, no rotated source), once per link, before the paid proxy."""
    if it.get('direct_tried'):
        return False
    it['direct_tried'] = True
    it['proxy_tier'] = 'direct'
    return True


def _proxy_exhausted(tier):
    counter = COUNTERS.get(tier or '')
    if not counter:
        return False
    snap = counter.snapshot()
    refusal = str(snap.get('refusal') or '').lower()
    ago = snap.get('refused_ago')
    return ('407' in refusal or 'exhausted' in refusal) and ago is not None and ago < PROXY_EXHAUSTED_SKIP_SECONDS


def _paid_ready(tier):
    """The local paid proxy of this tier exists and is not known to be out of data."""
    return bool(_local_proxy(tier)) and not _proxy_exhausted(tier)


def _advance_proxy(it, job=None):
    """Free WARP first, then Proton, then (sites without a pool of their own) a random IPv6 address of this server,
    then the cheap proxy, then residential for platforms named in PROXY_PLATFORMS.
    The paid steps never go past the job's cap, and a paid proxy that is out of data (407) is skipped."""
    tier = it.get('proxy_tier')
    platform = (it.get('platform') or '').lower()
    if tier is None and not it.get('direct_skipped') and not it.get('source_address'):
        it['direct_tried'] = True   # the first try already used the server's own address
    if tier in (None, 'warp') and _assign_warp(it):
        return True
    if tier in (None, 'warp', 'proton') and _assign_proton(it):
        return True
    if tier in (None, 'warp', 'proton') and _assign_ipv6(it):
        return True
    if tier in (None, 'warp', 'proton', 'ipv6') and _assign_direct(it):
        return True
    if _job_over_proxy_cap(job):
        return False
    if tier in (None, 'warp', 'proton', 'ipv6', 'direct') and _paid_ready('cheap'):
        it['proxy_tier'] = 'cheap'
        return True
    if platform in RES_PLATFORMS and tier != 'residential' and _paid_ready('residential'):
        it['proxy_tier'] = 'residential'
        return True
    return False


def _assign_initial_proxy(it, job=None):
    """Instagram starts on the proxy. YouTube and other sites try this server's own address first."""
    if it.get('proxy_tier') is not None:
        return
    platform = (it.get('platform') or '').lower()
    if platform in PROXY_FIRST_PLATFORMS and not _job_over_proxy_cap(job):
        if _assign_warp(it) or _assign_proton(it):
            it['direct_skipped'] = True
        elif _paid_ready('cheap'):
            it['proxy_tier'] = 'cheap'
            it['direct_skipped'] = True
        elif _paid_ready('residential'):
            it['proxy_tier'] = 'residential'
            it['direct_skipped'] = True
        return
    if _direct_refused(platform):
        if _assign_warp(it) or _assign_proton(it) or _assign_ipv6(it):
            it['direct_skipped'] = True
        elif _paid_ready('cheap'):
            it['proxy_tier'] = 'cheap'
            it['direct_skipped'] = True


def _counter_snap(tier):
    counter = COUNTERS.get(tier or '')
    return counter.snapshot() if counter else None


def _store_proxy(job):
    extracts = [it.get('proxy_extract') for it in job['items'] if it.get('proxy_extract')]
    medias = [it.get('proxy_media') for it in job['items'] if it.get('proxy_media')]
    report = {
        'extract': bool(extracts),
        'media': bool(medias),
        'bytes': sum(int(it.get('proxy_bytes') or 0) for it in job['items']),
    }
    job['proxy'] = report
    return report


def _add_proxy_bytes(job, it, tier, before):
    """The link's exact proxy bytes, counted under its own tag by proxycount (both tiers together)."""
    exact = sum(c.tag_bytes(job['id'], it['n']) for c in COUNTERS.values())
    it['proxy_bytes'] = max(int(it.get('proxy_bytes') or 0), exact)
    return _store_proxy(job)


def _log_proxy(job):
    report = _store_proxy(job)
    print(
        f"proxy job={job['id']} extract={'yes' if report['extract'] else 'no'} "
        f"media={'yes' if report['media'] else 'no'} bytes={report['bytes']}",
        flush=True)
    return report



def _job_log_fields(job, it=None):
    fields = {'country': (job or {}).get('country') or '?', 'lang': (job or {}).get('lang') or '?'}
    if it is not None:
        fields['platform'] = it.get('platform')
        fields['type'] = meta.item_kind(job, it)
        try:
            fields['duration'] = int(it.get('duration') or 0)
        except (TypeError, ValueError):
            fields['duration'] = 0
    return fields


def _remember_chosen(it, chosen):
    if not chosen:
        return
    try:
        dur = int(chosen.get('duration') or 0)
    except (TypeError, ValueError):
        dur = 0
    if dur:
        it['duration'] = dur


def _wait_seconds(job):
    try:
        return max(0, int(round(time.time() - float(job.get('created') or 0))))
    except (TypeError, ValueError):
        return 0


def _admin_token_ok(headers):
    token = (os.environ.get('ADMIN_STATS_TOKEN') or '').strip()
    if not token:
        return False
    given = ''
    authz = headers.get('Authorization') or ''
    if authz.lower().startswith('bearer '):
        given = authz[7:].strip()
    if not given:
        given = (headers.get('X-Admin-Token') or '').strip()
    if not given:
        return False
    try:
        return hmac.compare_digest(given, token)
    except (TypeError, ValueError):
        return False


def _request_headers(headers):
    """Headers for one CDN read. Extraction headers replace the generic browser ones."""
    merged = {'User-Agent': extract.UA}
    for key, value in (headers or {}).items():
        if value is None or value == '':
            continue
        merged[str(key)] = str(value)
    return merged


def _open_media(url, proxy=None, timeout=60, headers=None):
    """Fetch one media URL. proxy is set only for the last-resort retry."""
    req = urllib.request.Request(url, headers=_request_headers(headers))
    if not proxy:
        return urllib.request.urlopen(req, timeout=timeout)
    handler = urllib.request.ProxyHandler({'http': proxy, 'https': proxy})
    return urllib.request.build_opener(handler).open(req, timeout=timeout)


def _open_impersonated(url, headers=None, timeout=60):
    """Same headers, with a browser TLS fingerprint. Used after a plain CDN read is refused."""
    from curl_cffi import requests as curl_requests
    response = curl_requests.get(
        url, headers=_request_headers(headers), impersonate='chrome',
        timeout=timeout, stream=True, allow_redirects=True,
    )
    if response.status_code >= 400:
        response.close()
        raise urllib.error.HTTPError(url, response.status_code, 'impersonate', hdrs=None, fp=None)

    class Body:
        def __init__(self):
            self.headers = response.headers
            self._buf = b''
            self._iter = response.iter_content(65536)
            self._response = response

        def read(self, n=-1):
            if n is None or n < 0:
                chunks = [self._buf]
                self._buf = b''
                chunks.extend(self._iter)
                return b''.join(chunks)
            while len(self._buf) < n:
                try:
                    self._buf += next(self._iter)
                except StopIteration:
                    break
            out, self._buf = self._buf[:n], self._buf[n:]
            return out

        def close(self):
            self._response.close()

    return Body()


def _proxy_bound(it, url):
    """A googlevideo address from a proxy lookup carries the proxy's IP (ip=...): only that proxy can read it."""
    host = (urllib.parse.urlparse(url).hostname or '').lower()
    return bool(it.get('proxy_extract')) and host.endswith('googlevideo.com')


def _fetch_upstream(job, it, url, headers=None, proxy_ok=False):
    """Direct bytes first. The proxy is used only when extraction already needed it and this read is blocked,
    or when the planning check found that only the proxy can read this file (proxy_ok)."""
    tier = it.get('proxy_extract') or ('cheap' if proxy_ok else None)
    first = None
    if _proxy_bound(it, url) and _local_proxy(tier, it):
        # A direct read of this address always ends in 403. Skip both doomed tries (about 1.6 s).
        first = RuntimeError('HTTP Error 403: address bound to the extraction proxy')
    else:
        try:
            return _open_media(url, None, headers=headers)
        except Exception as error:
            first = error
        if headers:
            try:
                return _open_impersonated(url, headers)
            except Exception as error:
                first = error
    blocked = _blocked(str(first)) or 'http error 429' in str(first).lower()
    proxy = _item_proxy(job, it, tier) if tier and blocked and not _job_over_proxy_cap(job) else None
    if not proxy:
        raise first
    before = _counter_snap(tier)
    try:
        response = _open_media(url, proxy, headers=headers)
    finally:
        _add_proxy_bytes(job, it, tier, before)
    it['proxy_media'] = tier
    _store_proxy(job)
    print(f"proxy job={job['id']} link={it['n']} media={tier} after a direct read failed", flush=True)
    return response


def _download_tunnel_file(job, it, asset):
    """yt-dlp saves the format itself when the CDN refuses a direct read."""
    folder = os.path.join(job['folder'], f"tunnel-{it['n']}")
    os.makedirs(folder, exist_ok=True)
    overrides = {}
    if asset.get('format_id'):
        overrides['format'] = asset['format_id']
    proxy = _item_proxy(job, it, it.get('proxy_extract'))
    if proxy:
        overrides['proxy'] = proxy
    elif it.get('source_address'):
        overrides['source_address'] = it['source_address']
    saved = dict(it)
    saved['files'] = []
    try:
        engine._download(saved, quality_for(job, it), folder, overrides or None)
    except Exception as error:
        print('tunnel download:', type(error).__name__, flush=True)
        return None
    files = [path for path in (saved.get('files') or []) if os.path.isfile(path)]
    if not files and os.path.isdir(folder):
        files = [os.path.join(folder, name) for name in os.listdir(folder)
                 if os.path.isfile(os.path.join(folder, name)) and not name.endswith('.part')]
    return files[0] if files else None


def open_for_tunnel(job, it, asset):
    """A streaming response, or a filesystem path when yt-dlp had to save the file."""
    upstream = asset.get('upstream')
    if not upstream:
        raise RuntimeError('not found')
    try:
        return _fetch_upstream(job, it, upstream, asset.get('headers') or None, bool(asset.get('proxy_ok')))
    except Exception as error:
        print('tunnel:', type(error).__name__, flush=True)
        path = _download_tunnel_file(job, it, asset)
        if not path:
            raise
        return path


def _boot_proxies():
    global CHEAP_LOCAL, RES_LOCAL
    if CHEAP_UPSTREAM:
        CHEAP_LOCAL, COUNTERS['cheap'] = proxycount.start(CHEAP_UPSTREAM, 'cheap')
        extract.PROBE_PROXY = CHEAP_LOCAL
        print('cheap proxy counter on', CHEAP_LOCAL, flush=True)
    if RES_UPSTREAM:
        RES_LOCAL, COUNTERS['residential'] = proxycount.start(RES_UPSTREAM, 'residential')
        print('residential proxy counter on', RES_LOCAL, flush=True)


def quality_for(job, it):
    """Free YouTube stays at or under YOUTUBE_FREE_MAX_HEIGHT. Audio and other sites are unchanged."""
    quality = str(job.get('quality') or '')
    if quality != 'audio' and it.get('reduced'):
        return str(it['reduced'])
    if it.get('platform') != 'youtube' or quality == 'audio' or job.get('tier') == 'premium':
        return quality
    cap = YOUTUBE_FREE_MAX_HEIGHT if YOUTUBE_FREE_MAX_HEIGHT in HEIGHTS else 720
    try:
        asked = int(quality)
    except (TypeError, ValueError):
        asked = cap
    return str(min(asked, cap))


def youtube_free_refusal(job, it, chosen, limits):
    """A sentence when a free YouTube video is too long or too large to pull through the proxy. None otherwise."""
    if it.get('platform') != 'youtube' or job.get('tier') == 'premium':
        return None
    limits = limits or {}
    try:
        duration = int((chosen or {}).get('duration') or 0)
    except (TypeError, ValueError):
        duration = 0
    limit = int(limits.get('max_duration') or 0)
    if limit and duration > limit:
        mins = max(1, limit // 60)
        return f'This YouTube video is longer than {mins} minutes. Downloads stop at that length.'
    if str(job.get('quality') or '') == 'audio':
        return None
    try:
        size = int((chosen or {}).get('bytes') or 0)
    except (TypeError, ValueError):
        size = 0
    max_bytes = max(0, int(YOUTUBE_FREE_MAX_MB)) * 1_000_000   # decimal MB, so 3000 = 3 GB like MAX_FILE_BYTES
    if max_bytes and size > max_bytes:
        mb = int(YOUTUBE_FREE_MAX_MB)
        label = f'{mb // 1000} GB' if mb >= 1000 and mb % 1000 == 0 else f'{mb} MB'
        return f'This YouTube video is larger than {label}. Free downloads stop at that size.'
    return None


def _asset_url(job, it, index, asset):
    if asset.get('delivery') == 'direct':
        return asset['upstream']
    if asset.get('delivery') == 'link':
        return f"/go/{job['id']}/{it['n']}/{index}"
    if asset.get('delivery') == 'tunnel':
        return f"/tunnel/{job['id']}/{it['n']}/{index}"
    if asset.get('path'):
        return f"/saved/{job['id']}/{it['n']}/{index}"
    return ''


def _publish_assets(job, it):
    it['links'] = []
    for index, asset in enumerate(it.get('assets') or []):
        url = _asset_url(job, it, index, asset)
        if not url:
            continue
        it['links'].append({'name': asset['name'], 'size': asset.get('size') or 0, 'url': url, 'delivery': asset.get('delivery')})


HIKER_SKIP_WORDS = ('longer than', 'live stream', 'larger than', 'unsupported url', 'no links found')


def _hiker_eligible(job, it):
    return ((it.get('platform') or '').lower() == 'instagram' and hikerapi.enabled()
            and quality_for(job, it) != 'audio' and bool(hikerapi.shortcode(it['url'])) and not it.get('hiker_tried'))


def _try_hiker(job, it, sub, filt, limits):
    """Resolve the item through HikerAPI. True when it is done. Raises hikerapi.LimitReached."""
    it['hiker_tried'] = True
    try:
        data = hikerapi.lookup(it['url'], job.get('who') or '?', job.get('tier') == 'premium')
        chosen = extract.hiker_plan(it['url'], job.get('photos'), data, limits['max_duration'])
    except hikerapi.LimitReached:
        raise
    except Exception as error:
        print('hikerapi failed for', it['url'], '->', str(error)[:200], flush=True)
        return False
    key = extractcache.cache_key(it['url'], quality_for(job, it), job.get('photos'), limits['max_duration'])
    CACHE.put(key, chosen, extractcache.ttl_for(chosen, min(EXTRACT_CACHE_SECONDS, hikerapi.CACHE_SECONDS)))
    it['hikerapi'] = True
    it['files'] = []
    if chosen.get('title'):
        it['title'] = chosen['title']
    it['delivery'] = chosen['delivery']
    it['assets'] = chosen.get('assets') or []
    if not it['assets']:
        return False
    _publish_assets(job, it)
    it['state'], it['percent'], it['error'] = 'done', 100, ''
    return True


def _run_item(job, it, kind):
    it['state'], it['error'] = 'extracting', ''
    sub = os.path.join(job['folder'], f"{it['n'] + 1:02d}")
    shutil.rmtree(sub, ignore_errors=True)
    os.makedirs(sub, exist_ok=True)
    limits = job.get('limits') or tiers.limits_for('free', MAX_LINKS, _cap(), MAX_DURATION)
    if engine.is_collection_link(it['url']):
        it['state'], it['error'], it['files'], it['assets'] = 'error', engine.COLLECTION_MESSAGE, [], []
        print('failed:', it['url'], '-> collection link refused', flush=True)
        return
    it['url'] = engine.desktop_link(it['url'])
    _route_time_left(it)
    _assign_initial_proxy(it, job)
    proxy = _item_proxy(job, it, it.get('proxy_tier'))
    source = None
    if not proxy and it.get('proxy_tier') != 'direct' and (
            (it.get('platform') or '').lower() in ROTATE_PLATFORMS or it.get('proxy_tier') == 'ipv6'):
        # A fresh address from the server's own IPv6 /64 for this link: lookup and download both use it,
        # because YouTube binds its file addresses to the IP that asked.
        source = ipv6pool.pick()
    if source:
        it['source_address'] = source
        it['ipv6_tried'] = True
    else:
        it.pop('source_address', None)
        if not proxy and it.get('proxy_tier') in (None, 'direct'):
            it['direct_tried'] = True
    _note_route(it, it.get('proxy_tier'))
    filt = _duration_filter_for(limits['max_duration'])
    quality = quality_for(job, it)
    key = extractcache.cache_key(it['url'], quality, job.get('photos'), limits['max_duration'])
    try:
        if kind == 'instagram':
            time.sleep(1.5)
        chosen = None if proxy else CACHE.get(key)
        if chosen:
            it['cached'] = True
        else:
            before = _counter_snap(it.get('proxy_tier')) if proxy else None
            if proxy:
                it['proxy_extract'] = it.get('proxy_tier')
            notes = {}
            try:
                chosen = extract.plan(it['url'], quality, job.get('photos'), proxy, COOKIES_FILE or None, filt,
                                      source_address=it.get('source_address'), notes=notes)
            finally:
                if proxy:
                    _add_proxy_bytes(job, it, it.get('proxy_tier'), before)
            if notes.get('reduced'):
                chosen['reduced'] = notes['reduced']
            # The lookup itself rides along to the server download, so that does not look the post up again.
            it['info'] = chosen.pop('info', None)
            _remember_chosen(it, chosen)
            # A proxy-extracted URL can be tied to that proxy's address, so it is not reused for a direct visitor.
            if not proxy:
                CACHE.put(key, chosen, extractcache.ttl_for(chosen, EXTRACT_CACHE_SECONDS))
        if chosen.get('reduced'):
            # A long video: the download uses the small size too, and the row says why.
            it['reduced'] = chosen['reduced']
            it['note'] = engine.LONG_VIDEO_NOTE
        refusal = youtube_free_refusal(job, it, chosen, limits)
        if refusal:
            raise RuntimeError(refusal)
        if chosen.get('title'):
            it['title'] = chosen['title']
        it['delivery'] = chosen['delivery']
        it['assets'] = chosen.get('assets') or []
        if chosen['delivery'] in ('server', 'mixed') or chosen.get('server_video'):
            _download_on_server(job, it, sub, filt)
        if it.get('assets') or it.get('files'):
            _publish_assets(job, it)
            it['state'], it['percent'], it['error'] = 'done', 100, ''
            return
        raise RuntimeError('Nothing to download was found in this post.')
    except Exception as e:
        msg = engine.friendly(e)
        raw = str(e)
        if 'proxy_job_cap' in raw.lower() or (it.get('proxy_tier') in ('cheap', 'residential') and _job_over_proxy_cap(job)):
            # This job used up its proxy allowance (about 100 MB). Stop here with a clear reason.
            _add_proxy_bytes(job, it, it.get('proxy_tier'), None)
            it['state'], it['error'], it['files'], it['assets'] = 'error', _proxy_cap_message(), [], []
            print('failed:', it['url'], '-> proxy cap for this job', flush=True)
            return
        # Age or login gate: HikerAPI right away (it is billed, so only here and as a last resort).
        if _hiker_eligible(job, it) and extract._gated(raw):
            try:
                if _try_hiker(job, it, sub, filt, limits):
                    return
            except hikerapi.LimitReached as limit:
                it['state'], it['error'], it['files'], it['assets'] = 'error', str(limit), [], []
                print('failed:', it['url'], '-> hikerapi free limit', flush=True)
                return
        if 'unsupported url' in raw.lower():
            host = (urllib.parse.urlsplit(it['url']).hostname or 'this site').removeprefix('www.')
            msg = f'{host} is not supported. Paste a link to a single video, photo or post from a supported site.'
        # Instagram's bare 400 is a refusal of this address, so it takes the same proxy path as a block.
        refused = _blocked(raw) or _blocked(msg) or (
            (it.get('platform') or '').lower() == 'instagram' and extract.bad_request(raw))
        # Erome answers a server address with an empty album page; the same link opens for a normal visitor.
        if not refused and _empty_for_visitors(it, raw):
            refused = True
        if refused and it.get('proxy_tier') is None:
            _note_direct_refused(it.get('platform'))
        # The cheap proxy hands out a new address per connection, so one more cheap try usually passes
        # a bot check. That comes before any dearer proxy.
        cheap_again = (refused and it.get('proxy_tier') == 'cheap' and not it.get('cheap_retried')
                       and (it.get('platform') or '').lower() in CHEAP_RETRY_PLATFORMS and not _job_over_proxy_cap(job))
        if cheap_again:
            it['cheap_retried'] = True
        # A WARP exit was bot-checked: put it aside (the host renews its anonymous registration in the background,
        # within its limits) and go on to the next exit of the pool, then the paid proxy.
        # A SOCKS port that refuses means that exit is being renewed or restarted: also move on to the next exit.
        low = raw.lower()
        warp_conn = (it.get('proxy_tier') == 'warp' and not refused
                     and 'socks' in low and ('refused' in low or 'failed to establish' in low or 'timed out' in low))
        # A site without a pool of its own that refuses a WARP or Proton exit is that site's rule, not a sign the exit is
        # burned: only a dead connection sets such an exit aside, so YouTube keeps its exits.
        site_refusal = refused and (warp.shared(it.get('platform')) or proton.shared(it.get('platform')))
        if it.get('proxy_tier') == 'warp' and (refused or warp_conn) and it.get('warp_exit') and not site_refusal:
            warp.bad(it['warp_exit'], f"{it['platform']} bot check" if refused else 'connection refused', renew=refused)
        # The same for a Proton exit: a bot check or a refused connection sets it aside and the next hop is tried.
        proton_conn = (it.get('proxy_tier') == 'proton' and not refused
                       and 'socks' in low and ('refused' in low or 'failed to establish' in low or 'timed out' in low))
        if it.get('proxy_tier') == 'proton' and (refused or proton_conn) and it.get('proton_exit') and not site_refusal:
            proton.bad(it['proton_exit'], f"{it['platform']} bot check" if refused else 'connection refused')
            if refused and any(w in low for w in ('not a bot', 'sign in to confirm')):
                proton.bot_checked(it['proton_exit'], it.get('platform'))
        warp_conn = warp_conn or proton_conn
        # An IPv6 hop to a site that has no IPv6 address cannot connect at all: go on to the next step.
        ipv6_conn = (it.get('proxy_tier') == 'ipv6' and not refused
                     and any(w in low for w in ('network is unreachable', 'no route to host', 'no address associated',
                                                'cannot assign requested address', 'address family not supported',
                                                'address family for hostname', 'failed to resolve')))
        warp_conn = warp_conn or ipv6_conn
        # A dead WARP/Proton exit without the word "socks" in the error (yt-dlp often says only "Connection refused"):
        # skip that exit for a while and go on to the next route.
        if it.get('proxy_tier') in ('warp', 'proton') and not refused and any(
                w in low for w in ('connection refused', 'failed to establish', 'timed out')):
            exit_url = it.get('warp_exit') if it.get('proxy_tier') == 'warp' else it.get('proton_exit')
            if 'refused' in low:
                warp.mark_dead(exit_url)
            if it.get('proxy_tier') == 'warp' and exit_url:
                warp.bad(exit_url, 'connection refused', renew=False)
            elif exit_url:
                proton.bad(exit_url, 'connection refused')
        # Every other retryable failure (network, 403/429, geo block, a bot check the words above missed, an empty
        # answer that may be the address) also walks the remaining routes, within the per-link time limit.
        retry_any = (not _final_failure(raw, msg)) and _retryable(raw, msg)
        within_time = _route_time_left(it)
        if (refused or warp_conn or retry_any) and within_time and (cheap_again or _advance_proxy(it, job)):
            it['files'] = []
            it['assets'] = []
            it.pop('info', None)
            it['state'], it['error'], it['percent'] = 'queued', '', 0
            shutil.rmtree(sub, ignore_errors=True)
            with LOCK:
                # Straight back to the front: this link already waited its turn once.
                _enqueue(kind, job.get('tier') or 'free', (job['id'], it['n']), front=True)
            with WAKE:
                WAKE.notify_all()
            print('proxy fallback for', it['platform'], it.get('proxy_tier'), 'again' if cheap_again else '', flush=True)
            return
        if any(w in msg.lower() for w in RATE_WORDS) and it['tries'] < len(RETRY_AFTER):
            it['not_before'] = time.time() + RETRY_AFTER[it['tries']]
            it['tries'] += 1
            it['files'] = []
            it['assets'] = []
            it['state'], it['error'] = 'queued', 'The site is busy; trying again in a minute.'
            with LOCK:
                _enqueue(kind, job.get('tier') or 'free', (job['id'], it['n']))
            with WAKE:
                WAKE.notify_all()
            return
        # Last resort for an Instagram post after every free way failed.
        if _hiker_eligible(job, it) and not any(w in msg.lower() for w in HIKER_SKIP_WORDS):
            try:
                if _try_hiker(job, it, sub, filt, limits):
                    return
            except hikerapi.LimitReached as limit:
                msg = str(limit)
        it['state'], it['error'], it['files'] = 'error', msg, []
        print('failed:', it['url'], '->', raw[:300], '| routes:', ','.join(it.get('routes') or []), flush=True)


def _fetch_media(job, it, sub, match_filter, proxy):
    overrides = {'match_filter': match_filter} if match_filter else {}
    tier = it.get('proxy_extract') if proxy else None
    before = _counter_snap(tier) if proxy else None
    if proxy:
        overrides['proxy'] = proxy
        # Every HLS piece through the proxy waits on its own proxy connection (1-8 s), so more of them
        # run at once. The bytes are the same; only the waiting overlaps.
        overrides['concurrent_fragment_downloads'] = PROXY_FRAGMENT_THREADS
    elif it.get('source_address'):
        # The same IPv6 address that made the lookup: YouTube file addresses only open for that IP.
        overrides['source_address'] = it['source_address']
    try:
        info = it.get('info')
        if info:
            try:
                engine.download_info(it, quality_for(job, it), sub, info, overrides or None)
                return None
            except Exception as error:
                # A saved lookup can go stale (signed URLs expire). The ordinary path looks it up again.
                print('saved lookup failed:', type(error).__name__, str(error)[:160], flush=True)
                it['files'] = []
        engine._download(it, quality_for(job, it), sub, overrides or None)
        return None
    except Exception as error:
        return error
    finally:
        if proxy and tier:
            _add_proxy_bytes(job, it, tier, before)


def _media_unreliable(err):
    """True when a proxy hop failed TLS or returned an empty body; a retry or residential hop can help.

    Does not include ordinary site errors. TLS verification stays on.
    """
    text = str(err or '').lower()
    return any(s in text for s in (
        'certificate verify failed',
        'self-signed certificate',
        'certificate_verify_failed',
        'the downloaded file is empty',
        'unable to download video data',
    ))


MEDIA_FREE_HOPS = max(0, _int_env('MEDIA_FREE_HOPS', 3))   # Proton exits tried after a refused file download


def _media_route_failed(err):
    """The file download (not the lookup) failed in a way another exit can fix: 403, bot check, empty file, TLS."""
    return _media_unreliable(err) or _blocked(f'{err}\n{engine.friendly(err)}')


def _reextract_and_fetch(job, it, sub, match_filter, tier):
    """Look the link up again through the proxy of `tier` ('proton' or 'residential') and save the file there.
    -> the error, or None when the file was saved."""
    it['files'] = []
    it.pop('info', None)
    it['proxy_tier'] = it['proxy_extract'] = tier
    proxy = _item_proxy(job, it, tier)
    limits = job.get('limits') or tiers.limits_for('free', MAX_LINKS, _cap(), MAX_DURATION)
    try:
        chosen = extract.plan(
            it['url'], quality_for(job, it), job.get('photos'), proxy, COOKIES_FILE or None,
            _duration_filter_for(limits['max_duration']))
        if chosen.get('title'):
            it['title'] = chosen['title']
        it['info'] = chosen.pop('info', None)
        _remember_chosen(it, chosen)
        if chosen.get('assets'):
            it['assets'] = chosen['assets']
    except Exception as error:
        return error
    err = _fetch_media(job, it, sub, match_filter, proxy)
    if err is None:
        it['proxy_media'] = tier
        _store_proxy(job)
    return err


def _download_on_server(job, it, sub, match_filter):
    """Save a merged file or an MP3 on this machine.

    The download is direct even when extraction used a proxy. The proxy carries the
    file only when that direct read is blocked, which is what an IP-bound URL does.
    """
    it['state'] = 'downloading'
    if (it.get('info') and it.get('proxy_extract') and _item_proxy(job, it, it['proxy_extract'])
            and (it.get('platform') or '').lower() == 'youtube'):
        # YouTube media addresses from a proxy lookup carry the proxy's IP; a direct try would only be refused.
        # Other sites keep the direct try first, which saves proxy data when their CDN is not address-bound.
        err = RuntimeError('HTTP Error 403: Forbidden (lookup made through the proxy)')
    else:
        err = _fetch_media(job, it, sub, match_filter, None)
    # A file read refused on this server's address (403, 429 from i.imgur.com, a dead connection...) goes through
    # the route that made the lookup.
    if err and it.get('proxy_extract') and (_blocked(f'{err}\n{engine.friendly(err)}')
                                            or _retryable(str(err), engine.friendly(err))):
        proxy = _item_proxy(job, it, it['proxy_extract'])
        if proxy:
            it['files'] = []
            err = _fetch_media(job, it, sub, match_filter, proxy)
            if err is None:
                it['proxy_media'] = it['proxy_extract']
                _store_proxy(job)
    # A bad cheap-proxy exit can fail TLS or return an empty file. Retry once on the same
    # proxy (a new address), then re-extract and download through the residential proxy.
    if err and _media_unreliable(err) and it.get('proxy_extract') and not it.get('media_retried'):
        it['media_retried'] = True
        proxy = _item_proxy(job, it, it['proxy_extract'])
        if proxy:
            it['files'] = []
            it.pop('info', None)
            err = _fetch_media(job, it, sub, match_filter, proxy)
            if err is None:
                it['proxy_media'] = it['proxy_extract']
                _store_proxy(job)
    # The lookup went through a free exit (WARP or Proton) but the file itself was refused (403, bot check, empty
    # file): look the link up again through the next free Proton exits before any paid proxy.
    if (err and _media_route_failed(err) and (it.get('platform') or '').lower() in RES_PLATFORMS
            and it.get('proxy_extract') in ('warp', 'proton')):
        hops = 0
        # the Proton exit that gave the refused answer (the loop condition below already picks the next one)
        prev_exit = it.get('proton_exit') if it.get('proxy_extract') == 'proton' else None
        while err and _media_route_failed(err) and hops < MEDIA_FREE_HOPS and _assign_proton(it):
            hops += 1
            if any(w in str(err).lower() for w in ('not a bot', 'sign in to confirm')) and prev_exit:
                proton.bad(prev_exit, f"{it['platform']} bot check")
                proton.bot_checked(prev_exit, it.get('platform'))
            prev_exit = it.get('proton_exit')
            print(f"media fallback for {it['platform']}: proton hop {hops}", flush=True)
            err = _reextract_and_fetch(job, it, sub, match_filter, 'proton')
    # Paid residential proxy: only when it is configured, not out of data (407), and the job is under its cap.
    if (err and _media_unreliable(err) and (it.get('platform') or '').lower() in RES_PLATFORMS
            and it.get('proxy_extract') != 'residential' and _paid_ready('residential')
            and not _job_over_proxy_cap(job)):
        err = _reextract_and_fetch(job, it, sub, match_filter, 'residential')
    it.pop('info', None)   # a lookup can be large (every format); it is not needed once the file is saved
    files = [f for f in it.get('files') or [] if os.path.isfile(f) and not _still_frame(f)]
    if job.get('photos') and not any(a.get('upstream') for a in it.get('assets') or []):
        images = photos.download_images(it['url'], sub, proxy=None, cookies=COOKIES_FILE or None)
        files = [f for f in files if not photos.is_image(f)] + images
    kept, skipped = [], False
    for path in files:
        size = os.path.getsize(path)
        if job.get('bytes', 0) + size > MAX_JOB_BYTES:
            skipped = True
            try:
                os.remove(path)
            except OSError:
                pass
            continue
        job['bytes'] = job.get('bytes', 0) + size
        kept.append(path)
    files = kept
    if not files and (err or skipped) and not it.get('assets'):
        if skipped and not err:
            raise RuntimeError(engine.batch_limit_message(MAX_JOB_BYTES))
        raise err or RuntimeError('Nothing to download was found in this post.')
    for path in files:
        it.setdefault('assets', []).append({
            'name': os.path.basename(path),
            'upstream': '',
            'delivery': 'server',
            'size': os.path.getsize(path),
            'path': path,
        })
    it['files'] = files
    it['delivery'] = 'server' if not any(a.get('delivery') in ('direct', 'tunnel') for a in it['assets']) else 'mixed'


def promote_to_tunnel(job, n, index):
    """The browser could not read a direct URL. Stream that one file through this server instead."""
    it = job['items'][n]
    asset = it['assets'][index]
    if asset.get('delivery') != 'direct' or not asset.get('upstream'):
        return
    asset['delivery'] = 'tunnel'
    kinds = {a.get('delivery') for a in it['assets']}
    it['delivery'] = 'tunnel' if kinds == {'tunnel'} else 'mixed'
    _publish_assets(job, it)


def worker(kind):
    while True:
        got = _next(kind)
        if not got:
            with WAKE:
                WAKE.wait(5)
            continue
        job, it = got
        _run_item(job, it, kind)
        _finish_if_done(job)


def _finish_if_done(job):
    with LOCK:
        if job['done'] or any(i['state'] in ACTIVE for i in job['items']):
            return
        job['done'] = 'packing'
    try:
        _publish(job)
    except Exception as e:
        job['zip_error'] = 'The files could not be prepared for download. Please try again.'
        print('publish:', job['id'], e, flush=True)
    job['expires'] = time.time() + KEEP
    deliveries = [link.get('delivery') for i in job['items'] for link in (i.get('links') or [])]
    job['client_zip'] = bool(deliveries)
    if not deliveries and not job.get('zip'):
        job['zip_error'] = job.get('zip_error') or 'Nothing could be downloaded from these links.'
    job['done'] = True
    _log_proxy(job)
    _log_results(job)


def _log_results(job):
    done = failed = 0
    wait = _wait_seconds(job)
    report = _store_proxy(job)
    for it in job['items']:
        links = it.get('links') or []
        ok = it.get('state') == 'done' and bool(links)
        done += 1 if ok else 0
        failed += 0 if ok else 1
        size = sum(int(l.get('size') or 0) for l in links)
        fields = _job_log_fields(job, it)
        fields.update(job=job['id'], n=it['n'], ok=ok, state=it.get('state'),
                      error=(it.get('error') or '')[:120], files=len(links), bytes=size,
                      delivery=sorted({str(l.get('delivery')) for l in links}) or None,
                      wait=wait, proxy_bytes=int(it.get('proxy_bytes') or 0),
                      proxy=meta.proxy_tier(it), routes=list(it.get('routes') or [])[:12])
        if not ok:
            fields['fail'] = meta.fail_reason(it.get('error'))
        log_event('item_result', **fields)
    log_event('job_result', job=job['id'], done=done, failed=failed, zip=bool(job.get('zip')),
              client_zip=bool(job.get('client_zip')), bytes=job.get('bytes', 0), wait=wait,
              proxy_bytes=int((report or {}).get('bytes') or 0), proxy=meta.job_proxy_tier(job),
              **_job_log_fields(job))


def _failure_report(job):
    failed = [it for it in job['items'] if it['state'] == 'error']
    if not failed:
        return None
    lines = [
        'Bulk Media Downloader',
        'These links could not be downloaded. The other files in this ZIP are the ones that worked.',
        '',
    ]
    for it in failed:
        lines.append(it['url'])
        lines.append('  ' + (it['error'] or 'Unknown error'))
        lines.append('')
    return '\n'.join(lines)


def _publish(job):
    """Every successful file under a short name, plus one ZIP. A short failure report is inside the ZIP."""
    files = [(it, f) for it in job['items'] if it['state'] == 'done' for f in it['files'] if os.path.isfile(f)]
    if not files:
        return
    names, used = [], set()
    for it, f in files:
        name = os.path.basename(f)
        base, ext = os.path.splitext(name)
        k = 2
        while name.lower() in used:
            name = f'{base} ({k}){ext}'
            k += 1
        used.add(name.lower())
        names.append((it, f, name))
    report = _failure_report(job)
    report_path = None
    if report:
        report_path = os.path.join(job['folder'], 'failures.txt')
        with open(report_path, 'w', encoding='utf-8') as fh:
            fh.write(report)
    zip_path = os.path.join(job['folder'], 'Bulk Media Downloader.zip')
    import zipfile
    with zipfile.ZipFile(zip_path, 'w', zipfile.ZIP_STORED, allowZip64=True) as z:
        for _, f, name in names:
            z.write(f, name)
        if report_path:
            z.write(report_path, 'failures.txt')
    zip_name = f"Bulk Media Downloader {time.strftime('%Y-%m-%d %H-%M', time.gmtime(job['created']))}.zip"
    for idx, (it, f, name) in enumerate(names):
        size = os.path.getsize(f)
        if not it.get('links'):
            if _s3:
                key = f"{job['id']}/{idx}{os.path.splitext(name)[1]}"
                _put(f, key)
                it['links'].append({'name': name, 'size': size, 'url': _link(key, name), 'delivery': 'server'})
            else:
                it['links'].append({'name': name, 'size': size, 'url': f"/files/{job['id']}/{idx}", 'delivery': 'server'})
        job.setdefault('_paths', []).append(f)
    zsize = os.path.getsize(zip_path)
    if _s3:
        _put(zip_path, f"{job['id']}/all.zip")
        job['zip'] = {'name': zip_name, 'size': zsize, 'url': _link(f"{job['id']}/all.zip", zip_name)}
        shutil.rmtree(job['folder'], ignore_errors=True)
    else:
        job['zip'] = {'name': zip_name, 'size': zsize, 'url': f"/files/{job['id']}/zip"}
        job['_zip_path'] = zip_path


def _pump(src, out, size, **ctx):
    """Copy a file to the visitor and log how many bytes left this server and whether the copy finished."""
    sent, finished = 0, False
    ctx['via'] = ctx.pop('kind', '')   # log_event's first argument is called kind; passing it twice raised TypeError after every pump
    job = JOBS.get(ctx.get('job'))
    if job:
        item = None
        n = ctx.get('n')
        if isinstance(n, int) and 0 <= n < len(job['items']):
            item = job['items'][n]
        for key, value in _job_log_fields(job, item).items():
            ctx.setdefault(key, value)
    try:
        while True:
            chunk = src.read(1 << 16)
            if not chunk:
                finished = True
                break
            out.write(chunk)
            sent += len(chunk)
    except (BrokenPipeError, ConnectionResetError):
        pass
    finally:
        log_event('hit', status=200, bytes=sent, expected=size, complete=finished and (not size or sent >= int(size)), **ctx)


def janitor():
    """Deletes finished jobs after KEEP seconds. A download that is still running is left alone."""
    while True:
        time.sleep(60)
        now = time.time()
        for jid, job in list(JOBS.items()):
            running = job['done'] == 'packing' or any(i['state'] in ACTIVE for i in job['items'])
            stuck = now - job['created'] > max(KEEP * 6, 6 * 3600)
            if stuck or (job['done'] is True and now > job['expires']):
                with LOCK:
                    JOBS.pop(jid, None)
                for counter in COUNTERS.values():
                    counter.forget(jid)
                shutil.rmtree(job['folder'], ignore_errors=True)
                _delete_prefix(jid + '/')


def downloads_idle():
    return not any(i['state'] == 'downloading' or job['done'] == 'packing' for job in list(JOBS.values()) for i in job['items'])


def public(job):
    phase = 'done' if job['done'] is True else ('packing' if job['done'] == 'packing' else 'running')
    out = {'id': job['id'], 'done': job['done'] is True, 'phase': phase, 'expires': job['expires'],
           'zip': job['zip'], 'zip_error': job['zip_error'], 'client_zip': bool(job.get('client_zip')),
           'proxy': job.get('proxy') or {'extract': False, 'media': False, 'bytes': 0},
           'items': [{k: it[k] for k in ('n', 'url', 'platform', 'state', 'percent', 'title', 'error', 'note', 'links', 'delivery')
                      if k in it}
                     for it in job['items']]}
    if job.get('notice'):
        out['notice'] = job['notice']
    return out


def config_public(limits=None):
    limits = limits or tiers.limits_for('free', MAX_LINKS, _cap(), MAX_DURATION)
    cap = limits['max_quality'] if limits['max_quality'] in HEIGHTS else _cap()
    return {
        'tier': limits['name'],
        'ads': limits['ads'],
        'priority': limits['priority'],
        'price': limits.get('price') or '0',
        'max_links': limits['max_links'],
        'max_quality': str(cap),
        'qualities': [str(h) for h in HEIGHTS if h <= cap],
        'max_duration_seconds': limits['max_duration'],
        'youtube_free_max_height': YOUTUBE_FREE_MAX_HEIGHT if YOUTUBE_FREE_MAX_HEIGHT in HEIGHTS else 720,
        'max_file_bytes': MAX_FILE_BYTES,
        'max_job_bytes': MAX_JOB_BYTES,
        'keep_seconds': KEEP,
        'links_per_hour': LINKS_PER_HOUR,
        'turnstile_site_key': TURNSTILE_SITE_KEY or None,
        'turnstile_required': False,
        'plans': {
            'free': {'price': '0', 'max_links': MAX_LINKS, 'max_quality': _cap(), 'max_duration': MAX_DURATION, 'ads': True},
        },
        'premium_sales': os.environ.get('PREMIUM_SALES', '').strip() == '1',
    }


def verify_turnstile(token, ip):
    """None when the visitor may continue. A string is the error to show. Off when TURNSTILE_SECRET is unset."""
    if not TURNSTILE_SECRET:
        return None
    if not isinstance(token, str) or not token.strip() or len(token) > 2048:
        return 'The check that you are a person failed. Reload the page and try again.'
    data = urllib.parse.urlencode({'secret': TURNSTILE_SECRET, 'response': token.strip(), 'remoteip': ip}).encode()
    req = urllib.request.Request('https://challenges.cloudflare.com/turnstile/v0/siteverify', data=data,
                                 headers={'Content-Type': 'application/x-www-form-urlencoded'})
    try:
        with urllib.request.urlopen(req, timeout=10) as r:
            body = json.loads(r.read().decode())
    except Exception as e:
        print('turnstile:', type(e).__name__, flush=True)
        return 'The check that you are a person could not be completed. Try again.'
    if not body.get('success'):
        return 'The check that you are a person failed. Reload the page and try again.'
    host = (body.get('hostname') or '').lower()
    if not host or host not in TURNSTILE_HOSTNAMES:
        return 'The check that you are a person failed. Reload the page and try again.'
    action = body.get('action')
    if action and action != 'download':
        return 'The check that you are a person failed. Reload the page and try again.'
    return None


# ------------------------------------------------------------------ http
def _origin_allowed(origin):
    if not origin:
        return False
    if origin.rstrip('/') in ORIGINS:
        return True
    try:
        u = urlparse(origin)
    except ValueError:
        return False
    return u.scheme in ('http', 'https') and u.hostname in ('localhost', '127.0.0.1')


class H(BaseHTTPRequestHandler):
    server_version = 'BMD'
    sys_version = ''

    def log_message(self, *a):
        pass

    def _cors(self):
        origin = self.headers.get('Origin', '')
        if _origin_allowed(origin):
            self.send_header('Access-Control-Allow-Origin', origin)
            self.send_header('Vary', 'Origin')
            self.send_header('Access-Control-Allow-Methods', 'GET, POST, OPTIONS')
            self.send_header('Access-Control-Allow-Headers', 'Content-Type, Authorization, X-License')
            self.send_header('Access-Control-Allow-Credentials', 'true')
            self.send_header('Access-Control-Max-Age', '600')

    def send_json(self, code, body, cookie=None, private=False):
        data = json.dumps(body).encode()
        self.send_response(code)
        if not private:
            self._cors()
        if cookie:
            self.send_header('Set-Cookie', cookie)
        if private:
            self.send_header('X-Robots-Tag', 'noindex, nofollow, noarchive')
            self.send_header('Referrer-Policy', 'no-referrer')
            self.send_header('X-Frame-Options', 'DENY')
        self.send_header('Content-Type', 'application/json')
        self.send_header('Cache-Control', 'no-store')
        self.send_header('Content-Length', str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def send_html(self, code, html, cookie=None):
        data = html.encode('utf-8') if isinstance(html, str) else html
        self.send_response(code)
        if cookie:
            self.send_header('Set-Cookie', cookie)
        self.send_header('Content-Type', 'text/html; charset=utf-8')
        self.send_header('X-Robots-Tag', 'noindex, nofollow, noarchive')
        self.send_header('Referrer-Policy', 'no-referrer')
        self.send_header('X-Frame-Options', 'DENY')
        self.send_header('Cache-Control', 'no-store')
        self.send_header('Content-Length', str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def _session_email(self):
        return auth.session_email(self.headers.get('Cookie'))

    def _tier_name(self):
        email = self._session_email()
        if email and fastspring.premium_for_email(email):
            return auth.effective_tier(email)
        if LICENSES.lookup(tiers.token_from_headers(self.headers)) == 'premium':
            return 'premium'
        return 'free'

    def _limits(self):
        return tiers.limits_for(self._tier_name(), MAX_LINKS, _cap(), MAX_DURATION)

    def who(self):
        peer = self.client_address[0] if self.client_address else ''
        return geo.client_ip(self.headers, peer) or '?'

    def visitor_country_lang(self):
        peer = self.client_address[0] if self.client_address else ''
        country = geo.country_for_request(self.headers, peer) or '?'
        lang = meta.browser_lang(self.headers.get('Accept-Language'))
        return country, lang


    def _stats_query(self):
        query = urllib.parse.parse_qs(urlparse(self.path).query)
        start = (query.get('start') or query.get('from') or [''])[0]
        end = (query.get('end') or query.get('to') or [''])[0]
        days = (query.get('days') or [''])[0]
        try:
            days = int(days) if days else 14
        except (TypeError, ValueError):
            days = 14
        return stats.summarize(LOG_DIR or '/data/logs', days=days, start=start or None, end=end or None)

    def stats_page(self):
        if not dashboard.password_set():
            return self.send_json(404, {'error': 'not found'})
        if dashboard.session_ok(self.headers.get('Cookie')):
            return self.send_html(200, dashboard.dashboard_html())
        return self.send_html(200, dashboard.login_html())

    def stats_data(self):
        if not dashboard.password_set():
            return self.send_json(404, {'error': 'not found'}, private=True)
        if not dashboard.session_ok(self.headers.get('Cookie')):
            return self.send_json(401, {'error': 'Unauthorized'}, private=True)
        return self.send_json(200, self._stats_query(), private=True)

    def stats_login(self):
        if not dashboard.password_set():
            return self.send_json(404, {'error': 'not found'})
        raw = self.rfile.read(min(int(self.headers.get('Content-Length') or 0), 4000)) or b''
        password = dashboard.form_password(raw, self.headers)
        ip = self.who()
        secure = dashboard.use_secure(self.headers)
        if not dashboard.login_allowed(ip):
            return self.send_html(429, dashboard.login_html('Please wait and try again.'))
        if not dashboard.password_ok(password):
            dashboard.login_fail(ip)
            return self.send_html(401, dashboard.login_html('Wrong password. Try again.'))
        dashboard.login_ok(ip)
        self.send_response(303)
        self.send_header('Set-Cookie', dashboard.cookie_header(dashboard.make_session(), secure))
        self.send_header('Location', '/stats')
        self.send_header('X-Robots-Tag', 'noindex, nofollow, noarchive')
        self.send_header('Cache-Control', 'no-store')
        self.send_header('Content-Length', '0')
        self.end_headers()

    def stats_logout(self):
        self.send_response(303)
        self.send_header('Set-Cookie', dashboard.clear_cookie(dashboard.use_secure(self.headers)))
        self.send_header('Location', '/stats')
        self.send_header('X-Robots-Tag', 'noindex, nofollow, noarchive')
        self.send_header('Cache-Control', 'no-store')
        self.send_header('Content-Length', '0')
        self.end_headers()

    def admin_stats(self):
        token = (os.environ.get('ADMIN_STATS_TOKEN') or '').strip()
        if not token:
            return self.send_json(404, {'error': 'not found'})
        if not _admin_token_ok(self.headers):
            return self.send_json(401, {'error': 'Unauthorized'})
        query = urllib.parse.parse_qs(urlparse(self.path).query)
        try:
            days = int((query.get('days') or ['14'])[0])
        except (TypeError, ValueError):
            days = 14
        days = max(1, min(days, LOG_KEEP_DAYS))
        return self.send_json(200, stats.summarize(LOG_DIR or '/data/logs', days))

    def do_OPTIONS(self):
        self.send_response(204)
        self._cors()
        self.end_headers()

    def do_GET(self):
        path = urlparse(self.path).path
        if path == '/healthz':
            try:
                from yt_dlp.version import __version__
            except Exception:
                __version__ = '?'
            return self.send_json(200, {'ok': True, 'yt_dlp': __version__, 'deno': bool(engine._tool('deno')),
                                        'bucket': bool(_s3), 'jobs': len(JOBS),
                                        'proxy_bytes': {name: counter.snapshot() for name, counter in COUNTERS.items()},
                                        'proxy_job_cap_mb': proxycount.JOB_CAP_BYTES // (1024 * 1024),
                                        'warp': bool(warp.enabled() and warp.usable('youtube')),
                                        'proton': bool(proton.enabled()),
                                        'proton_youtube': proton.youtube_status(),
                                        'po_token_server': potserver.status(),
                                        'ipv6_rotation': bool(ipv6pool.network()),
                                        'hikerapi': dict(hikerapi.calls, enabled=hikerapi.enabled())})
        if path == '/api/config':
            return self.send_json(200, config_public(self._limits()))
        if path == '/api/account':
            return self.send_json(200, auth.account_for(self._session_email()))
        if path == '/api/license':
            query = urllib.parse.parse_qs(urlparse(self.path).query)
            session = (query.get('session_id') or query.get('session') or [''])[0]
            order = (query.get('order') or [''])[0]
            found = fastspring.lookup_session(session) if session else fastspring.lookup_order(order)
            if not found or found['status'] != 'active':
                return self.send_json(404, {'ok': False, 'status': (found or {}).get('status') or 'pending'})
            return self.send_json(200, {'ok': True, 'status': 'active', 'email': found['email']})
        m = re.fullmatch(r'/api/jobs/([0-9a-f]{16})', path)
        if m:
            job = JOBS.get(m.group(1))
            return self.send_json(200, public(job)) if job else self.send_json(404, {'error': 'This download has expired.'})
        m = re.fullmatch(r'/files/([0-9a-f]{16})/(zip|\d+)', path)
        if m:
            return self.send_file(m.group(1), m.group(2))
        m = re.fullmatch(r'/go/([0-9a-f]{16})/(\d+)/(\d+)', path)
        if m:
            return self.redirect_asset(m.group(1), int(m.group(2)), int(m.group(3)))
        m = re.fullmatch(r'/(tunnel|saved)/([0-9a-f]{16})/(\d+)/(\d+)', path)
        if m:
            return self.stream_asset(m.group(1), m.group(2), int(m.group(3)), int(m.group(4)))
        if path == '/api/admin/stats':
            return self.admin_stats()
        if path in ('/stats', '/stats/'):
            return self.stats_page()
        if path == '/stats/data':
            return self.stats_data()
        return self.send_json(404, {'error': 'not found'})

    def redirect_asset(self, jid, n, index):
        """Send the browser to the CDN. This response has no media bytes."""
        job = JOBS.get(jid)
        if not job or n >= len(job['items']):
            return self.send_json(404, {'error': 'This download has expired.'})
        assets = job['items'][n].get('assets') or []
        if index >= len(assets):
            return self.send_json(404, {'error': 'not found'})
        target = assets[index].get('upstream') or ''
        if not target.startswith('https://') and not target.startswith('http://'):
            return self.send_json(404, {'error': 'not found'})
        log_event('hit', via='go', job=jid, n=n, i=index, status=302, visitor=ip_hash(self.who()),
                  **_job_log_fields(job, job['items'][n] if n < len(job['items']) else None))
        self.send_response(302)
        self._cors()
        self.send_header('Location', target)
        self.send_header('Referrer-Policy', 'no-referrer')
        self.send_header('Cache-Control', 'no-store')
        self.send_header('Content-Length', '0')
        self.end_headers()

    def stream_asset(self, kind, jid, n, index):
        job = JOBS.get(jid)
        if not job or n >= len(job['items']):
            return self.send_json(404, {'error': 'This download has expired.'})
        assets = job['items'][n].get('assets') or []
        if index >= len(assets):
            return self.send_json(404, {'error': 'not found'})
        asset = assets[index]
        name = asset.get('name') or 'file'
        if kind == 'saved':
            path = asset.get('path')
            if not path or not os.path.isfile(path):
                return self.send_json(404, {'error': 'This download has expired.'})
            self.send_response(200)
            self._cors()
            self.send_header('Content-Type', mimetypes.guess_type(path)[0] or 'application/octet-stream')
            self.send_header('Content-Length', str(os.path.getsize(path)))
            self.send_header('Content-Disposition', f"attachment; filename*=UTF-8''{quote(name)}")
            self.send_header('Cache-Control', 'no-store')
            self.end_headers()
            with open(path, 'rb') as fh:
                _pump(fh, self.wfile, os.path.getsize(path), kind='saved', job=jid, n=n, i=index, visitor=ip_hash(self.who()))
            return
        upstream = asset.get('upstream')
        if not upstream:
            return self.send_json(404, {'error': 'not found'})
        try:
            opened = open_for_tunnel(job, job['items'][n], asset)
        except Exception:
            return self.send_json(502, {'error': 'The file could not be streamed. Try again.'})
        if isinstance(opened, str):
            size = os.path.getsize(opened)
            if size > MAX_FILE_BYTES:
                return self.send_json(413, {'error': 'This file is larger than the free size limit.'})
            self.send_response(200)
            self._cors()
            self.send_header('Content-Type', mimetypes.guess_type(opened)[0] or 'video/mp4')
            self.send_header('Content-Length', str(size))
            self.send_header('Content-Disposition', f"attachment; filename*=UTF-8''{quote(name)}")
            self.send_header('Cache-Control', 'no-store')
            self.end_headers()
            with open(opened, 'rb') as fh:
                _pump(fh, self.wfile, size, kind='tunnel', job=jid, n=n, i=index, visitor=ip_hash(self.who()))
            return
        response = opened
        length = response.headers.get('Content-Length')
        if length and int(length) > MAX_FILE_BYTES:
            response.close()
            return self.send_json(413, {'error': 'This file is larger than the free size limit.'})
        self.send_response(200)
        self._cors()
        self.send_header('Content-Type', response.headers.get('Content-Type') or 'application/octet-stream')
        if length:
            self.send_header('Content-Length', length)
        self.send_header('Content-Disposition', f"attachment; filename*=UTF-8''{quote(name)}")
        self.send_header('Cache-Control', 'no-store')
        self.end_headers()
        try:
            _pump(response, self.wfile, length, kind='tunnel', job=jid, n=n, i=index, visitor=ip_hash(self.who()))
        finally:
            response.close()

    def send_file(self, jid, which):
        job = JOBS.get(jid)
        if not job or job['done'] is not True:
            return self.send_json(404, {'error': 'This download has expired.'})
        if which == 'zip':
            path, name = job.get('_zip_path'), (job['zip'] or {}).get('name', 'download.zip')
        else:
            paths = job.get('_paths') or []
            i = int(which)
            if i >= len(paths):
                return self.send_json(404, {'error': 'not found'})
            path = paths[i]
            name = next((l['name'] for it in job['items'] for l in it['links'] if l['url'].endswith(f'/{i}')), os.path.basename(path))
        if not path or not os.path.isfile(path):
            return self.send_json(404, {'error': 'This download has expired.'})
        self.send_response(200)
        self._cors()
        self.send_header('Content-Type', mimetypes.guess_type(path)[0] or 'application/octet-stream')
        self.send_header('Content-Length', str(os.path.getsize(path)))
        self.send_header('Content-Disposition', f"attachment; filename*=UTF-8''{quote(name)}")
        self.send_header('Cache-Control', 'no-store')
        self.end_headers()
        with open(path, 'rb') as f:
            _pump(f, self.wfile, os.path.getsize(path), kind='zip' if which == 'zip' else 'file', job=jid, n=which,
                  visitor=ip_hash(self.who()))

    def do_POST(self):
        path = urlparse(self.path).path
        if path == '/stats/login':
            return self.stats_login()
        if path == '/stats/logout':
            return self.stats_logout()
        if path == '/api/login':
            try:
                body = json.loads(self.rfile.read(min(int(self.headers.get('Content-Length') or 0), 10_000)) or b'{}')
            except Exception:
                body = {}
            email = body.get('email') if isinstance(body, dict) else ''
            return self.send_json(200, auth.request_link(email, self.who()))
        if path == '/api/login/verify':
            try:
                body = json.loads(self.rfile.read(min(int(self.headers.get('Content-Length') or 0), 10_000)) or b'{}')
            except Exception:
                body = {}
            token = body.get('token') if isinstance(body, dict) else ''
            email = auth.verify_link(token or '')
            if not email:
                return self.send_json(400, {'ok': False, 'error': 'This sign-in link is invalid or has expired.'})
            session = auth.start_session(email)
            return self.send_json(200, {'ok': True, 'email': email}, auth.cookie_header(session, auth.use_secure(self.headers)))
        if path == '/api/logout':
            auth.end_session(auth.cookie_value(self.headers.get('Cookie')))
            return self.send_json(200, {'ok': True}, auth.clear_cookie(auth.use_secure(self.headers)))
        if path == '/api/session/claim':
            try:
                body = json.loads(self.rfile.read(min(int(self.headers.get('Content-Length') or 0), 10_000)) or b'{}')
            except Exception:
                body = {}
            if not isinstance(body, dict):
                body = {}
            found = None
            if body.get('session_id'):
                found = fastspring.lookup_session(body.get('session_id'))
            elif body.get('order'):
                found = fastspring.lookup_order(body.get('order'))
            if not found or found.get('status') != 'active' or not found.get('email'):
                return self.send_json(404, {'ok': False, 'status': (found or {}).get('status') or 'pending'})
            session = auth.start_session(found['email'])
            account = auth.account_for(found['email'])
            account['ok'] = True
            return self.send_json(200, account, auth.cookie_header(session, auth.use_secure(self.headers)))
        if path == '/api/checkout':
            # Premium is no longer sold. Existing licences keep working; nothing new can be bought.
            if os.environ.get('PREMIUM_SALES', '').strip() != '1':
                return self.send_json(410, {'error': 'Premium is no longer sold. The downloader is free.'})
            if stripepay.provider() != 'stripe':
                return self.send_json(409, {'error': 'Checkout is not using Stripe.'})
            if not stripepay.secret_key():
                return self.send_json(503, {'error': 'Stripe is not configured.'})
            try:
                body = json.loads(self.rfile.read(min(int(self.headers.get('Content-Length') or 0), 20_000)) or b'{}')
                plan = body.get('plan') if isinstance(body, dict) else ''
                session = stripepay.create_checkout(plan)
            except ValueError as error:
                return self.send_json(400, {'error': str(error)})
            except Exception:
                return self.send_json(502, {'error': 'Stripe could not start checkout.'})
            return self.send_json(200, session)
        if path == '/api/portal':
            if not stripepay.secret_key():
                return self.send_json(503, {'error': 'Stripe is not configured.'})
            try:
                body = json.loads(self.rfile.read(min(int(self.headers.get('Content-Length') or 0), 20_000)) or b'{}')
            except Exception:
                body = {}
            email = self._session_email()
            row = fastspring.premium_for_email(email) if email else None
            if not row or row.get('status') != 'active' or not row.get('customer_id'):
                return self.send_json(404, {'error': 'No Stripe subscription is linked to this account.'})
            try:
                url = stripepay.create_portal(row['customer_id'])
            except Exception:
                return self.send_json(502, {'error': 'Stripe could not open the subscription page.'})
            return self.send_json(200, {'url': url})
        if path == '/webhooks/stripe':
            length = min(int(self.headers.get('Content-Length') or 0), 1_000_000)
            raw = self.rfile.read(length) if length else b''
            secret = os.environ.get('STRIPE_WEBHOOK_SECRET', '').strip()
            if not secret:
                return self.send_json(503, {'error': 'Webhook secret is not configured.'})
            if not stripepay.signature_ok(raw, self.headers.get('Stripe-Signature') or '', secret):
                return self.send_json(401, {'error': 'Invalid signature.'})
            try:
                event = json.loads(raw.decode('utf-8') or '{}')
            except (UnicodeDecodeError, json.JSONDecodeError):
                return self.send_json(400, {'error': 'Invalid JSON.'})
            stripepay.handle_event(event)
            return self.send_json(200, {'ok': True})
        if path == '/webhooks/fastspring':
            length = min(int(self.headers.get('Content-Length') or 0), 1_000_000)
            raw = self.rfile.read(length) if length else b''
            secret = os.environ.get('FASTSPRING_WEBHOOK_SECRET', '').strip()
            if not secret:
                return self.send_json(503, {'error': 'Webhook secret is not configured.'})
            if not fastspring.signature_ok(raw, self.headers.get('X-FS-Signature') or '', secret):
                return self.send_json(401, {'error': 'Invalid signature.'})
            try:
                payload = json.loads(raw.decode('utf-8') or '{}')
            except (UnicodeDecodeError, json.JSONDecodeError):
                return self.send_json(400, {'error': 'Invalid JSON.'})
            fastspring.handle_payload(payload)
            return self.send_json(200, {'ok': True})
        client = re.fullmatch(r'/api/jobs/([0-9a-f]{16})/client', path)
        if client:
            # The page tells us what the visitor's browser actually finished (ZIP built, files saved, or an error).
            try:
                body = json.loads(self.rfile.read(min(int(self.headers.get('Content-Length') or 0), 2_000)) or b'{}')
                what = str(body.get('result') or '')[:20]
                finished_job = JOBS.get(client.group(1))
                log_event('client_finished', job=client.group(1), result=what, ok=int(body.get('ok') or 0),
                          failed=int(body.get('failed') or 0), bytes=int(body.get('bytes') or 0),
                          visitor=ip_hash(self.who()), **_job_log_fields(finished_job))
            except (TypeError, ValueError):
                return self.send_json(400, {'error': 'not found'})
            return self.send_json(200, {'ok': True})
        fallback = re.fullmatch(r'/api/jobs/([0-9a-f]{16})/fallback', path)
        if fallback:
            job = JOBS.get(fallback.group(1))
            if not job:
                return self.send_json(404, {'error': 'This download has expired.'})
            try:
                body = json.loads(self.rfile.read(min(int(self.headers.get('Content-Length') or 0), 20_000)) or b'{}')
                promote_to_tunnel(job, int(body.get('n')), int(body.get('i')))
            except (TypeError, ValueError, IndexError, KeyError):
                return self.send_json(400, {'error': 'not found'})
            return self.send_json(200, public(job))
        if path != '/api/jobs':
            return self.send_json(404, {'error': 'not found'})
        try:
            raw = self.rfile.read(min(int(self.headers.get('Content-Length') or 0), 200_000)) or b'{}'
            body = json.loads(raw)
            if not isinstance(body, dict):
                raise ValueError('No links found. Paste links that start with https://')
        except PermissionError:
            raise
        except Exception:
            return self.send_json(400, {'error': 'No links found. Paste links that start with https://'})
        try:
            limits = self._limits()
            quality, save_photos = resolve_request(body, limits['max_quality'])
            text = str(body.get('text', ''))
            try:
                prepared = engine.expand_job_links(text, limits['max_links'])
            except engine.TooManyLinks:
                raise ValueError(f'Up to {limits["max_links"]} links at once on the {limits["name"]} plan.')
            adding = len(prepared[0])
            past_limit = over_hour_limit(self.who(), adding)
            # The check is off until the hour limit is hit, and off entirely when no secret is set.
            if past_limit and TURNSTILE_SECRET:
                turned = verify_turnstile(body.get('turnstile'), self.who())
                if turned:
                    return self.send_json(429, {'error': turned, 'turnstile_required': True})
            country, lang = self.visitor_country_lang()
            jid = new_job(text, quality, self.who(), save_photos, limits['name'], over_limit_ok=past_limit and bool(TURNSTILE_SECRET),
                          country=country, lang=lang, vid=str(body.get('vid') or ''), prepared=prepared)
            email = self._session_email()
            if email and fastspring.premium_for_email(email):
                auth.add_month_links(email, len(JOBS[jid]['items']))
            return self.send_json(200, public(JOBS[jid]))
        except PermissionError as e:
            return self.send_json(429, {'error': str(e)})
        except ValueError as e:
            return self.send_json(400, {'error': str(e)})


def main():
    start_file_logs()
    geo.ensure_ready(background=True)
    harden_cookies_file()
    shutil.rmtree(WORK, ignore_errors=True)
    os.makedirs(WORK, exist_ok=True)
    print('checking yt-dlp...', flush=True)
    _boot_proxies()
    updater.update()
    for kind, n in (('instagram', 1), ('other', WORKERS)):
        for _ in range(n):
            threading.Thread(target=worker, args=(kind,), daemon=True).start()
    threading.Thread(target=janitor, daemon=True).start()
    threading.Thread(target=updater.loop, args=(downloads_idle,), daemon=True).start()
    potserver.start()
    port = int(os.environ.get('PORT', '8080'))
    print(f'web downloader on {port}; bucket: {BUCKET or "none"}; '
          f'quality cap { _cap() }p; duration {MAX_DURATION}s; workers {WORKERS}+1 instagram; '
          f'proxy cheap: {"on" if CHEAP_UPSTREAM else "off"}; residential: {"on" if RES_UPSTREAM else "off"}; '
          f'turnstile: {"on" if TURNSTILE_SECRET else "off"}', flush=True)
    v6 = ipv6pool.status()
    print(f"ipv6 rotation: {'on ' + v6['prefix'] if v6['rotation'] else 'off (' + v6['reason'] + ')'}; "
          f"proxy cap per job: {proxycount.JOB_CAP_BYTES // (1024 * 1024)} MB", flush=True)
    # On the host network (docker-compose.yml) BIND_HOST is 127.0.0.1, so only Caddy on this machine reaches it.
    ThreadingHTTPServer((os.environ.get('BIND_HOST', '0.0.0.0'), port), H).serve_forever()


if __name__ == '__main__':
    main()
