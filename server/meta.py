"""Small helpers for download logs: language, file kind, and a failure category.

Nothing here stores a raw IP or a User-Agent. Device and OS are not recorded
(Search Console already covers those).
"""
import os, re

IMAGE_EXT = ('.jpg', '.jpeg', '.png', '.webp', '.gif', '.heic', '.bmp', '.avif')
AUDIO_EXT = ('.mp3', '.m4a', '.aac', '.opus', '.ogg', '.wav', '.flac')
VIDEO_EXT = ('.mp4', '.m4v', '.webm', '.mkv', '.mov', '.avi')


def browser_lang(header):
    """Primary language tag from Accept-Language, for example 'sk' from 'sk-SK,en;q=0.8'.

    Returns '?' when the header is missing or not a language tag. The raw header is not kept.
    """
    raw = (header or '').split(',')[0].strip()
    if not raw or raw == '*':
        return '?'
    tag = raw.split(';')[0].strip().lower().replace('_', '-')
    primary = tag.split('-')[0]
    if re.fullmatch(r'[a-z]{2,3}', primary):
        return primary
    return '?'


def _names_of(job, it):
    names = []
    for row in list(it.get('assets') or []) + list(it.get('links') or []):
        names.append(str(row.get('name') or ''))
    for path in it.get('files') or []:
        names.append(os.path.basename(str(path)))
    return [n.lower() for n in names if n]


def item_kind(job, it):
    """'mp3', 'photo' or 'video' from the request and the files that were produced."""
    if str((job or {}).get('quality') or '') == 'audio':
        return 'mp3'
    names = _names_of(job, it or {})
    has_image = any(n.endswith(IMAGE_EXT) for n in names)
    has_audio = any(n.endswith(AUDIO_EXT) for n in names)
    has_video = any(n.endswith(VIDEO_EXT) for n in names)
    if has_image and not has_video and not has_audio:
        return 'photo'
    if has_audio and not has_video and not has_image:
        return 'mp3'
    if (job or {}).get('photos') and not names:
        return 'photo'
    return 'video'


def fail_reason(message):
    """A short category for a failed item, never the raw exception dump beyond the friendly sentence."""
    m = (message or '').lower()
    if not m:
        return 'other'
    if 'watermark' in m:
        return 'watermark'
    if 'paused for a short while on our side' in m or 'traffic_exhausted' in m:
        return 'proxy_exhausted'
    if 'live stream' in m:
        return 'live'
    if 'longer than' in m or 'minutes on your plan' in m:
        return 'too_long'
    if 'larger than' in m or 'size limit' in m or '1 gb' in m or '1gb' in m:
        return 'too_large'
    if 'age-restricted' in m or 'age restricted' in m:
        return 'age_restricted'
    if 'not supported' in m or 'unsupported' in m:
        return 'unsupported'
    if 'busy' in m or 'limiting downloads' in m or 'too many requests' in m or 'rate limit' in m or 'rate-limit' in m:
        return 'rate_limit'
    if 'hiker' in m and 'limit' in m:
        return 'hiker_limit'
    if 'private' in m or 'password-protected' in m or 'password protected' in m or 'needs a login' in m:
        return 'private'
    if 'blocked' in m or 'restricted this post' in m or 'confirm you are not' in m or 'not a bot' in m:
        return 'blocked'
    if 'not available' in m or 'deleted' in m:
        return 'unavailable'
    if 'nothing to download' in m or 'no media' in m or 'no video' in m:
        return 'no_media'
    if 'connection' in m or 'timed out' in m or 'internet' in m:
        return 'network'
    return 'other'


def proxy_tier(it):
    """Which paid path this item used, if any: residential, cheap, hiker, warp (free), or direct."""
    it = it or {}
    routes = it.get('routes') or []
    if routes:
        return routes[-1]   # the route the link ended on (see web._note_route)
    for key in ('proxy_media', 'proxy_extract', 'proxy_tier'):
        value = (it.get(key) or '').strip()
        if value:
            return value
    if it.get('hiker_tried') or it.get('hikerapi'):
        return 'hiker'
    return 'direct'


def job_proxy_tier(job):
    used = [proxy_tier(it) for it in (job or {}).get('items') or []]
    for name in ('residential', 'hiker', 'cheap'):
        if name in used:
            return name
    if any(name != 'direct' for name in used):
        return next(name for name in used if name != 'direct')
    return 'direct' if used else 'direct'
