"""Short memory of an extraction so the same link is not looked up twice.

Signed media URLs often carry an expire= timestamp. The cache keeps an entry only
until shortly before that moment, and never longer than EXTRACT_CACHE_SECONDS.
"""
import time
from urllib.parse import parse_qs, urlparse, urlunparse


def cache_key(url, quality, photos, max_duration):
    parts = urlparse(url)
    clean = urlunparse((parts.scheme, parts.netloc, parts.path, '', parts.query, ''))
    return (clean, str(quality), bool(photos), int(max_duration))


def ttl_for(plan, default_seconds, now=None):
    """Seconds to keep this plan. 0 means do not cache (the URL is already almost expired)."""
    now = time.time() if now is None else now
    expiries = []
    for asset in plan.get('assets') or []:
        query = parse_qs(urlparse(asset.get('upstream') or '').query)
        for name in ('expire', 'expires', 'expiry', 'e'):
            raw = (query.get(name) or [None])[0]
            if not raw:
                continue
            try:
                stamp = int(raw)
            except (TypeError, ValueError):
                continue
            if stamp > 1_000_000_000:
                expiries.append(stamp)
    if not expiries:
        return max(0, int(default_seconds))
    remain = min(expiries) - now - 30
    if remain < 15:
        return 0
    return int(min(default_seconds, remain))


class ExtractCache:
    def __init__(self, max_entries=500):
        self.max_entries = max_entries
        self._items = {}

    def get(self, key, now=None):
        now = time.time() if now is None else now
        item = self._items.get(key)
        if not item:
            return None
        if item['until'] <= now:
            self._items.pop(key, None)
            return None
        return item['plan']

    def put(self, key, plan, ttl, now=None):
        if ttl <= 0:
            return
        now = time.time() if now is None else now
        if len(self._items) >= self.max_entries:
            oldest = min(self._items, key=lambda k: self._items[k]['until'])
            self._items.pop(oldest, None)
        self._items[key] = {'plan': plan, 'until': now + ttl}
