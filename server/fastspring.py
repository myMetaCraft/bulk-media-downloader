"""FastSpring webhook: verify the signature, then issue or revoke a Premium key.

The key is stored in SQLite (LICENSE_DB_PATH, or data/licenses.sqlite when that is unset)
and is tied to the customer email, the subscription id, and the order id.
"""
import base64
import hashlib
import hmac
import os
import secrets
import sqlite3
import threading
from datetime import datetime, timezone

_LOCK = threading.RLock()
ACTIVATE = {'subscription.activated', 'subscription.charge.completed', 'order.completed'}
REVOKE = {
    'subscription.canceled', 'subscription.cancelled', 'subscription.deactivated',
    'return.created', 'order.returned',
}


def db_path():
    raw = os.environ.get('LICENSE_DB_PATH', '').strip()
    return raw or os.path.join('data', 'licenses.sqlite')


def _connect():
    path = db_path()
    folder = os.path.dirname(path)
    if folder:
        os.makedirs(folder, exist_ok=True)
    conn = sqlite3.connect(path, check_same_thread=False)
    conn.row_factory = sqlite3.Row
    conn.execute("""CREATE TABLE IF NOT EXISTS licenses (
        key TEXT PRIMARY KEY,
        email TEXT NOT NULL DEFAULT '',
        subscription_id TEXT NOT NULL DEFAULT '',
        order_id TEXT NOT NULL DEFAULT '',
        order_reference TEXT NOT NULL DEFAULT '',
        status TEXT NOT NULL,
        created_at TEXT NOT NULL,
        updated_at TEXT NOT NULL
    )""")
    conn.execute("""CREATE TABLE IF NOT EXISTS webhook_events (
        id TEXT PRIMARY KEY,
        type TEXT NOT NULL,
        received_at TEXT NOT NULL
    )""")
    conn.execute('CREATE INDEX IF NOT EXISTS idx_licenses_sub ON licenses(subscription_id)')
    conn.execute('CREATE INDEX IF NOT EXISTS idx_licenses_order ON licenses(order_id)')
    cols = {row[1] for row in conn.execute('PRAGMA table_info(licenses)')}
    if 'session_id' not in cols:
        conn.execute("ALTER TABLE licenses ADD COLUMN session_id TEXT NOT NULL DEFAULT ''")
    if 'customer_id' not in cols:
        conn.execute("ALTER TABLE licenses ADD COLUMN customer_id TEXT NOT NULL DEFAULT ''")
    if 'plan' not in cols:
        conn.execute("ALTER TABLE licenses ADD COLUMN plan TEXT NOT NULL DEFAULT ''")
    if 'renews_at' not in cols:
        conn.execute("ALTER TABLE licenses ADD COLUMN renews_at TEXT NOT NULL DEFAULT ''")
    conn.execute('CREATE INDEX IF NOT EXISTS idx_licenses_session ON licenses(session_id)')
    conn.execute('CREATE INDEX IF NOT EXISTS idx_licenses_customer ON licenses(customer_id)')
    return conn


def signature_ok(raw, header, secret):
    """True when header is the base64 HMAC-SHA256 of the raw body, keyed by secret."""
    if not secret or not header or raw is None:
        return False
    if isinstance(raw, str):
        raw = raw.encode('utf-8')
    digest = hmac.new(secret.encode('utf-8'), raw, hashlib.sha256).digest()
    expected = base64.b64encode(digest).decode('ascii')
    got = header.strip()
    if len(got) != len(expected):
        return False
    return hmac.compare_digest(expected, got)


def _now():
    return datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')


def _email(data):
    account = data.get('account')
    if isinstance(account, dict):
        contact = account.get('contact') if isinstance(account.get('contact'), dict) else {}
        for value in (contact.get('email'), account.get('email')):
            if isinstance(value, str) and '@' in value:
                return value.strip().lower()
    customer = data.get('customer')
    if isinstance(customer, dict) and isinstance(customer.get('email'), str) and '@' in customer['email']:
        return customer['email'].strip().lower()
    return ''


def _add_product(out, value):
    if isinstance(value, str) and value and value not in out:
        out.append(value)
    elif isinstance(value, dict):
        _add_product(out, value.get('product'))
        _add_product(out, value.get('path'))


def _products(data):
    found = []
    _add_product(found, data.get('product'))
    items = data.get('items')
    if isinstance(items, list):
        for item in items:
            if isinstance(item, dict):
                _add_product(found, item.get('product'))
                _add_product(found, item.get('path'))
    return found


def _wanted_products():
    names = ('FASTSPRING_PRODUCT_MONTHLY', 'FASTSPRING_PRODUCT_YEARLY')
    return [p for p in (os.environ.get(name, '').strip() for name in names) if p]


def _allowed(products):
    wanted = _wanted_products()
    if not wanted or not products:
        return True
    return any(product in wanted for product in products)


def _subscription_id(data, event_type):
    if event_type.startswith('subscription.'):
        for key in ('subscription', 'id'):
            value = data.get(key)
            if isinstance(value, str) and value:
                return value
    items = data.get('items')
    if isinstance(items, list):
        for item in items:
            if isinstance(item, dict) and isinstance(item.get('subscription'), str) and item['subscription']:
                return item['subscription']
    value = data.get('subscription')
    return value if isinstance(value, str) else ''


def _order_id(data, event_type):
    if event_type.startswith('order.') or event_type.startswith('return.'):
        for key in ('order', 'id', 'reference'):
            value = data.get(key)
            if isinstance(value, str) and value:
                return value
    for key in ('initialOrderId', 'order', 'orderId'):
        value = data.get(key)
        if isinstance(value, str) and value:
            return value
    return ''


def _order_reference(data, event_type, order_id):
    for key in ('initialOrderReference', 'reference'):
        value = data.get(key)
        if isinstance(value, str) and value and value != order_id:
            return value
    if event_type.startswith('order.') or event_type.startswith('return.'):
        value = data.get('reference')
        if isinstance(value, str) and value and value != order_id:
            return value
    return ''


def _find(conn, subscription_id, order_id, reference):
    clauses, args = [], []
    if subscription_id:
        clauses.append('subscription_id = ?')
        args.append(subscription_id)
    if order_id:
        clauses.append('order_id = ?')
        args.append(order_id)
    if reference:
        clauses.append('order_reference = ?')
        args.append(reference)
    if not clauses:
        return None
    return conn.execute('SELECT * FROM licenses WHERE ' + ' OR '.join(clauses) + ' LIMIT 1', args).fetchone()


def _activate(conn, email, subscription_id, order_id, reference, session_id='', customer_id='', plan='', renews_at=''):
    row = _find(conn, subscription_id, order_id, reference)
    now = _now()
    if row:
        conn.execute(
            """UPDATE licenses
               SET status = 'active',
                   email = CASE WHEN ? != '' THEN ? ELSE email END,
                   subscription_id = CASE WHEN ? != '' THEN ? ELSE subscription_id END,
                   order_id = CASE WHEN ? != '' THEN ? ELSE order_id END,
                   order_reference = CASE WHEN ? != '' THEN ? ELSE order_reference END,
                   session_id = CASE WHEN ? != '' THEN ? ELSE session_id END,
                   customer_id = CASE WHEN ? != '' THEN ? ELSE customer_id END,
                   plan = CASE WHEN ? != '' THEN ? ELSE plan END,
                   renews_at = CASE WHEN ? != '' THEN ? ELSE renews_at END,
                   updated_at = ?
               WHERE key = ?""",
            (email, email, subscription_id, subscription_id, order_id, order_id,
             reference, reference, session_id, session_id, customer_id, customer_id,
             plan, plan, renews_at, renews_at, now, row['key']))
        return row['key']
    key = 'bmd_' + secrets.token_urlsafe(24)
    conn.execute(
        """INSERT INTO licenses
           (key, email, subscription_id, order_id, order_reference, session_id, customer_id, plan, renews_at, status, created_at, updated_at)
           VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, 'active', ?, ?)""",
        (key, email, subscription_id, order_id, reference, session_id, customer_id, plan, renews_at, now, now))
    return key


def _revoke(conn, subscription_id, order_id, reference):
    row = _find(conn, subscription_id, order_id, reference)
    if not row:
        return None
    conn.execute("UPDATE licenses SET status = 'revoked', updated_at = ? WHERE key = ?", (_now(), row['key']))
    return row['key']


def handle_payload(payload):
    events = payload.get('events') if isinstance(payload, dict) else None
    if not isinstance(events, list):
        events = [payload] if isinstance(payload, dict) and payload.get('type') else []
    with _LOCK:
        conn = _connect()
        try:
            for event in events:
                if not isinstance(event, dict):
                    continue
                event_id = event.get('id') if isinstance(event.get('id'), str) else ''
                if event_id:
                    seen = conn.execute('SELECT 1 FROM webhook_events WHERE id = ?', (event_id,)).fetchone()
                    if seen:
                        continue
                event_type = event.get('type') if isinstance(event.get('type'), str) else ''
                data = event.get('data') if isinstance(event.get('data'), dict) else {}
                if _allowed(_products(data)):
                    subscription_id = _subscription_id(data, event_type)
                    order_id = _order_id(data, event_type)
                    reference = _order_reference(data, event_type, order_id)
                    if event_type in ACTIVATE:
                        _activate(conn, _email(data), subscription_id, order_id, reference,
                                  plan=_plan_name(_products(data)))
                    elif event_type in REVOKE:
                        _revoke(conn, subscription_id, order_id, reference)
                if event_id:
                    conn.execute(
                        'INSERT OR IGNORE INTO webhook_events (id, type, received_at) VALUES (?, ?, ?)',
                        (event_id, event_type, _now()))
            conn.commit()
        finally:
            conn.close()


def issue_license(email, subscription_id, order_id='', reference='', session_id='', customer_id='', plan='', renews_at=''):
    """Create or refresh Premium for this email and subscription. The key stays internal."""
    email = (email or '').strip().lower()
    with _LOCK:
        conn = _connect()
        try:
            key = _activate(conn, email, subscription_id or '', order_id or '', reference or '',
                            session_id or '', customer_id or '', plan or '', renews_at or '')
            conn.commit()
            return key
        finally:
            conn.close()


def premium_for_email(email):
    email = (email or '').strip().lower()
    if not email:
        return None
    with _LOCK:
        conn = _connect()
        try:
            row = conn.execute(
                """SELECT email, status, plan, renews_at, customer_id, subscription_id FROM licenses
                   WHERE email = ? AND status = 'active' ORDER BY updated_at DESC LIMIT 1""",
                (email,)).fetchone()
            return dict(row) if row else None
        finally:
            conn.close()


def known_email(email):
    email = (email or '').strip().lower()
    if not email:
        return False
    with _LOCK:
        conn = _connect()
        try:
            row = conn.execute('SELECT 1 FROM licenses WHERE email = ? LIMIT 1', (email,)).fetchone()
            return row is not None
        finally:
            conn.close()


def revoke_subscription(subscription_id):
    if not subscription_id:
        return
    with _LOCK:
        conn = _connect()
        try:
            conn.execute(
                "UPDATE licenses SET status = 'revoked', updated_at = ? WHERE subscription_id = ? AND status = 'active'",
                (_now(), subscription_id))
            conn.commit()
        finally:
            conn.close()


def revoke_customer(customer_id):
    if not customer_id:
        return
    with _LOCK:
        conn = _connect()
        try:
            conn.execute(
                "UPDATE licenses SET status = 'revoked', updated_at = ? WHERE customer_id = ? AND status = 'active'",
                (_now(), customer_id))
            conn.commit()
        finally:
            conn.close()


def _plan_name(products):
    yearly = os.environ.get('FASTSPRING_PRODUCT_YEARLY', '').strip()
    monthly = os.environ.get('FASTSPRING_PRODUCT_MONTHLY', '').strip()
    if yearly and yearly in products:
        return 'yearly'
    if monthly and monthly in products:
        return 'monthly'
    return ''


def reactivate_subscription(subscription_id, plan='', renews_at=''):
    if not subscription_id:
        return
    with _LOCK:
        conn = _connect()
        try:
            conn.execute(
                """UPDATE licenses
                   SET status = 'active',
                       plan = CASE WHEN ? != '' THEN ? ELSE plan END,
                       renews_at = CASE WHEN ? != '' THEN ? ELSE renews_at END,
                       updated_at = ?
                   WHERE subscription_id = ?""",
                (plan, plan, renews_at, renews_at, _now(), subscription_id))
            conn.commit()
        finally:
            conn.close()


def event_seen(event_id):
    if not event_id:
        return False
    with _LOCK:
        conn = _connect()
        try:
            return conn.execute('SELECT 1 FROM webhook_events WHERE id = ?', (event_id,)).fetchone() is not None
        finally:
            conn.close()


def mark_event(event_id, event_type):
    if not event_id:
        return
    with _LOCK:
        conn = _connect()
        try:
            conn.execute(
                'INSERT OR IGNORE INTO webhook_events (id, type, received_at) VALUES (?, ?, ?)',
                (event_id, event_type or '', _now()))
            conn.commit()
        finally:
            conn.close()


def lookup_session(session_id):
    session_id = (session_id or '').strip()
    if not session_id:
        return None
    with _LOCK:
        conn = _connect()
        try:
            row = conn.execute(
                """SELECT key, email, status, customer_id, subscription_id FROM licenses
                   WHERE session_id = ? ORDER BY updated_at DESC LIMIT 1""",
                (session_id,)).fetchone()
            return dict(row) if row else None
        finally:
            conn.close()


def lookup_key(token):
    token = (token or '').strip()
    if not token:
        return None
    with _LOCK:
        conn = _connect()
        try:
            row = conn.execute(
                """SELECT key, email, status, customer_id, subscription_id FROM licenses
                   WHERE key = ?""",
                (token,)).fetchone()
            return dict(row) if row else None
        finally:
            conn.close()


def is_active(token):
    if not token:
        return False
    with _LOCK:
        conn = _connect()
        try:
            row = conn.execute(
                "SELECT 1 FROM licenses WHERE key = ? AND status = 'active'", (token,)).fetchone()
            return row is not None
        finally:
            conn.close()


def lookup_order(order):
    order = (order or '').strip()
    if not order:
        return None
    with _LOCK:
        conn = _connect()
        try:
            row = conn.execute(
                """SELECT key, email, status FROM licenses
                   WHERE order_id = ? OR order_reference = ? OR subscription_id = ?
                   ORDER BY updated_at DESC LIMIT 1""",
                (order, order, order)).fetchone()
            return dict(row) if row else None
        finally:
            conn.close()
