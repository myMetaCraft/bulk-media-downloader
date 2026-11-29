"""Stripe Checkout, Customer Portal, and webhooks.

PAYMENT_PROVIDER selects stripe (the default) or fastspring. The secret key is read
from the environment and is never written to disk by this module.
"""
import hashlib
import hmac
import json
import os
import time
import urllib.parse
import urllib.request
from datetime import datetime, timezone

import fastspring

DEFAULT_PRICE_MONTHLY = 'price_1UhA2dD4yx4F1IOBP3bGgaXs'
DEFAULT_PRICE_YEARLY = 'price_1UhA2eD4yx4F1IOBIK4UO1hX'
LOOKUP_MONTHLY = 'bmd_premium_monthly'
LOOKUP_YEARLY = 'bmd_premium_yearly'
def site_url():
    return os.environ.get('SITE_URL', 'https://bulkmediadownloader.com').rstrip('/')


def success_url():
    return site_url() + '/thanks/?session_id={CHECKOUT_SESSION_ID}'


def cancel_url():
    return site_url() + '/pricing/'


def portal_return():
    return site_url() + '/pricing/'
REVOKE_STATUS = {'canceled', 'unpaid', 'incomplete_expired'}


def provider():
    name = (os.environ.get('PAYMENT_PROVIDER') or 'stripe').strip().lower()
    return name if name in ('stripe', 'fastspring') else 'stripe'


def secret_key():
    return os.environ.get('STRIPE_SECRET_KEY', '').strip()


def configured():
    if provider() == 'fastspring':
        store = os.environ.get('FASTSPRING_STORE', '').strip()
        products = os.environ.get('FASTSPRING_PRODUCT_MONTHLY', '').strip() or os.environ.get('FASTSPRING_PRODUCT_YEARLY', '').strip()
        return bool(store and products)
    return bool(secret_key())


def price_for(plan):
    """Explicit env override, otherwise the live price id."""
    if plan == 'yearly':
        return os.environ.get('STRIPE_PRICE_YEARLY', '').strip() or DEFAULT_PRICE_YEARLY
    if plan == 'monthly':
        return os.environ.get('STRIPE_PRICE_MONTHLY', '').strip() or DEFAULT_PRICE_MONTHLY
    raise ValueError('Choose monthly or yearly.')


def resolve_price(plan, opener=None):
    """Prefer the Stripe lookup key. Fall back to the hardcoded price id."""
    env_name = 'STRIPE_PRICE_YEARLY' if plan == 'yearly' else 'STRIPE_PRICE_MONTHLY' if plan == 'monthly' else ''
    if not env_name:
        raise ValueError('Choose monthly or yearly.')
    explicit = os.environ.get(env_name, '').strip()
    if explicit:
        return explicit
    lookup = LOOKUP_YEARLY if plan == 'yearly' else LOOKUP_MONTHLY
    if secret_key():
        try:
            query = urllib.parse.urlencode([('lookup_keys[]', lookup), ('limit', '1')])
            body = _get('/v1/prices?' + query, opener)
            data = body.get('data') or []
            if data and isinstance(data[0], dict) and data[0].get('id'):
                return data[0]['id']
        except Exception:
            pass
    return price_for(plan)


def checkout_pairs(plan, opener=None):
    return [
        ('mode', 'subscription'),
        ('success_url', success_url()),
        ('cancel_url', cancel_url()),
        ('allow_promotion_codes', 'true'),
        ('line_items[0][price]', resolve_price(plan, opener)),
        ('line_items[0][quantity]', '1'),
        ('metadata[plan]', plan),
        ('subscription_data[metadata][plan]', plan),
    ]


def _form(pairs):
    return '&'.join(
        urllib.parse.quote(key, safe='') + '=' + urllib.parse.quote(value, safe='{}')
        for key, value in pairs).encode()


def _get(path, opener=None):
    key = secret_key()
    if not key:
        raise RuntimeError('Stripe is not configured.')
    req = urllib.request.Request('https://api.stripe.com' + path, headers={'Authorization': 'Bearer ' + key})
    open_fn = opener or urllib.request.urlopen
    with open_fn(req, timeout=30) as resp:
        return json.loads(resp.read().decode())


def _post(path, pairs, opener=None):
    key = secret_key()
    if not key:
        raise RuntimeError('Stripe is not configured.')
    req = urllib.request.Request(
        'https://api.stripe.com' + path, data=_form(pairs),
        headers={'Authorization': 'Bearer ' + key, 'Content-Type': 'application/x-www-form-urlencoded'})
    open_fn = opener or urllib.request.urlopen
    with open_fn(req, timeout=30) as resp:
        return json.loads(resp.read().decode())


def create_checkout(plan, opener=None):
    body = _post('/v1/checkout/sessions', checkout_pairs(plan), opener)
    if not body.get('url'):
        raise RuntimeError('Stripe did not return a checkout URL.')
    return {'id': body.get('id') or '', 'url': body['url']}


def create_portal(customer_id, opener=None):
    body = _post('/v1/billing_portal/sessions', [
        ('customer', customer_id),
        ('return_url', portal_return()),
    ], opener)
    if not body.get('url'):
        raise RuntimeError('Stripe did not return a portal URL.')
    return body['url']


def signature_ok(payload, header, secret, now=None, tolerance=300):
    """True when Stripe-Signature matches the raw body and the timestamp is fresh."""
    if not secret or not header or payload is None:
        return False
    if isinstance(payload, str):
        payload = payload.encode('utf-8')
    parts = {}
    for item in header.split(','):
        if '=' not in item:
            continue
        name, value = item.split('=', 1)
        parts.setdefault(name.strip(), []).append(value.strip())
    stamps = parts.get('t') or []
    signatures = parts.get('v1') or []
    if not stamps or not signatures:
        return False
    try:
        stamp = int(stamps[0])
    except ValueError:
        return False
    current = time.time() if now is None else now
    if abs(current - stamp) > tolerance:
        return False
    signed = str(stamp).encode() + b'.' + payload
    expected = hmac.new(secret.encode('utf-8'), signed, hashlib.sha256).hexdigest()
    return any(hmac.compare_digest(expected, sig) for sig in signatures)


def _id(value):
    if isinstance(value, str):
        return value
    if isinstance(value, dict):
        inner = value.get('id')
        return inner if isinstance(inner, str) else ''
    return ''


def _iso(stamp):
    try:
        return datetime.fromtimestamp(int(stamp), timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
    except (TypeError, ValueError, OSError):
        return ''


def _plan_from_price(price):
    """Monthly or yearly from the Stripe price id, then from its billing interval."""
    if not isinstance(price, dict):
        return ''
    price_id = price.get('id') if isinstance(price.get('id'), str) else ''
    if price_id and price_id == price_for('yearly'):
        return 'yearly'
    if price_id and price_id == price_for('monthly'):
        return 'monthly'
    recurring = price.get('recurring') if isinstance(price.get('recurring'), dict) else {}
    interval = recurring.get('interval') if isinstance(recurring.get('interval'), str) else ''
    if interval == 'year':
        return 'yearly'
    if interval == 'month':
        return 'monthly'
    return ''


def _plan_and_renewal(obj):
    meta = obj.get('metadata') if isinstance(obj.get('metadata'), dict) else {}
    meta_plan = meta.get('plan') if meta.get('plan') in ('monthly', 'yearly') else ''
    plan = ''
    renews = _iso(obj.get('current_period_end'))
    lines = obj.get('lines') if isinstance(obj.get('lines'), dict) else {}
    data = lines.get('data') if isinstance(lines.get('data'), list) else []
    items = obj.get('items') if isinstance(obj.get('items'), dict) else {}
    item_data = items.get('data') if isinstance(items.get('data'), list) else []
    sources = data or item_data
    if sources and isinstance(sources[0], dict):
        price = sources[0].get('price') if isinstance(sources[0].get('price'), dict) else {}
        plan = _plan_from_price(price)
        period = sources[0].get('period') if isinstance(sources[0].get('period'), dict) else {}
        if not renews:
            renews = _iso(period.get('end'))
    if not plan:
        plan = meta_plan
    return plan, renews


def _email_from(obj):
    details = obj.get('customer_details') if isinstance(obj.get('customer_details'), dict) else {}
    for value in (details.get('email'), obj.get('customer_email'), obj.get('email')):
        if isinstance(value, str) and '@' in value:
            return value.strip().lower()
    return ''


def handle_event(event):
    if not isinstance(event, dict):
        return
    event_id = event.get('id') if isinstance(event.get('id'), str) else ''
    if event_id and fastspring.event_seen(event_id):
        return
    event_type = event.get('type') if isinstance(event.get('type'), str) else ''
    data = event.get('data') if isinstance(event.get('data'), dict) else {}
    obj = data.get('object') if isinstance(data.get('object'), dict) else {}
    if event_type == 'checkout.session.completed' and obj.get('mode') == 'subscription':
        status = obj.get('payment_status')
        if status in ('paid', 'no_payment_required', None, ''):
            email = _email_from(obj)
            subscription = _id(obj.get('subscription'))
            plan, renews = _plan_and_renewal(obj)
            if email and subscription:
                fastspring.issue_license(
                    email, subscription, session_id=_id(obj.get('id')) or '',
                    customer_id=_id(obj.get('customer')), plan=plan, renews_at=renews)
    elif event_type == 'invoice.paid':
        email = _email_from(obj)
        subscription = _id(obj.get('subscription'))
        plan, renews = _plan_and_renewal(obj)
        if subscription and email:
            fastspring.issue_license(email, subscription, customer_id=_id(obj.get('customer')), plan=plan, renews_at=renews)
        elif subscription:
            fastspring.reactivate_subscription(subscription)
    elif event_type == 'customer.subscription.deleted':
        fastspring.revoke_subscription(_id(obj.get('id')) or (obj.get('id') if isinstance(obj.get('id'), str) else ''))
    elif event_type == 'customer.subscription.updated':
        subscription = obj.get('id') if isinstance(obj.get('id'), str) else ''
        if obj.get('status') in REVOKE_STATUS:
            fastspring.revoke_subscription(subscription)
        elif obj.get('status') in ('active', 'trialing'):
            plan, renews = _plan_and_renewal(obj)
            fastspring.reactivate_subscription(subscription, plan=plan, renews_at=renews)
    elif event_type == 'charge.refunded':
        fastspring.revoke_customer(_id(obj.get('customer')))
    if event_id:
        fastspring.mark_event(event_id, event_type)
