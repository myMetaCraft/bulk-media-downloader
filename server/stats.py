"""Summarize download events from /data/logs/api.log (kept about 14 days).

    python stats.py --log-dir /data/logs --days 14
    python stats.py --log-dir /data/logs --start 2026-11-27 --end 2026-12-04 --weekly
    python stats.py --log-dir /data/logs --days 7 --json
"""
import argparse, json, os, sys, time
from collections import Counter
from datetime import date, datetime, timedelta, timezone

ATTRIBUTION = 'IP Geolocation by DB-IP (https://db-ip.com/)'

DURATION_BUCKETS = (
    ('0-60s', 0, 60),
    ('1-5m', 60, 300),
    ('5-10m', 300, 600),
    ('10m+', 600, None),
)
SIZE_BUCKETS = (
    ('0-5mb', 0, 5 * 1024 * 1024),
    ('5-25mb', 5 * 1024 * 1024, 25 * 1024 * 1024),
    ('25-100mb', 25 * 1024 * 1024, 100 * 1024 * 1024),
    ('100mb+', 100 * 1024 * 1024, None),
)
WAIT_BUCKETS = (
    ('0-5s', 0, 5),
    ('5-15s', 5, 15),
    ('15-60s', 15, 60),
    ('60s+', 60, None),
)


def log_paths(log_dir):
    if not log_dir or not os.path.isdir(log_dir):
        return []
    try:
        names = os.listdir(log_dir)
    except OSError:
        return []
    dated = sorted(n for n in names if n.startswith('api.log.') and n != 'api.log.')
    paths = [os.path.join(log_dir, n) for n in dated]
    current = os.path.join(log_dir, 'api.log')
    if os.path.isfile(current):
        paths.append(current)
    return paths


def _load_event(line):
    line = line.strip()
    if not line.startswith('evt '):
        return None
    try:
        ev = json.loads(line[4:])
    except ValueError:
        return None
    return ev if isinstance(ev, dict) else None


def _day_utc(ts):
    try:
        return datetime.fromtimestamp(int(ts), timezone.utc).date().isoformat()
    except (TypeError, ValueError, OSError):
        return ''


def iter_events(log_dir, since=0, until=None):
    until = until if until is not None else time.time() + 1
    for path in log_paths(log_dir):
        try:
            fh = open(path, encoding='utf-8', errors='replace')
        except OSError:
            continue
        with fh:
            for line in fh:
                ev = _load_event(line)
                if ev is None:
                    continue
                try:
                    when = int(ev.get('t') or 0)
                except (TypeError, ValueError):
                    when = 0
                if since and when and when < since:
                    continue
                if when and when >= until:
                    continue
                yield ev


def _bucket(value, buckets):
    try:
        n = int(value or 0)
    except (TypeError, ValueError):
        n = 0
    for name, low, high in buckets:
        if n >= low and (high is None or n < high):
            return name
    return buckets[-1][0]


def _int(value, default=0):
    try:
        return int(value or 0)
    except (TypeError, ValueError):
        return default


def _pctiles(values):
    if not values:
        return {'avg': 0, 'p50': 0, 'p90': 0, 'n': 0}
    data = sorted(values)
    n = len(data)
    def at(p):
        return data[min(n - 1, max(0, int(round((p / 100) * (n - 1)))))]
    return {'avg': int(round(sum(data) / n)), 'p50': at(50), 'p90': at(90), 'n': n}


def _parse_day(value, default=None):
    text = str(value or '').strip()
    if not text:
        return default
    try:
        return date.fromisoformat(text[:10])
    except ValueError:
        return default


def range_bounds(days=14, start=None, end=None, now=None):
    now = int(time.time() if now is None else now)
    today = datetime.fromtimestamp(now, timezone.utc).date()
    end_day = _parse_day(end, today)
    if start:
        start_day = _parse_day(start, end_day)
    else:
        days = max(1, int(days or 14))
        start_day = end_day - timedelta(days=days - 1)
    if start_day > end_day:
        start_day, end_day = end_day, start_day
    start_ts = int(datetime(start_day.year, start_day.month, start_day.day, tzinfo=timezone.utc).timestamp())
    end_ts = int(datetime(end_day.year, end_day.month, end_day.day, tzinfo=timezone.utc).timestamp()) + 86400
    return start_day.isoformat(), end_day.isoformat(), start_ts, end_ts


def proxy_rates():
    def rate(name, default=None):
        raw = os.environ.get(name)
        if raw is None or str(raw).strip() == '':
            return default
        try:
            return float(raw)
        except ValueError:
            return default
    # Cheap proxy default: $5 per 5 GB. Residential is only priced when set on the server.
    return {
        'cheap': rate('PROXY_USD_PER_GB_CHEAP', 1.0),
        'residential': rate('PROXY_USD_PER_GB_RESIDENTIAL', None),
        'hiker': rate('PROXY_USD_PER_GB_HIKER', None),
        'direct': 0.0,
        'warp': 0.0,   # free Cloudflare WARP exit
        'proton': 0.0, # the owner's Proton VPN (flat subscription, no per-GB cost)
        'ipv6': 0.0,   # a random address from the server's own free IPv6 /64
    }


def _cost(bytes_n, tier, rates):
    rate = (rates or {}).get(tier)
    if rate is None:
        return None
    return round((max(0, _int(bytes_n)) / 1_000_000_000) * float(rate), 4)


def summarize(log_dir, days=14, start=None, end=None, now=None):
    start_day, end_day, since, until = range_bounds(days, start, end, now)
    jobs = items_ok = items_fail = unknown = 0
    countries = Counter()
    langs = Counter()
    platforms = Counter()
    kinds = Counter()
    fails = Counter()
    country_platform = Counter()
    platform_fail = Counter()
    duration_buckets = Counter()
    size_buckets = Counter()
    wait_buckets = Counter()
    waits = []
    proxy_bytes_tier = Counter()
    proxy_bytes_platform = Counter()
    proxy_jobs_tier = Counter()
    proxy_cost_platform = Counter()
    rates = proxy_rates()

    for ev in iter_events(log_dir, since, until):
        kind = ev.get('e') or ev.get('event') or ''
        country = ev.get('country') or '?'
        lang = ev.get('lang') or '?'
        platform = ev.get('platform') or '?'
        if kind == 'job_created':
            jobs += 1
            if not ev.get('vid'):
                unknown += 1
            countries[country] += 1
            langs[lang] += 1
            plats = ev.get('platforms')
            if isinstance(plats, dict):
                for name, count in plats.items():
                    platforms[name] += _int(count)
                    country_platform[f'{country}\t{name}'] += _int(count)
            continue
        if kind == 'item_result':
            ok = bool(ev.get('ok'))
            if ok:
                items_ok += 1
            else:
                items_fail += 1
                reason = ev.get('fail') or 'other'
                fails[reason] += 1
                platform_fail[f'{platform}\t{reason}'] += 1
            kinds[ev.get('type') or ev.get('kind') or '?'] += 1
            duration_buckets[_bucket(ev.get('duration'), DURATION_BUCKETS)] += 1
            size_buckets[_bucket(ev.get('bytes'), SIZE_BUCKETS)] += 1
            wait = _int(ev.get('wait'))
            waits.append(wait)
            wait_buckets[_bucket(wait, WAIT_BUCKETS)] += 1
            added = _int(ev.get('proxy_bytes'))
            tier = ev.get('proxy') or 'direct'
            if added:
                proxy_bytes_tier[tier] += added
                proxy_bytes_platform[platform] += added
                part = _cost(added, tier, rates)
                if part:
                    proxy_cost_platform[platform] += part
            continue
        if kind == 'job_result':
            proxy_jobs_tier[ev.get('proxy') or 'direct'] += 1

    cost_total = round(sum(proxy_cost_platform.values()), 4) if proxy_cost_platform else 0
    try:
        import visitors
        ret = visitors.returns(start=start_day, end=end_day, today=end_day)
        ret['unknown'] = unknown
    except Exception:
        ret = {'new': 0, 'returning': 0, 'visitors': 0, 'unknown': 0, 'visit_days': 0,
               'd1': {'eligible': 0, 'returned': 0, 'rate': None},
               'd7': {'eligible': 0, 'returned': 0, 'rate': None},
               'd30': {'eligible': 0, 'returned': 0, 'rate': None}}
        ret['unknown'] = unknown

    return {
        'days': (date.fromisoformat(end_day) - date.fromisoformat(start_day)).days + 1,
        'start': start_day,
        'end': end_day,
        'since': since,
        'attribution': ATTRIBUTION,
        'jobs': jobs,
        'items_ok': items_ok,
        'items_fail': items_fail,
        'by_country': dict(countries.most_common()),
        'by_lang': dict(langs.most_common()),
        'by_platform': dict(platforms.most_common()),
        'by_kind': dict(kinds.most_common()),
        'by_fail': dict(fails.most_common()),
        'by_country_platform': {k.replace('\t', '/'): v for k, v in country_platform.most_common()},
        'by_platform_fail': {k.replace('\t', '/'): v for k, v in platform_fail.most_common()},
        'duration': dict(duration_buckets),
        'size': dict(size_buckets),
        'wait': dict(wait_buckets),
        'wait_seconds': _pctiles(waits),
        'proxy_bytes_by_tier': dict(proxy_bytes_tier.most_common()),
        'proxy_bytes_by_platform': dict(proxy_bytes_platform.most_common()),
        'proxy_cost_by_platform': {k: round(v, 4) for k, v in proxy_cost_platform.most_common()},
        'proxy_cost_total': cost_total,
        'proxy_rates_usd_per_gb': {k: v for k, v in rates.items() if v is not None},
        'jobs_by_proxy': dict(proxy_jobs_tier.most_common()),
        'returns': ret,
    }


def _block(title, rows, suffix=''):
    lines = [title]
    if not rows:
        lines.append('  (none)')
        return '\n'.join(lines)
    width = max(len(str(k)) for k in rows)
    total = sum(rows.values()) or 1
    for key, value in rows.items():
        extra = f'  {value * 100 / total:.1f}%'
        lines.append(f'  {str(key):<{width}}  {value}{suffix}{extra}')
    return '\n'.join(lines)


def _rate(item):
    if not item or item.get('rate') is None:
        return 'n/a'
    return f"{item['rate']}% ({item['returned']}/{item['eligible']})"


def render(report):
    wait = report.get('wait_seconds') or {}
    ret = report.get('returns') or {}
    lines = [
        f"Download stats, {report.get('start')} to {report.get('end')} ({report.get('days')} days)",
        f"{report.get('attribution')}",
        f"Jobs: {report.get('jobs', 0)}   items ok: {report.get('items_ok', 0)}   items failed: {report.get('items_fail', 0)}",
        f"Time to file: avg {wait.get('avg', 0)}s  p50 {wait.get('p50', 0)}s  p90 {wait.get('p90', 0)}s  (n={wait.get('n', 0)})",
        f"Visitors: new {ret.get('new', 0)}  returning {ret.get('returning', 0)}  "
        f"unknown {ret.get('unknown', 0)}  "
        f"D1 {_rate(ret.get('d1'))}  D7 {_rate(ret.get('d7'))}  D30 {_rate(ret.get('d30'))}",
        f"Proxy cost (estimated): ${report.get('proxy_cost_total') or 0:.2f}",
        '',
        _block('By country', report.get('by_country') or {}),
        '',
        _block('By browser language', report.get('by_lang') or {}),
        '',
        _block('By platform', report.get('by_platform') or {}),
        '',
        _block('By type', report.get('by_kind') or {}),
        '',
        _block('By failure reason', report.get('by_fail') or {}),
        '',
        _block('Country × platform', report.get('by_country_platform') or {}),
        '',
        _block('Platform × failure', report.get('by_platform_fail') or {}),
        '',
        _block('Duration', report.get('duration') or {}),
        '',
        _block('File size', report.get('size') or {}),
        '',
        _block('Time to file', report.get('wait') or {}),
        '',
        _block('Proxy bytes by tier', report.get('proxy_bytes_by_tier') or {}, suffix=' B'),
        '',
        _block('Proxy bytes by platform', report.get('proxy_bytes_by_platform') or {}, suffix=' B'),
        '',
        _block('Proxy cost by platform (USD)', report.get('proxy_cost_by_platform') or {}, suffix=''),
        '',
        _block('Jobs by proxy tier', report.get('jobs_by_proxy') or {}),
    ]
    return '\n'.join(lines) + '\n'


def _top(rows, n=5):
    items = list((rows or {}).items())[:n]
    if not items:
        return 'none'
    return ', '.join(f'{k} {v}' for k, v in items)


def weekly(report):
    """Compact human-readable summary for a weekly chat message."""
    wait = report.get('wait_seconds') or {}
    ret = report.get('returns') or {}
    fails = report.get('items_fail') or 0
    ok = report.get('items_ok') or 0
    total = ok + fails
    fail_pct = f'{fails * 100 / total:.0f}%' if total else '0%'
    lines = [
        f"Download stats {report.get('start')} – {report.get('end')}",
        f"Jobs: {report.get('jobs', 0)}  |  ok: {ok}  |  failed: {fails} ({fail_pct})",
        f"Top countries: {_top(report.get('by_country'))}",
        f"Top platforms: {_top(report.get('by_platform'))}",
        f"Types: {_top(report.get('by_kind'))}",
        f"Failures: {_top(report.get('by_fail'))}",
        f"Time to file: avg {wait.get('avg', 0)}s, p90 {wait.get('p90', 0)}s",
        f"Proxy: {_top(report.get('proxy_bytes_by_tier'))}  |  est. ${report.get('proxy_cost_total') or 0:.2f}",
        f"Visitors: new {ret.get('new', 0)}, returning {ret.get('returning', 0)}, "
        f"unknown {ret.get('unknown', 0)}  |  "
        f"D1 {_rate(ret.get('d1'))}  D7 {_rate(ret.get('d7'))}  D30 {_rate(ret.get('d30'))}",
    ]
    return '\n'.join(lines) + '\n'


def main(argv=None):
    parser = argparse.ArgumentParser(description='Show download stats from api.log (country, language, failures, proxy use, returns).')
    parser.add_argument('--log-dir', default=(os.environ.get('LOG_DIR') or '/data/logs'),
                        help='Directory with api.log (default /data/logs)')
    parser.add_argument('--days', type=int, default=int(os.environ.get('LOG_KEEP_DAYS') or 14),
                        help='How many days to include (default 14)')
    parser.add_argument('--start', help='First day UTC, YYYY-MM-DD')
    parser.add_argument('--end', help='Last day UTC, YYYY-MM-DD')
    parser.add_argument('--json', action='store_true', help='Print JSON instead of text')
    parser.add_argument('--weekly', action='store_true', help='Print a compact weekly chat summary (with JSON if --json)')
    args = parser.parse_args(argv)
    report = summarize(args.log_dir, days=args.days, start=args.start, end=args.end)
    if args.json and args.weekly:
        json.dump({'report': report, 'weekly': weekly(report)}, sys.stdout, indent=2)
        sys.stdout.write('\n')
    elif args.json:
        json.dump(report, sys.stdout, indent=2)
        sys.stdout.write('\n')
    elif args.weekly:
        sys.stdout.write(weekly(report))
    else:
        sys.stdout.write(render(report))
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
