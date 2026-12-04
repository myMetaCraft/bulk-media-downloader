"""Private download-stats page, served only by the API process at /stats.

The page is off until STATS_PASSWORD is set on the server. The password is never
written to logs, to the repository, or into the HTML. Login attempts are
rate-limited. The session is an HttpOnly cookie scoped to /stats.
"""
import hashlib, hmac, os, secrets, time
from collections import defaultdict, deque
from datetime import datetime, timezone
from html import escape
from urllib.parse import parse_qs

import auth

COOKIE = 'bmd_stats'
SESSION_HOURS = 24 * 7
LOGIN_WINDOW = 15 * 60
LOGIN_MAX = 5
_fails = defaultdict(deque)
_secret = secrets.token_bytes(32)


def password_set():
    return bool((os.environ.get('STATS_PASSWORD') or '').strip())


def _expected_hash():
    raw = (os.environ.get('STATS_PASSWORD') or '').strip()
    if not raw:
        return None
    return hashlib.sha256(raw.encode('utf-8')).digest()


def password_ok(given):
    expected = _expected_hash()
    if expected is None or given is None:
        return False
    got = hashlib.sha256(str(given).encode('utf-8')).digest()
    return hmac.compare_digest(got, expected)


def login_allowed(ip):
    now = time.time()
    q = _fails[ip or '?']
    while q and now - q[0] > LOGIN_WINDOW:
        q.popleft()
    return len(q) < LOGIN_MAX


def login_fail(ip):
    _fails[ip or '?'].append(time.time())


def login_ok(ip):
    _fails.pop(ip or '?', None)


def _sign(payload):
    return hmac.new(_secret, payload.encode('utf-8'), hashlib.sha256).hexdigest()


def make_session():
    exp = int(time.time()) + SESSION_HOURS * 3600
    nonce = secrets.token_hex(16)
    payload = f'{exp}.{nonce}'
    return f'{payload}.{_sign(payload)}'


def session_ok(cookie_header):
    if not password_set() or not cookie_header:
        return False
    token = ''
    for part in cookie_header.split(';'):
        name, _, value = part.strip().partition('=')
        if name == COOKIE:
            token = value.strip()
            break
    bits = token.split('.')
    if len(bits) != 3:
        return False
    exp, nonce, sig = bits
    if not exp.isdigit() or not nonce or not hmac.compare_digest(sig, _sign(f'{exp}.{nonce}')):
        return False
    return int(exp) >= int(time.time())


def cookie_header(token, secure):
    bits = f'{COOKIE}={token}; HttpOnly; SameSite=Strict; Path=/stats; Max-Age={SESSION_HOURS * 3600}'
    if secure:
        bits += '; Secure'
    return bits


def clear_cookie(secure):
    bits = f'{COOKIE}=; HttpOnly; SameSite=Strict; Path=/stats; Max-Age=0'
    if secure:
        bits += '; Secure'
    return bits


def form_password(raw, headers):
    ctype = (headers.get('Content-Type') or '').split(';')[0].strip().lower()
    if ctype == 'application/json':
        import json
        try:
            body = json.loads(raw.decode('utf-8') or '{}')
        except ValueError:
            return ''
        return str(body.get('password') or '')
    params = parse_qs(raw.decode('utf-8', 'replace'), keep_blank_values=True)
    return (params.get('password') or [''])[0]


def _heads():
    return (
        'X-Robots-Tag: noindex, nofollow, noarchive\r\n'
        'Referrer-Policy: no-referrer\r\n'
        'X-Frame-Options: DENY\r\n'
        'X-Content-Type-Options: nosniff\r\n'
        'Cache-Control: no-store\r\n'
        'Content-Security-Policy: default-src \'none\'; style-src \'unsafe-inline\'; script-src \'unsafe-inline\'; img-src \'none\'; connect-src \'self\'; form-action \'self\'; frame-ancestors \'none\'; base-uri \'none\'\r\n'
    )


LOGIN_PAGE = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, nofollow, noarchive">
<title>Stats</title>
<style>
  :root { color-scheme: light; --ink:#142033; --muted:#5b6b80; --line:#d7deea; --bg:#f4f7fb; --card:#fff; --accent:#1d4f91; --bad:#9b1c1c; }
  body { margin:0; font:16px/1.45 system-ui, sans-serif; background:var(--bg); color:var(--ink); }
  main { max-width:22rem; margin:12vh auto; padding:1.5rem; background:var(--card); border:1px solid var(--line); border-radius:12px; }
  h1 { font-size:1.2rem; margin:0 0 1rem; }
  label { display:block; font-weight:600; margin-bottom:.35rem; }
  input { width:100%; box-sizing:border-box; padding:.6rem .7rem; border:1px solid var(--line); border-radius:8px; font:inherit; }
  button { margin-top:1rem; width:100%; padding:.7rem; border:0; border-radius:8px; background:var(--accent); color:#fff; font:inherit; font-weight:600; cursor:pointer; }
  .err { color:var(--bad); margin:0 0 1rem; }
</style>
</head>
<body>
<main>
  <h1>Download stats</h1>
  __ERROR__
  <form method="post" action="/stats/login" autocomplete="current-password">
    <label for="password">Password</label>
    <input id="password" name="password" type="password" required autofocus>
    <button type="submit">Open</button>
  </form>
</main>
</body>
</html>
"""


DASHBOARD_PAGE = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, nofollow, noarchive">
<title>Download stats</title>
<style>
  :root { color-scheme: light; --ink:#142033; --muted:#5b6b80; --line:#d7deea; --bg:#f4f7fb; --card:#fff; --accent:#1d4f91; --bar:#2a6fdb; --bad:#9b1c1c; }
  * { box-sizing:border-box; }
  body { margin:0; font:15px/1.45 system-ui, sans-serif; background:var(--bg); color:var(--ink); }
  header { display:flex; flex-wrap:wrap; gap:.8rem 1.2rem; align-items:center; justify-content:space-between; padding:1rem 1.2rem; background:var(--card); border-bottom:1px solid var(--line); position:sticky; top:0; }
  h1 { font-size:1.15rem; margin:0; }
  form.range { display:flex; flex-wrap:wrap; gap:.5rem .8rem; align-items:end; }
  label { font-size:.8rem; color:var(--muted); display:flex; flex-direction:column; gap:.2rem; }
  input, select, button { font:inherit; padding:.4rem .5rem; border:1px solid var(--line); border-radius:7px; background:#fff; }
  button { cursor:pointer; }
  button.go { background:var(--accent); color:#fff; border:0; font-weight:600; padding:.45rem .9rem; }
  button.link { border:0; background:none; color:var(--muted); text-decoration:underline; padding:0; }
  main { padding:1rem 1.2rem 2rem; display:grid; gap:1rem; grid-template-columns:repeat(auto-fit, minmax(280px, 1fr)); }
  .wide { grid-column:1 / -1; }
  .kpis { display:grid; grid-template-columns:repeat(auto-fit, minmax(140px, 1fr)); gap:.7rem; }
  .kpi { background:var(--card); border:1px solid var(--line); border-radius:10px; padding:.8rem .9rem; }
  .kpi b { display:block; font-size:1.25rem; }
  .kpi span { color:var(--muted); font-size:.85rem; }
  section { background:var(--card); border:1px solid var(--line); border-radius:10px; padding:1rem; }
  section h2 { margin:0 0 .7rem; font-size:1rem; }
  .bar { display:grid; grid-template-columns:7.5rem 1fr 4.5rem; gap:.4rem; align-items:center; margin:.28rem 0; font-size:.9rem; }
  .bar em { font-style:normal; overflow:hidden; text-overflow:ellipsis; white-space:nowrap; }
  .bar i { display:block; height:.7rem; background:var(--bar); border-radius:4px; min-width:2px; }
  .bar b { font-weight:600; text-align:right; }
  .note { color:var(--muted); font-size:.85rem; margin:.4rem 0 0; }
  .err { color:var(--bad); }
  .attr { color:var(--muted); font-size:.8rem; padding:0 1.2rem 2rem; }
  .attr a { color:var(--muted); }
</style>
</head>
<body>
<header>
  <h1>Download stats</h1>
  <form class="range" id="range">
    <label>From <input type="date" name="start" id="start"></label>
    <label>To <input type="date" name="end" id="end"></label>
    <label>Quick
      <select id="quick">
        <option value="7">Last 7 days</option>
        <option value="14" selected>Last 14 days</option>
        <option value="30">Last 30 days</option>
        <option value="1">Today</option>
        <option value="custom">Custom range</option>
      </select>
    </label>
    <button class="go" type="submit">Show</button>
    <button class="link" type="submit" formaction="/stats/logout" formmethod="post">Log out</button>
  </form>
</header>
<p id="status" class="note" style="padding:0 1.2rem"></p>
<main id="main"></main>
<p class="attr" id="attr"></p>
<script>
(function () {
  var main = document.getElementById('main');
  var status = document.getElementById('status');
  function fmtDay(d) { return d.toISOString().slice(0, 10); }
  function daysAgo(n) {
    var d = new Date(); d.setUTCDate(d.getUTCDate() - (n - 1)); d.setUTCHours(0,0,0,0); return d;
  }
  function applyQuick() {
    var q = document.getElementById('quick').value;
    if (q === 'custom') return;
    var n = Number(q);
    document.getElementById('end').value = fmtDay(new Date());
    document.getElementById('start').value = fmtDay(daysAgo(n));
  }
  document.getElementById('quick').addEventListener('change', applyQuick);
  applyQuick();
  function barBlock(title, rows, suffix) {
    var entries = Object.entries(rows || {});
    var html = '<section><h2>' + title + '</h2>';
    if (!entries.length) return html + '<p class="note">No data in this range.</p></section>';
    var max = Math.max.apply(null, entries.map(function (r) { return r[1]; })) || 1;
    entries.forEach(function (r) {
      var w = Math.max(2, Math.round(r[1] * 100 / max));
      html += '<div class="bar"><em>' + esc(String(r[0])) + '</em><i style="width:' + w + '%"></i><b>' + esc(String(r[1])) + (suffix || '') + '</b></div>';
    });
    return html + '</section>';
  }
  function esc(s) { return String(s).replace(/[&<>"']/g, function (c) { return ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]); }); }
  function money(n) { return (n == null || n === '') ? '—' : ('$' + Number(n).toFixed(2)); }
  function rate(r) { return (!r || r.rate == null) ? '—' : (r.rate + '% (' + r.returned + '/' + r.eligible + ')'); }
  function render(d) {
    var ret = d.returns || {};
    var wait = d.wait_seconds || {};
    var cost = d.proxy_cost_by_platform || {};
    var bytes = d.proxy_bytes_by_platform || {};
    var kpis = '<div class="kpis wide">'
      + tile('Jobs', d.jobs)
      + tile('Items ok', d.items_ok)
      + tile('Items failed', d.items_fail)
      + tile('New visitors', ret.new)
      + tile('Returning', ret.returning)
      + tile('Unknown (no id)', ret.unknown)
      + tile('D1 / D7 / D30', rate(ret.d1) + ' · ' + rate(ret.d7) + ' · ' + rate(ret.d30))
      + tile('Time to file', 'avg ' + (wait.avg || 0) + 's · p90 ' + (wait.p90 || 0) + 's')
      + tile('Proxy cost', money(d.proxy_cost_total))
      + '</div>';
    var costRows = {};
    Object.keys(bytes).forEach(function (k) {
      var label = k + ' · ' + formatBytes(bytes[k]);
      if (cost[k] != null) label += ' · ' + money(cost[k]);
      costRows[label] = bytes[k];
    });
    main.innerHTML = kpis
      + barBlock('Countries', d.by_country)
      + barBlock('Browser languages', d.by_lang)
      + barBlock('Platforms', d.by_platform)
      + barBlock('Types', d.by_kind)
      + barBlock('Duration', d.duration)
      + barBlock('File size', d.size)
      + barBlock('Failure reasons', d.by_fail)
      + barBlock('Time to file', d.wait)
      + barBlock('Proxy use by platform', costRows)
      + barBlock('Proxy bytes by tier', d.proxy_bytes_by_tier, ' B')
      + barBlock('Country × platform', d.by_country_platform)
      + barBlock('Platform × failure', d.by_platform_fail);
    status.textContent = (d.start || '') + ' to ' + (d.end || '') + '  ·  ' + (d.jobs || 0) + ' jobs';
    document.getElementById('attr').innerHTML = esc(d.attribution || '');
    var a = document.getElementById('attr');
    a.innerHTML = 'IP Geolocation by <a href="https://db-ip.com">DB-IP</a>. Logs keep about 14 days. Return rates use the anonymous visitor store.';
  }
  function tile(label, value) { return '<div class="kpi"><b>' + esc(String(value == null ? '—' : value)) + '</b><span>' + esc(label) + '</span></div>'; }
  function formatBytes(n) {
    n = Number(n) || 0;
    if (n < 1024) return n + ' B';
    if (n < 1024*1024) return (n/1024).toFixed(1) + ' KB';
    if (n < 1024*1024*1024) return (n/1024/1024).toFixed(1) + ' MB';
    return (n/1024/1024/1024).toFixed(2) + ' GB';
  }
  function load() {
    var start = document.getElementById('start').value;
    var end = document.getElementById('end').value;
    status.textContent = 'Loading…';
    fetch('/stats/data?start=' + encodeURIComponent(start) + '&end=' + encodeURIComponent(end), {credentials: 'same-origin'})
      .then(function (r) {
        if (r.status === 401) { location.reload(); throw new Error('Please sign in again.'); }
        if (!r.ok) throw new Error('Could not load stats.');
        return r.json();
      })
      .then(render)
      .catch(function (e) { status.className = 'err'; status.textContent = e.message; });
  }
  document.getElementById('range').addEventListener('submit', function (e) {
    if (e.submitter && e.submitter.formAction && e.submitter.formAction.indexOf('/stats/logout') >= 0) return;
    e.preventDefault();
    load();
  });
  load();
})();
</script>
</body>
</html>
"""


def login_html(error=''):
    err = f'<p class="err">{escape(error)}</p>' if error else ''
    return LOGIN_PAGE.replace('__ERROR__', err)


def dashboard_html():
    return DASHBOARD_PAGE


def use_secure(headers):
    return auth.use_secure(headers)
