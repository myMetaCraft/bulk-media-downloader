"""Passwordless sign-in. The browser session is a cookie. The email link is single-use."""
import hashlib
import os
import re
import secrets
from datetime import datetime, timedelta, timezone

import fastspring
import mailer

COOKIE = 'bmd_session'
SESSION_DAYS = 180
MAGIC_MINUTES = 15
SAME = 'If this email has a Bulk Media Downloader subscription, a sign-in link is on its way. It expires in 15 minutes.'
_EMAIL = re.compile(r'^[^@\s]+@[^@\s]+\.[^@\s]+$')


def _now():
    return datetime.now(timezone.utc)


def _iso(moment):
    return moment.strftime('%Y-%m-%dT%H:%M:%SZ')


def _hash(token):
    return hashlib.sha256(token.encode('utf-8')).hexdigest()


def site_url():
    return os.environ.get('SITE_URL', 'https://bulkmediadownloader.com').rstrip('/')


def _limits():
    try:
        per_email = int(os.environ.get('MAGIC_EMAIL_LIMIT', '5') or 5)
    except ValueError:
        per_email = 5
    try:
        per_ip = int(os.environ.get('MAGIC_IP_LIMIT', '20') or 20)
    except ValueError:
        per_ip = 20
    return per_email, per_ip


def _tables(conn):
    conn.execute("""CREATE TABLE IF NOT EXISTS magic_links (
        token_hash TEXT PRIMARY KEY,
        email TEXT NOT NULL,
        created_at TEXT NOT NULL,
        expires_at TEXT NOT NULL,
        used INTEGER NOT NULL DEFAULT 0
    )""")
    conn.execute("""CREATE TABLE IF NOT EXISTS sessions (
        token_hash TEXT PRIMARY KEY,
        email TEXT NOT NULL,
        created_at TEXT NOT NULL,
        expires_at TEXT NOT NULL
    )""")
    conn.execute("""CREATE TABLE IF NOT EXISTS login_requests (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        email TEXT NOT NULL,
        ip TEXT NOT NULL,
        created_at TEXT NOT NULL
    )""")


def _conn():
    conn = fastspring._connect()
    _tables(conn)
    return conn


def _recent(conn, column, value, since):
    return conn.execute(
        f'SELECT COUNT(*) FROM login_requests WHERE {column} = ? AND created_at >= ?',
        (value, since)).fetchone()[0]


def request_link(email, ip):
    """Always the same success body, whether or not this email has a subscription."""
    email = (email or '').strip().lower()
    ip = (ip or '?')[:80]
    if not _EMAIL.match(email):
        return {'ok': True, 'message': SAME}
    if mailer.production() and not mailer.configured():
        return {'ok': False, 'error': 'Email sending is not configured.'}
    per_email, per_ip = _limits()
    now = _now()
    since = _iso(now - timedelta(hours=1))
    with fastspring._LOCK:
        conn = _conn()
        try:
            if _recent(conn, 'email', email, since) >= per_email or _recent(conn, 'ip', ip, since) >= per_ip:
                return {'ok': True, 'message': SAME}
            conn.execute(
                'INSERT INTO login_requests (email, ip, created_at) VALUES (?, ?, ?)',
                (email, ip, _iso(now)))
            if fastspring.known_email(email):
                token = secrets.token_urlsafe(32)
                conn.execute(
                    'INSERT INTO magic_links (token_hash, email, created_at, expires_at, used) VALUES (?, ?, ?, ?, 0)',
                    (_hash(token), email, _iso(now), _iso(now + timedelta(minutes=MAGIC_MINUTES))))
                conn.commit()
                link = f'{site_url()}/login/?token={token}'
                # Commit before sending so a slow mailer does not hold the lock.
            else:
                conn.commit()
                return {'ok': True, 'message': SAME}
        finally:
            conn.close()
    result = mailer.send(email, link)
    if result == 'unconfigured':
        return {'ok': False, 'error': 'Email sending is not configured.'}
    return {'ok': True, 'message': SAME}


def verify_link(token):
    """Return the email if the token is valid, then mark it used. Otherwise None."""
    if not token or len(token) > 200:
        return None
    now = _iso(_now())
    with fastspring._LOCK:
        conn = _conn()
        try:
            row = conn.execute(
                'SELECT email, expires_at, used FROM magic_links WHERE token_hash = ?',
                (_hash(token),)).fetchone()
            if not row or row['used'] or row['expires_at'] < now:
                return None
            conn.execute('UPDATE magic_links SET used = 1 WHERE token_hash = ?', (_hash(token),))
            conn.commit()
            return row['email']
        finally:
            conn.close()


def start_session(email):
    token = secrets.token_urlsafe(32)
    now = _now()
    with fastspring._LOCK:
        conn = _conn()
        try:
            conn.execute(
                'INSERT INTO sessions (token_hash, email, created_at, expires_at) VALUES (?, ?, ?, ?)',
                (_hash(token), email, _iso(now), _iso(now + timedelta(days=SESSION_DAYS))))
            conn.commit()
        finally:
            conn.close()
    return token


def end_session(token):
    if not token:
        return
    with fastspring._LOCK:
        conn = _conn()
        try:
            conn.execute('DELETE FROM sessions WHERE token_hash = ?', (_hash(token),))
            conn.commit()
        finally:
            conn.close()


def session_email(cookie_header):
    token = cookie_value(cookie_header)
    if not token:
        return ''
    now = _iso(_now())
    with fastspring._LOCK:
        conn = _conn()
        try:
            row = conn.execute(
                'SELECT email, expires_at FROM sessions WHERE token_hash = ?',
                (_hash(token),)).fetchone()
            if not row or row['expires_at'] < now:
                return ''
            return row['email']
        finally:
            conn.close()


def cookie_value(cookie_header):
    if not cookie_header:
        return ''
    for part in cookie_header.split(';'):
        name, _, value = part.strip().partition('=')
        if name == COOKIE:
            return value.strip()
    return ''


def cookie_header(token, secure):
    """Host-only cookie. The API host stores it, and SameSite=Lax sends it on
    same-site fetches from bulkmediadownloader.com to api.bulkmediadownloader.com.
    Domain is omitted on purpose so the cookie is not shared with other hosts."""
    bits = f'{COOKIE}={token}; HttpOnly; SameSite=Lax; Path=/; Max-Age={SESSION_DAYS * 24 * 3600}'
    if secure:
        bits += '; Secure'
    return bits


def clear_cookie(secure):
    bits = f'{COOKIE}=; HttpOnly; SameSite=Lax; Path=/; Max-Age=0'
    if secure:
        bits += '; Secure'
    return bits


def use_secure(headers):
    proto = (headers.get('X-Forwarded-Proto') or '').split(',')[0].strip().lower()
    if proto == 'https':
        return True
    return os.environ.get('COOKIE_SECURE', '').strip() == '1'


def _env_limit(name):
    raw = os.environ.get(name, '').strip()
    if not raw:
        return None
    try:
        return max(0, int(raw))
    except ValueError:
        return None


def link_limit_for(plan):
    """Links allowed this UTC month. Both plans default to 500. The old single cap still applies when the new vars are unset."""
    if (plan or '').strip().lower() == 'yearly':
        specific = _env_limit('PREMIUM_LINK_LIMIT_YEARLY')
        default = 500
    else:
        specific = _env_limit('PREMIUM_LINK_LIMIT_MONTHLY')
        default = 500
    if specific is not None:
        return specific
    legacy = _env_limit('PREMIUM_MONTHLY_LINK_LIMIT')
    if legacy is not None:
        return legacy
    return default


def monthly_link_limit(plan='monthly'):
    return link_limit_for(plan)


def month_key(now=None):
    return (now or _now()).strftime('%Y-%m')


def _usage_table(conn):
    conn.execute("""CREATE TABLE IF NOT EXISTS monthly_usage (
        email TEXT NOT NULL,
        month TEXT NOT NULL,
        links INTEGER NOT NULL,
        PRIMARY KEY (email, month)
    )""")


def links_this_month(email, month=None):
    email = (email or '').strip().lower()
    if not email:
        return 0
    month = month or month_key()
    with fastspring._LOCK:
        conn = _conn()
        try:
            _usage_table(conn)
            row = conn.execute(
                'SELECT links FROM monthly_usage WHERE email = ? AND month = ?', (email, month)).fetchone()
            return int(row['links']) if row else 0
        finally:
            conn.close()


def add_month_links(email, count, month=None):
    email = (email or '').strip().lower()
    count = int(count or 0)
    if not email or count <= 0:
        return links_this_month(email, month)
    month = month or month_key()
    with fastspring._LOCK:
        conn = _conn()
        try:
            _usage_table(conn)
            conn.execute(
                """INSERT INTO monthly_usage (email, month, links) VALUES (?, ?, ?)
                   ON CONFLICT(email, month) DO UPDATE SET links = links + excluded.links""",
                (email, month, count))
            conn.commit()
            row = conn.execute(
                'SELECT links FROM monthly_usage WHERE email = ? AND month = ?', (email, month)).fetchone()
            return int(row['links'])
        finally:
            conn.close()


def fair_use(email, month=None):
    row = fastspring.premium_for_email(email) if email else None
    plan = (row or {}).get('plan') or ''
    limit = link_limit_for(plan)
    used = links_this_month(email, month) if email else 0
    subscribed = bool(row)
    reached = subscribed and used >= limit
    return {
        'used': used,
        'limit': limit,
        'remaining': max(0, limit - used),
        'reached': reached,
        'subscribed': subscribed,
        'plan': plan,
    }


def effective_tier(email):
    info = fair_use(email)
    if info['subscribed'] and not info['reached']:
        return 'premium'
    return 'free'


def account_for(email):
    row = fastspring.premium_for_email(email) if email else None
    if not email:
        return {'signed_in': False}
    use = fair_use(email)
    body = {
        'signed_in': True,
        'email': email,
        'premium': bool(row),
        'fair_use_reached': use['reached'],
        'links_this_month': use['used'],
        'links_remaining': use['remaining'],
        'monthly_link_limit': use['limit'],
    }
    if row:
        body.update({
            'plan': row.get('plan') or '',
            'renews_at': row.get('renews_at') or '',
            'customer_id': row.get('customer_id') or '',
        })
    return body
