"""Bulk Media Downloader on the web (Railway): the website sends links here, this server downloads them, packs a ZIP
and hands back a download link. Files are kept for about one hour after the ZIP is ready.

    POST /api/jobs        {"text", "format": "auto|mp4|mp3", "quality": "720|480|360", "turnstile"?}
                          -> {"id"}
    GET  /api/jobs/<id>   -> per-link state: queued | downloading | done | error, plus the ZIP when ready
    GET  /api/config      -> public limits and the Turnstile site key (never the secret)
    GET  /files/<id>/zip  -> the ZIP (successful files, plus failures.txt when some links failed)
    GET  /healthz         -> {"ok", "yt_dlp", "deno", "bucket", "jobs"}

Failed links do not cancel the batch. There is no hours_left countdown: that field belonged to a temporary
probe process (server/probe.py, removed) which shut itself off 48 hours after boot. It is not a download limit.
"""
import os, re, json, time, uuid, shutil, threading, mimetypes, urllib.request, urllib.parse
from collections import defaultdict, deque
from http.server import ThreadingHTTPServer, BaseHTTPRequestHandler
from urllib.parse import urlparse, quote

import engine
import extract
import photos
import updater


def _int_env(name, default):
    raw = os.environ.get(name, '').strip()
    try:
        return int(raw or default)
    except ValueError:
        return int(default)


MAX_LINKS = _int_env('MAX_LINKS', 33)
KEEP = _int_env('KEEP_SECONDS', 3600)
LINKS_PER_HOUR = _int_env('LINKS_PER_HOUR', 120)
MAX_DURATION = _int_env('MAX_DURATION_SECONDS', 600)
MAX_FILE_BYTES = _int_env('MAX_FILE_BYTES', 300_000_000)
MAX_JOB_BYTES = _int_env('MAX_JOB_BYTES', 1_000_000_000)
MAX_QUALITY = _int_env('MAX_QUALITY', 720)
WORKERS = max(1, _int_env('WORKERS', 2))
WORK = os.environ.get('WORK_DIR', '/tmp/bmd')
PROXY_URL = (os.environ.get('PROXY_URL') or '').strip()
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
# A datacenter IP is often told "you are a bot" or answered with 403. The proxy is only tried then.
BLOCK_HINTS = (
    'not a bot', 'sign in to confirm', 'http error 403', '403 forbidden', 'forbidden', 'captcha',
    'too many requests', 'http error 429', 'rate-limit', 'rate limit', 'empty media response',
    'blocked by', 'ip address has been blocked', 'access denied',
)
ACTIVE = ('queued', 'extracting', 'downloading')

JOBS = {}
LOCK = threading.Lock()
SEEN = defaultdict(deque)        # visitor address -> times of their links in the last hour
QUEUE = {'instagram': deque(), 'other': deque()}
WAKE = threading.Condition()


def _cap():
    return MAX_QUALITY if MAX_QUALITY in HEIGHTS else 720


def _duration_filter(info, incomplete=False):
    if info.get('is_live'):
        return 'Live streams are not downloaded on the free website.'
    dur = info.get('duration') or 0
    if dur > MAX_DURATION:
        mins = max(1, MAX_DURATION // 60)
        return f'This video is longer than {mins} minutes. The free website stops at that length.'
    return None


engine.EXTRA_OPTS.update({
    'max_filesize': MAX_FILE_BYTES,
    'match_filter': _duration_filter,
    'concurrent_fragment_downloads': 3,
})
if COOKIES_FILE:
    if os.path.isfile(COOKIES_FILE):
        engine.EXTRA_OPTS['cookiefile'] = COOKIES_FILE
        print('cookies file loaded', flush=True)
    else:
        print('COOKIES_FILE is set but the file is missing; continuing without cookies', flush=True)


def resolve_request(body):
    """-> (yt-dlp quality, save pictures). Auto keeps the chosen video quality and also saves photos."""
    body = body or {}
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
            h = _cap()
    choices = [x for x in HEIGHTS if x <= _cap()] or [360]
    h = min(h, _cap())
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
    m = (text or '').lower()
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
def new_job(text, quality, who, photos=False):
    links = engine.links_in(text, limit=MAX_LINKS + 1)
    if not links:
        raise ValueError('No links found. Paste links that start with https://')
    if len(links) > MAX_LINKS:
        raise ValueError(f'Up to {MAX_LINKS} links at once. Split them into smaller batches.')
    now = time.time()
    with LOCK:
        seen = SEEN[who]
        while seen and now - seen[0] > 3600:
            seen.popleft()
        if len(seen) + len(links) > LINKS_PER_HOUR:
            raise PermissionError(f'You reached {LINKS_PER_HOUR} links per hour. Please wait a bit and try again.')
        seen.extend([now] * len(links))
        jid = uuid.uuid4().hex[:16]
        folder = os.path.join(WORK, jid)
        os.makedirs(folder, exist_ok=True)
        job = {'id': jid, 'created': now, 'expires': now + KEEP, 'quality': quality, 'photos': bool(photos), 'folder': folder,
               'done': False, 'zip': None, 'zip_error': None, 'bytes': 0,
               'items': [{'n': i, 'url': u, 'platform': engine.platform(u), 'state': 'queued', 'percent': 0,
                          'title': '', 'files': [], 'links': [], 'assets': [], 'delivery': '',
                          'error': '', 'tries': 0, 'not_before': 0, 'use_proxy': False}
                         for i, u in enumerate(links)]}
        JOBS[jid] = job
        for it in job['items']:
            QUEUE['instagram' if it['platform'] == 'instagram' else 'other'].append((jid, it['n']))
    with WAKE:
        WAKE.notify_all()
    return jid


def _next(kind):
    """The next item of this kind that may run now (items waiting for a retry stay in line)."""
    with LOCK:
        q = QUEUE[kind]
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


def _asset_url(job, it, index, asset):
    if asset.get('delivery') == 'direct':
        return asset['upstream']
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


def _run_item(job, it, kind):
    it['state'], it['error'] = 'extracting', ''
    sub = os.path.join(job['folder'], f"{it['n'] + 1:02d}")
    shutil.rmtree(sub, ignore_errors=True)
    os.makedirs(sub, exist_ok=True)
    proxy = PROXY_URL if it.get('use_proxy') and PROXY_URL else None
    try:
        if kind == 'instagram':
            time.sleep(1.5)
        chosen = extract.plan(it['url'], job['quality'], job.get('photos'), proxy, COOKIES_FILE or None)
        if chosen.get('title'):
            it['title'] = chosen['title']
        it['delivery'] = chosen['delivery']
        it['assets'] = chosen.get('assets') or []
        if chosen['delivery'] in ('server', 'mixed') or chosen.get('server_video'):
            _download_on_server(job, it, sub, proxy)
        if it.get('assets') or it.get('files'):
            _publish_assets(job, it)
            it['state'], it['percent'], it['error'] = 'done', 100, ''
            return
        raise RuntimeError('Nothing to download was found in this post.')
    except Exception as e:
        msg = engine.friendly(e)
        raw = str(e)
        if PROXY_URL and not it.get('use_proxy') and (_blocked(raw) or _blocked(msg)):
            it['use_proxy'] = True
            it['files'] = []
            it['assets'] = []
            it['state'], it['error'], it['percent'] = 'queued', '', 0
            shutil.rmtree(sub, ignore_errors=True)
            with LOCK:
                QUEUE[kind].append((job['id'], it['n']))
            with WAKE:
                WAKE.notify_all()
            print('proxy fallback for', it['platform'], flush=True)
            return
        if any(w in msg.lower() for w in RATE_WORDS) and it['tries'] < len(RETRY_AFTER):
            it['not_before'] = time.time() + RETRY_AFTER[it['tries']]
            it['tries'] += 1
            it['files'] = []
            it['assets'] = []
            it['state'], it['error'] = 'queued', 'The site is busy; trying again in a minute.'
            with LOCK:
                QUEUE[kind].append((job['id'], it['n']))
            with WAKE:
                WAKE.notify_all()
            return
        it['state'], it['error'], it['files'] = 'error', msg, []
        print('failed:', it['url'], '->', raw[:300], flush=True)


def _download_on_server(job, it, sub, proxy):
    """Merge or MP3. Picture URLs already on the item stay direct or tunneled."""
    it['state'] = 'downloading'
    overrides = {'proxy': proxy} if proxy else None
    err = None
    try:
        engine._download(it, job['quality'], sub, overrides)
    except Exception as error:
        err = error
    files = [f for f in it.get('files') or [] if os.path.isfile(f) and not _still_frame(f)]
    if job.get('photos') and not any(a.get('upstream') for a in it.get('assets') or []):
        images = photos.download_images(it['url'], sub, proxy=proxy, cookies=COOKIES_FILE or None)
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
            raise RuntimeError('This batch reached the free size limit.')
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
    job['client_zip'] = any(i.get('links') for i in job['items'])
    if not job['client_zip'] and not job.get('zip'):
        job['zip_error'] = job.get('zip_error') or 'Nothing could be downloaded from these links.'
    job['done'] = True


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
                shutil.rmtree(job['folder'], ignore_errors=True)
                _delete_prefix(jid + '/')


def downloads_idle():
    return not any(i['state'] == 'downloading' or job['done'] == 'packing' for job in list(JOBS.values()) for i in job['items'])


def public(job):
    phase = 'done' if job['done'] is True else ('packing' if job['done'] == 'packing' else 'running')
    return {'id': job['id'], 'done': job['done'] is True, 'phase': phase, 'expires': job['expires'],
            'zip': job['zip'], 'zip_error': job['zip_error'], 'client_zip': bool(job.get('client_zip')),
            'items': [{k: it[k] for k in ('n', 'url', 'platform', 'state', 'percent', 'title', 'error', 'links', 'delivery')
                       if k in it}
                      for it in job['items']]}


def config_public():
    cap = _cap()
    return {
        'max_links': MAX_LINKS,
        'max_quality': str(cap),
        'qualities': [str(h) for h in HEIGHTS if h <= cap],
        'max_duration_seconds': MAX_DURATION,
        'max_file_bytes': MAX_FILE_BYTES,
        'max_job_bytes': MAX_JOB_BYTES,
        'keep_seconds': KEEP,
        'links_per_hour': LINKS_PER_HOUR,
        'turnstile_site_key': TURNSTILE_SITE_KEY or None,
        'turnstile_required': bool(TURNSTILE_SECRET),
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
            self.send_header('Access-Control-Allow-Headers', 'Content-Type')
            self.send_header('Access-Control-Max-Age', '600')

    def send_json(self, code, body):
        data = json.dumps(body).encode()
        self.send_response(code)
        self._cors()
        self.send_header('Content-Type', 'application/json')
        self.send_header('Cache-Control', 'no-store')
        self.send_header('Content-Length', str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def who(self):
        fwd = self.headers.get('X-Forwarded-For', '')
        return (fwd.split(',')[0].strip() if fwd else self.client_address[0]) or '?'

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
                                        'bucket': bool(_s3), 'jobs': len(JOBS)})
        if path == '/api/config':
            return self.send_json(200, config_public())
        m = re.fullmatch(r'/api/jobs/([0-9a-f]{16})', path)
        if m:
            job = JOBS.get(m.group(1))
            return self.send_json(200, public(job)) if job else self.send_json(404, {'error': 'This download has expired.'})
        m = re.fullmatch(r'/files/([0-9a-f]{16})/(zip|\d+)', path)
        if m:
            return self.send_file(m.group(1), m.group(2))
        m = re.fullmatch(r'/(tunnel|saved)/([0-9a-f]{16})/(\d+)/(\d+)', path)
        if m:
            return self.stream_asset(m.group(1), m.group(2), int(m.group(3)), int(m.group(4)))
        return self.send_json(404, {'error': 'not found'})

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
            try:
                with open(path, 'rb') as fh:
                    shutil.copyfileobj(fh, self.wfile, 1 << 16)
            except (BrokenPipeError, ConnectionResetError):
                pass
            return
        upstream = asset.get('upstream')
        if not upstream:
            return self.send_json(404, {'error': 'not found'})
        headers = {'User-Agent': extract.UA}
        if asset.get('referer'):
            headers['Referer'] = asset['referer']
        proxy = PROXY_URL if job['items'][n].get('use_proxy') and PROXY_URL else None
        try:
            if proxy:
                # A tunneled URL was extracted through the proxy, so the bytes must use it too.
                import urllib.request as _req
                opener = _req.build_opener(_req.ProxyHandler({'http': proxy, 'https': proxy}))
                response = opener.open(_req.Request(upstream, headers=headers), timeout=60)
            else:
                response = urllib.request.urlopen(urllib.request.Request(upstream, headers=headers), timeout=60)
        except Exception as error:
            print('tunnel:', type(error).__name__, flush=True)
            return self.send_json(502, {'error': 'The file could not be streamed. Try again.'})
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
            shutil.copyfileobj(response, self.wfile, 1 << 16)
        except (BrokenPipeError, ConnectionResetError):
            pass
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
        try:
            with open(path, 'rb') as f:
                shutil.copyfileobj(f, self.wfile, 1 << 20)
        except (BrokenPipeError, ConnectionResetError):
            pass

    def do_POST(self):
        path = urlparse(self.path).path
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
            turned = verify_turnstile(body.get('turnstile'), self.who())
            if turned:
                return self.send_json(403, {'error': turned})
            quality, save_photos = resolve_request(body)
            return self.send_json(200, {'id': new_job(str(body.get('text', '')), quality, self.who(), save_photos)})
        except PermissionError as e:
            return self.send_json(429, {'error': str(e)})
        except ValueError as e:
            return self.send_json(400, {'error': str(e)})


def main():
    shutil.rmtree(WORK, ignore_errors=True)
    os.makedirs(WORK, exist_ok=True)
    print('checking yt-dlp...', flush=True)
    updater.update()
    for kind, n in (('instagram', 1), ('other', WORKERS)):
        for _ in range(n):
            threading.Thread(target=worker, args=(kind,), daemon=True).start()
    threading.Thread(target=janitor, daemon=True).start()
    threading.Thread(target=updater.loop, args=(downloads_idle,), daemon=True).start()
    port = int(os.environ.get('PORT', '8080'))
    print(f'web downloader on {port}; bucket: {BUCKET or "none"}; '
          f'quality cap { _cap() }p; duration {MAX_DURATION}s; workers {WORKERS}+1 instagram; '
          f'proxy: {"on" if PROXY_URL else "off"}; turnstile: {"on" if TURNSTILE_SECRET else "off"}', flush=True)
    ThreadingHTTPServer(('0.0.0.0', port), H).serve_forever()


if __name__ == '__main__':
    main()
