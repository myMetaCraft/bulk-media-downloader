"""Pictures for Auto mode: image posts, carousels and galleries via gallery-dl.

Videos stay with yt-dlp. YouTube, Vimeo and Dailymotion are skipped here so a video
does not also save its thumbnail. A missing gallery-dl, or a site that blocks us,
returns no files and leaves the video result alone.
"""
import os, subprocess, sys
from urllib.parse import urlparse

IMAGE_EXT = {'.jpg', '.jpeg', '.png', '.webp', '.gif', '.avif', '.heic'}
# gallery-dl on these hosts mostly saves a thumbnail of a video we already download.
VIDEO_ONLY = (
    'youtube.com', 'youtu.be', 'youtube-nocookie.com',
    'vimeo.com', 'dailymotion.com', 'dai.ly',
)


def is_image(path):
    return os.path.splitext(path)[1].lower() in IMAGE_EXT


def supports_images(url):
    host = (urlparse(url).hostname or '').lower()
    if host.startswith('www.'):
        host = host[4:]
    return not any(host == name or host.endswith('.' + name) for name in VIDEO_ONLY)


def download_images(url, folder, proxy=None, cookies=None, limit=40):
    """Image files saved under folder, or [] when this URL has no picture extractor or the fetch failed."""
    if not url or not supports_images(url):
        return []
    dest = os.path.join(folder, 'images')
    os.makedirs(dest, exist_ok=True)
    cmd = [
        sys.executable, '-m', 'gallery_dl',
        '--quiet', '--no-input', '--no-colors',
        '--retries', '2',
        '--http-timeout', '30',
        '--windows-filenames',
        '--directory', dest,
        '--range', f'1-{int(limit)}',
        '--filesize-min', '2k',
        '--filesize-max', '20M',
        '--filter', "extension in ('jpg', 'jpeg', 'png', 'webp', 'gif', 'avif', 'heic')",
        '--filename', '{num:>02}.{extension}',
    ]
    if proxy:
        cmd.extend(['--proxy', proxy])
    if cookies and os.path.isfile(cookies):
        cmd.extend(['--cookies', cookies])
    cmd.append(url)
    try:
        subprocess.run(cmd, capture_output=True, text=True, timeout=180)
    except Exception as e:
        print('gallery-dl:', type(e).__name__, flush=True)
        return []
    found = []
    for root, _, names in os.walk(dest):
        for name in sorted(names):
            path = os.path.join(root, name)
            if is_image(path) and os.path.isfile(path) and os.path.getsize(path) >= 500:
                found.append(path)
    return found
