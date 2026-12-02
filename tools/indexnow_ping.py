#!/usr/bin/env python3
"""Submit only URLs listed in the live sitemap to IndexNow."""
from __future__ import annotations

import json
import os
import re
import sys
import urllib.error
import urllib.request
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parent.parent
HOST = os.environ.get("INDEXNOW_HOST", "bulkmediadownloader.com")
SITEMAP = os.environ.get("INDEXNOW_SITEMAP", "https://bulkmediadownloader.com/sitemap.xml")
KEY_FILE = Path(os.environ.get("INDEXNOW_KEY_FILE", ROOT / "tools" / "indexnow.txt"))
ENDPOINT = os.environ.get("INDEXNOW_ENDPOINT", "https://api.indexnow.org/indexnow")
UA = "bmd-indexnow/1.0 (+https://bulkmediadownloader.com/)"
LOC_RE = re.compile(r"<loc>\s*([^<]+?)\s*</loc>", re.I)

KEY = KEY_FILE.read_text(encoding="utf-8").strip()
if not re.fullmatch(r"[A-Za-z0-9-]{8,128}", KEY):
    raise SystemExit(f"Invalid IndexNow key in {KEY_FILE}")


def fetch(url: str) -> str:
    req = urllib.request.Request(
        url,
        headers={"User-Agent": UA, "Accept": "application/xml,text/xml,text/plain,*/*"},
    )
    with urllib.request.urlopen(req, timeout=60) as res:
        return res.read().decode("utf-8", "replace")


def page_urls(sitemap_url: str, seen: set[str] | None = None) -> list[str]:
    if seen is None:
        seen = set()
    if sitemap_url in seen:
        return []
    seen.add(sitemap_url)
    xml = fetch(sitemap_url)
    locs = [match.group(1).strip() for match in LOC_RE.finditer(xml)]
    if re.search(r"<sitemapindex\b", xml, re.I):
        pages: list[str] = []
        for child in locs:
            pages.extend(page_urls(child, seen))
        return pages
    return locs


def allowed(url: str) -> bool:
    try:
        parsed = urlparse(url)
    except ValueError:
        return False
    return parsed.scheme == "https" and parsed.hostname in {HOST, f"www.{HOST}"}


urls = list(dict.fromkeys(url for url in page_urls(SITEMAP) if allowed(url)))
if not urls:
    raise SystemExit(f"No live https://{HOST} URLs found in {SITEMAP}")

payload = {
    "host": HOST,
    "key": KEY,
    "keyLocation": f"https://{HOST}/{KEY}.txt",
    "urlList": urls,
}
req = urllib.request.Request(
    ENDPOINT,
    data=json.dumps(payload).encode("utf-8"),
    method="POST",
    headers={"Content-Type": "application/json; charset=utf-8", "User-Agent": UA},
)
try:
    with urllib.request.urlopen(req, timeout=120) as res:
        status = res.status
        body = res.read().decode("utf-8", "replace")
except urllib.error.HTTPError as exc:
    status = exc.code
    body = exc.read().decode("utf-8", "replace")
    print(f"IndexNow {HOST}: {len(urls)} URLs, HTTP {status}" + (f"\n{body}" if body else ""), file=sys.stderr)
    sys.exit(1)

print(f"IndexNow {HOST}: {len(urls)} URLs, HTTP {status}" + (f"\n{body}" if body else ""))
if status not in (200, 202):
    sys.exit(1)
