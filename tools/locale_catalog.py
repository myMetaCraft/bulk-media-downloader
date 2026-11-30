"""Page translations for wave 2 locales.

get(lang, slug) returns a page dict or None if that translation is not ready yet.
The generator skips missing packs and only emits hreflang for pages that exist.
"""

from i18n_landers import LANDERS as _LANDERS
from i18n_types import TYPES as _TYPES

# Later batches (guides, how-tos) are merged here as they are added.
_PACKS = (_LANDERS, _TYPES)


def get(lang, slug):
    for pack in _PACKS:
        data = (pack.get(lang) or {}).get(slug)
        if data:
            return data
    return None
