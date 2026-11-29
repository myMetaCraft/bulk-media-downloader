"""Free and Premium limits, and the license check a payment provider will plug into.

No provider is wired up. lookup() reads LICENSES from the environment (a comma-separated
list of premium tokens). Replace lookup() with Lemon Squeezy, Paddle, or Stripe later.
A missing or unknown token is Free.
"""
import os

FREE = {
    'name': 'free',
    'max_links': 33,
    'max_quality': 720,
    'max_duration': 600,
    'ads': True,
    'priority': False,
    'price': '0',
}
PREMIUM = {
    'name': 'premium',
    'max_links': 100,
    'max_quality': 1080,
    'max_duration': 3600,
    'ads': False,
    'priority': True,
    'price': '4.99',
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
            'ads': False,
            'priority': True,
            'price': PREMIUM['price'],
        }
    return {
        'name': 'free',
        'max_links': free_links,
        'max_quality': free_quality,
        'max_duration': free_duration,
        'ads': True,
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
        if token and token.strip() in self._premium:
            return 'premium'
        return 'free'


def token_from_headers(headers):
    auth = headers.get('Authorization') or ''
    if auth.lower().startswith('bearer '):
        return auth[7:].strip()
    return (headers.get('X-License') or '').strip()
