"""Page translations for wave 2 locales.

get(lang, slug) returns a page dict or None if that translation is not ready yet.
The generator skips missing packs and only emits hreflang for pages that exist.
"""

from i18n_core import CORE as _CORE
from i18n_landers import LANDERS as _LANDERS
from i18n_types import TYPES as _TYPES
from i18n_guides import GUIDES as _GUIDES
from i18n_howtos import HOWTOS as _HOWTOS

# Later batches (how-tos, remaining types, new locales) are merged here as they are added.
_PACKS = (_CORE, _LANDERS, _TYPES, _GUIDES, _HOWTOS)


def get(lang, slug):
    for pack in _PACKS:
        data = (pack.get(lang) or {}).get(slug)
        if data:
            return data
    return None
