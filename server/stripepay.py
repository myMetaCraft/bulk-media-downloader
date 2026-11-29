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

import fastspring

DEFAULT_PRICE_MONTHLY = 'price_1Uh8sXD4yx4F1IOBnxvOXzfa'
DEFAULT_PRICE_YEARLY = 'price_1Uh8saD4yx4F1IOB8NNk98Q2'
SUCCESS_URL = 'https://bulkmediadownloader.com/thanks/?session_id={CHECKOUT_SESSION_ID}'
CANCEL_URL = 'https://bulkmediadownloader.com/pricing/'
PORTAL_RETURN = 'https://bulkmediadownloader.com/pricing/'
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
    if plan == 'yearly':
        return os.environ.get('STRIPE_PRICE_YEARLY', '').strip() or DEFAULT_PRICE_YEARLY
    if plan == 'monthly':
        return os.environ.get('STRIPE_PRICE_MONTHLY', '').strip() or DEFAULT_PRICE_MONTHLY
    raise ValueError('Choose monthly or yearly.')


def checkout_pairs(plan):
    return [
        ('mode', 'subscription'),
        ('success_url', SUCCESS_URL),
        ('cancel_url', CANCEL_URL),
        ('allow_promotion_codes', 'true'),
        ('line_items[0][price]', price_for(plan)),
        ('line_items[0][quantity]', '1'),
    ]


def _form(pairs):
    return '&'.join(
        urllib.parse.quote(key, safe='') + '=' + urllib.parse.quote(value, safe='{}')
        for key, value in pairs).encode()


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
        ('return_url', PORTAL_RETURN),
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
            if email and subscription:
                fastspring.issue_license(
                    email, subscription, session_id=_id(obj.get('id')) or obj.get('id') or '',
                    customer_id=_id(obj.get('customer')))
    elif event_type == 'invoice.paid':
        email = _email_from(obj)
        subscription = _id(obj.get('subscription'))
        if subscription and email:
            fastspring.issue_license(email, subscription, customer_id=_id(obj.get('customer')))
        elif subscription:
            fastspring.reactivate_subscription(subscription)
    elif event_type == 'customer.subscription.deleted':
        fastspring.revoke_subscription(_id(obj.get('id')) or (obj.get('id') if isinstance(obj.get('id'), str) else ''))
    elif event_type == 'customer.subscription.updated':
        subscription = obj.get('id') if isinstance(obj.get('id'), str) else ''
        if obj.get('status') in REVOKE_STATUS:
            fastspring.revoke_subscription(subscription)
        elif obj.get('status') in ('active', 'trialing'):
            fastspring.reactivate_subscription(subscription)
    elif event_type == 'charge.refunded':
        fastspring.revoke_customer(_id(obj.get('customer')))
    if event_id:
        fastspring.mark_event(event_id, event_type)
