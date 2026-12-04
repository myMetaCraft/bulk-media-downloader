"""Free and Premium limits, and the license check.

lookup() accepts tokens from the LICENSES environment variable and keys issued by the
FastSpring webhook (server/fastspring.py). A missing or unknown token is Free.
"""
import os

FREE = {
    'name': 'free',
    'max_links': 33,
    'max_quality': 720,
    'max_duration': 3600,
    'ads': True,
    'fewer_ads': False,
    'priority': False,
    'price': '0',
}
PREMIUM = {
    'name': 'premium',
    'max_links': 100,
    'max_quality': 1080,
    'max_duration': 3600,
    'ads': True,
    'fewer_ads': True,
    'priority': True,
    'price': '28',
    'price_monthly': '28',
    'price_yearly': '120',
}


def _int(name, default):
    try:
        return int(os.environ.get(name, '').strip() or default)
    except ValueError:
        return int(default)


def limits_for(tier, free_links, free_quality, free_duration):
    """Free follows the server env (so the public limit stays one knob). Premium has its own."""
    if tier == 'premium':
        return {
            'name': 'premium',
            'max_links': _int('PREMIUM_MAX_LINKS', PREMIUM['max_links']),
            'max_quality': _int('PREMIUM_MAX_QUALITY', PREMIUM['max_quality']),
            'max_duration': _int('PREMIUM_MAX_DURATION', PREMIUM['max_duration']),
            'ads': True,
            'fewer_ads': True,
            'priority': True,
            'price': PREMIUM['price'],
            'price_monthly': PREMIUM['price_monthly'],
            'price_yearly': PREMIUM['price_yearly'],
        }
    return {
        'name': 'free',
        'max_links': free_links,
        'max_quality': free_quality,
        'max_duration': free_duration,
        'ads': True,
        'fewer_ads': False,
        'priority': False,
        'price': '0',
    }


class LicenseStore:
    """Map a bearer token to free or premium. Swap this class when a provider is chosen."""

    def __init__(self):
        self._premium = set()
        for part in os.environ.get('LICENSES', '').split(','):
            token = part.strip()
            if not token:
                continue
            if ':' in token:
                token, name = token.split(':', 1)
                if name.strip().lower() == 'premium':
                    self._premium.add(token.strip())
            else:
                self._premium.add(token)

    def lookup(self, token):
        if not token or not str(token).strip():
            return 'free'
        token = str(token).strip()
        if token in self._premium:
            return 'premium'
        import fastspring
        if fastspring.is_active(token):
            return 'premium'
        return 'free'


def token_from_headers(headers):
    auth = headers.get('Authorization') or ''
    if auth.lower().startswith('bearer '):
        return auth[7:].strip()
    return (headers.get('X-License') or '').strip()
