"""Anonymous returning visitors, with no cookies and no IP addresses.

The website stores a random 32-character id in localStorage and sends it with
each job. This module remembers the first-seen date and the days the id came
back, so D1/D7/D30 rates still work after api.log is rotated (logs stay 14 days).
The id is never stored next to an IP address here.
"""
import json, os, re, sqlite3, threading
from datetime import date, datetime, timedelta, timezone

VID_RE = re.compile(r'^[0-9a-f]{32}$')
KEEP_VISIT_DAYS = 40
_lock = threading.Lock()

def db_path():
    return (os.environ.get('VISITORS_DB_PATH') or '').strip() or '/data/visitors.sqlite'


def normalize_vid(value):
    value = str(value or '').strip().lower()
    return value if VID_RE.fullmatch(value) else ''


def _day(when=None):
    if when is None:
        return datetime.now(timezone.utc).date().isoformat()
    if isinstance(when, (int, float)):
        return datetime.fromtimestamp(int(when), timezone.utc).date().isoformat()
    if isinstance(when, datetime):
        if when.tzinfo is None:
            when = when.replace(tzinfo=timezone.utc)
        return when.astimezone(timezone.utc).date().isoformat()
    if isinstance(when, date):
        return when.isoformat()
    text = str(when).strip()
    return text[:10] if len(text) >= 10 else datetime.now(timezone.utc).date().isoformat()


def _connect(path=None):
    path = path or db_path()
    os.makedirs(os.path.dirname(path) or '.', exist_ok=True)
    con = sqlite3.connect(path, timeout=10)
    con.execute('CREATE TABLE IF NOT EXISTS visitors (vid TEXT PRIMARY KEY, first TEXT NOT NULL, days TEXT NOT NULL)')
    return con


def remember(vid, when=None, path=None):
    """Record a visit. Returns {vid, first, day, returning} or None when the id is invalid."""
    vid = normalize_vid(vid)
    if not vid:
        return None
    day = _day(when)
    cutoff = (date.fromisoformat(day) - timedelta(days=KEEP_VISIT_DAYS)).isoformat()
    with _lock:
        con = _connect(path)
        try:
            row = con.execute('SELECT first, days FROM visitors WHERE vid = ?', (vid,)).fetchone()
            if row:
                first, raw = row
                try:
                    days = [d for d in json.loads(raw) if isinstance(d, str)]
                except ValueError:
                    days = []
                if day not in days:
                    days.append(day)
                days = sorted({d for d in days if d >= cutoff})
                if first > day:
                    first = day
                con.execute('UPDATE visitors SET first = ?, days = ? WHERE vid = ?',
                            (first, json.dumps(days), vid))
                returning = first < day
            else:
                first = day
                days = [day]
                con.execute('INSERT INTO visitors(vid, first, days) VALUES (?, ?, ?)',
                            (vid, first, json.dumps(days)))
                returning = False
            con.commit()
        finally:
            con.close()
    return {'vid': vid, 'first': first, 'day': day, 'returning': bool(returning)}


def all_visitors(path=None):
    path = path or db_path()
    if not os.path.isfile(path):
        return []
    with _lock:
        con = _connect(path)
        try:
            rows = con.execute('SELECT vid, first, days FROM visitors').fetchall()
        finally:
            con.close()
    out = []
    for vid, first, raw in rows:
        try:
            days = [d for d in json.loads(raw) if isinstance(d, str)]
        except ValueError:
            days = []
        out.append({'vid': vid, 'first': first, 'days': sorted(set(days))})
    return out


def returns(path=None, today=None, start=None, end=None):
    """New vs returning in [start, end], plus D1/D7/D30 rates.

    Dn is the share of visitors first seen on a day F (with F+n already in the
    past and F+n at or before end) who also have a visit on F+n.
    """
    today = _day(today)
    start = start or '0000-01-01'
    end = end or today
    rows = all_visitors(path)
    new = returning = visits = 0
    for row in rows:
        days = [d for d in row['days'] if start <= d <= end]
        if not days:
            continue
        visits += len(days)
        if start <= row['first'] <= end:
            new += 1
        else:
            returning += 1

    def rate(gap):
        eligible = came = 0
        for row in rows:
            first = row['first']
            try:
                target = (date.fromisoformat(first) + timedelta(days=gap)).isoformat()
            except ValueError:
                continue
            if target > today or target > end:
                continue
            # A D30 rate needs the first-seen day to be at least 30 days before today.
            eligible += 1
            if target in row['days']:
                came += 1
        return {'eligible': eligible, 'returned': came,
                'rate': (round(came * 1000 / eligible) / 10 if eligible else None)}

    return {
        'new': new,
        'returning': returning,
        'visitors': new + returning,
        'visit_days': visits,
        'd1': rate(1),
        'd7': rate(7),
        'd30': rate(30),
    }
