"""Country of a visitor IP, using the free DB-IP Lite Country database (CC BY 4.0).

The IP is used only for this lookup and for the in-memory hour limit. It is never
written to a log. The database is stored on disk (default /data/geo) and refreshed
at process start and about once a month. No account and no paid plan.
https://db-ip.com/db/lite.php
"""
import gzip, json, os, tempfile, threading, time, urllib.error, urllib.request
from datetime import date, timedelta
from ipaddress import ip_address

ATTRIBUTION = 'IP Geolocation by DB-IP'
ATTRIBUTION_URL = 'https://db-ip.com/'
LICENSE = 'Creative Commons Attribution 4.0 International'
DOWNLOAD = 'https://download.db-ip.com/free/dbip-country-lite-{year:04d}-{month:02d}.mmdb.gz'
# Cloudflare uses these instead of a real ISO country code.
NOT_A_COUNTRY = {'', 'XX', 'T1', 'A1', 'A2', 'O1', 'ZZ'}

GEO_DB_DIR = (os.environ.get('GEO_DB_DIR') or '').strip() or '/data/geo'
GEO_DB_PATH = (os.environ.get('GEO_DB_PATH') or '').strip() or os.path.join(GEO_DB_DIR, 'dbip-country-lite.mmdb')

_lock = threading.Lock()
_reader = None
_loaded_path = None
_test_lookup = None  # dict or callable, used by tests; never hits the network


def normalize_country(code):
    """Return a 2-letter ISO country code, or '' when the value is missing or special (XX, Tor, ...)."""
    code = str(code or '').strip().upper()
    if len(code) != 2 or not code.isalpha() or code in NOT_A_COUNTRY:
        return ''
    return code


def _valid_ip(value):
    try:
        ip_address((value or '').strip())
        return True
    except ValueError:
        return False


def client_ip(headers, peer=''):
    """The visitor address, after Cloudflare and Caddy have already resolved it.

    Caddy (see deploy/Caddyfile) trusts Cloudflare ranges and sets X-Forwarded-For
    to {client_ip}, which comes from CF-Connecting-IP when the request is from
    Cloudflare. That header is preferred here so a spoofed CF-Connecting-IP on a
    request that did not go through Cloudflare is not trusted. The first
    X-Forwarded-For hop is used, then CF-Connecting-IP, then X-Real-IP, then the
    TCP peer (Caddy itself, when the other headers are missing).
    """
    headers = headers or {}
    get = headers.get if hasattr(headers, 'get') else lambda _k, default='': default
    fwd = (get('X-Forwarded-For') or '').split(',')[0].strip()
    if _valid_ip(fwd):
        return fwd
    for key in ('CF-Connecting-IP', 'X-Real-IP'):
        value = (get(key) or '').strip()
        if _valid_ip(value):
            return value
    peer = (peer or '').strip()
    if _valid_ip(peer):
        return peer
    return ''


def set_lookup_for_tests(lookup=None):
    """Use a dict or function in tests. Pass None to restore the database."""
    global _test_lookup
    _test_lookup = lookup


def _code_from_record(rec):
    if rec is None:
        return ''
    if isinstance(rec, str):
        return normalize_country(rec)
    if not isinstance(rec, dict):
        return ''
    country = rec.get('country') if isinstance(rec.get('country'), (dict, str)) else rec
    if isinstance(country, dict):
        return normalize_country(country.get('iso_code') or country.get('isoCode') or '')
    return normalize_country(country)


def country_for_ip(ip):
    """2-letter country code for this address, or '' when unknown. Never logs the IP."""
    ip = (ip or '').strip()
    if not _valid_ip(ip):
        return ''
    if _test_lookup is not None:
        if callable(_test_lookup):
            try:
                return normalize_country(_test_lookup(ip))
            except Exception:
                return ''
        try:
            return normalize_country(_test_lookup.get(ip) or _test_lookup.get(ip.split('%')[0]) or '')
        except Exception:
            return ''
    reader = _get_reader()
    if reader is None:
        return ''
    try:
        return _code_from_record(reader.get(ip))
    except Exception:
        return ''


def country_for_request(headers, peer=''):
    """Lookup from the visitor IP, then Cloudflare's CF-IPCountry when the database has no match."""
    code = country_for_ip(client_ip(headers, peer))
    if code:
        return code
    get = headers.get if headers is not None and hasattr(headers, 'get') else lambda _k, default='': default
    return normalize_country(get('CF-IPCountry') or '')


def _meta_path(path=None):
    path = path or GEO_DB_PATH
    return path + '.meta.json'


def _get_reader():
    global _reader, _loaded_path
    path = GEO_DB_PATH
    with _lock:
        if _reader is not None and _loaded_path == path:
            return _reader
        if not path or not os.path.isfile(path):
            return None
        try:
            import maxminddb
            _reader = maxminddb.open_database(path)
            _loaded_path = path
            return _reader
        except Exception as e:
            print(f'geo: could not open country database: {e}', flush=True)
            _reader = None
            _loaded_path = None
            return None


def _close_reader():
    global _reader, _loaded_path
    with _lock:
        if _reader is not None:
            try:
                _reader.close()
            except Exception:
                pass
        _reader = None
        _loaded_path = None


def _months_to_try(today=None):
    today = today or date.today()
    this = date(today.year, today.month, 1)
    prev = this - timedelta(days=1)
    return [(this.year, this.month), (prev.year, prev.month)]


def _download_month(year, month, dest, timeout=60):
    url = DOWNLOAD.format(year=year, month=month)
    req = urllib.request.Request(url, headers={
        'User-Agent': 'BulkMediaDownloader/1.0 (https://bulkmediadownloader.com; country-db update)',
        'Accept': 'application/gzip,application/octet-stream,*/*',
    })
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        raw = resp.read()
    os.makedirs(os.path.dirname(dest) or '.', exist_ok=True)
    fd, tmp = tempfile.mkstemp(prefix='dbip-', suffix='.mmdb.tmp', dir=os.path.dirname(dest) or '.')
    try:
        with os.fdopen(fd, 'wb') as out:
            out.write(gzip.decompress(raw))
        os.replace(tmp, dest)
    except Exception:
        try:
            os.remove(tmp)
        except OSError:
            pass
        raise
    meta = {'source': url, 'license': LICENSE, 'attribution': ATTRIBUTION, 'attribution_url': ATTRIBUTION_URL,
            'month': f'{year:04d}-{month:02d}', 'downloaded_at': int(time.time())}
    with open(_meta_path(dest), 'w', encoding='utf-8') as fh:
        json.dump(meta, fh)
    return meta


def _current_meta(path=None):
    try:
        with open(_meta_path(path), encoding='utf-8') as fh:
            return json.load(fh)
    except (OSError, ValueError):
        return {}


def needs_update(path=None, today=None):
    path = path or GEO_DB_PATH
    if not os.path.isfile(path):
        return True
    meta = _current_meta(path)
    today = today or date.today()
    month = str(meta.get('month') or '')
    if month != f'{today.year:04d}-{today.month:02d}':
        # Keep last month's file until the new release exists; still refresh after 40 days.
        try:
            age = time.time() - os.path.getmtime(path)
        except OSError:
            return True
        if month == f'{(today.replace(day=1) - timedelta(days=1)).strftime("%Y-%m")}' and age < 40 * 86400:
            return False
        return True
    return False


def update_db(force=False, path=None, timeout=60):
    """Download this month's (or last month's) DB-IP Lite Country file when needed. Returns the meta dict or None."""
    path = path or GEO_DB_PATH
    if not force and not needs_update(path):
        _get_reader()
        return _current_meta(path)
    last_error = None
    for year, month in _months_to_try():
        if not force:
            meta = _current_meta(path)
            if meta.get('month') == f'{year:04d}-{month:02d}' and os.path.isfile(path):
                _get_reader()
                return meta
        try:
            meta = _download_month(year, month, path, timeout=timeout)
            _close_reader()
            _get_reader()
            print(f"geo: loaded DB-IP Lite Country {meta['month']} ({ATTRIBUTION}, {LICENSE})", flush=True)
            return meta
        except urllib.error.HTTPError as e:
            last_error = e
            if e.code == 404:
                continue
            print(f'geo: country database download failed: HTTP {e.code}', flush=True)
            break
        except Exception as e:
            last_error = e
            print(f'geo: country database download failed: {type(e).__name__}', flush=True)
            break
    if os.path.isfile(path):
        _get_reader()
        print('geo: keeping the existing country database', flush=True)
        return _current_meta(path)
    if last_error is not None:
        print('geo: no country database yet; CF-IPCountry will be used when present', flush=True)
    return None


def ensure_ready(background=True):
    """Open a database already on disk, then refresh it. Safe to call from main()."""
    _get_reader()
    if background:
        threading.Thread(target=update_db, kwargs={'force': False}, daemon=True, name='geo-update').start()
        threading.Thread(target=_refresh_loop, daemon=True, name='geo-refresh').start()
        return
    update_db(force=False)


def _refresh_loop():
    while True:
        time.sleep(24 * 3600)
        try:
            update_db(force=False)
        except Exception as e:
            print(f'geo: monthly refresh failed: {type(e).__name__}', flush=True)

