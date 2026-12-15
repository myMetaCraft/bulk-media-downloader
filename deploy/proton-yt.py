#!/usr/bin/env python3
"""Keep only YouTube-tested Proton exits in the YouTube rotation, and move a bot-checked exit to another Proton server.

Runs on the host as bmd-proton-yt.service (python3 standard library only). Rule from the owner: a Proton address enters
the YouTube rotation only after it saved a real short YouTube video (server/proton_yt_test.py, run inside the API
container with the same yt-dlp, PO-token plugin and Deno as the downloads). An exit that fails is never in the rotation.

  /data/proton/wgN.conf              the owner's own configs: read only, never changed or deleted here
  /data/proton-yt/active/wgN.conf    exit N moved to another Proton server (same key, other server); wins over wgN.conf
  /data/proton-yt/rotation.json      ports that passed the test; the API (PROTON_YT_ROTATION_FILE) reads it
  /data/proton-yt/request.<port>     written by the API on a YouTube bot check: bench the exit and look for a replacement
  /data/proton-yt/servers.json       public Proton server list (gluetun-servers on GitHub), refreshed weekly
  /data/logs/proton-yt.log           exit and server names only; never an address or a key

What happens:
  * start, and every PROTON_YT_FULL_HOURS (12): every exit is tested; only passes go in the rotation.
  * bot check (request file): exit out of the rotation at once, then up to PROTON_YT_CANDIDATES (4) other Proton
    servers are tried with this exit's key on a scratch port; the first one that passes the YouTube test becomes the
    exit's server, is tested again on the exit's own port and only then goes back in the rotation.
  * benched exits are tested again every PROTON_YT_RETEST_HOURS (168 = once a week): their current server first, then
    new candidates. The 12-hourly check of all exits skips benched ones so they are not tested more often than that.
  * python3 proton-yt.py swap proton6 [proton9 ...]   manual: look for a tested replacement server now (same rules).
    A server that was bot-checked or failed is skipped for PROTON_YT_SERVER_REST_HOURS (6), then may be tried again.
  * at most PROTON_YT_TESTS_PER_HOUR (24) tests per hour in total, so it can never loop.
"""
import json
import os
import random
import re
import subprocess
import sys
import time
import urllib.request

SRC = '/data/proton'
DIR = os.environ.get('PROTON_YT_DIR', '/data/proton-yt')
ACTIVE = os.path.join(DIR, 'active')
ROTATION = os.path.join(DIR, 'rotation.json')
STATE = os.path.join(DIR, 'state.json')
SERVERS = os.path.join(DIR, 'servers.json')
LOG = os.path.join(os.environ.get('LOG_DIR', '/data/logs'), 'proton-yt.log')
MULTI = '/data/warp-multi'
WIREPROXY = '/opt/warp-multi/bin/wireproxy'
CONTAINER = os.environ.get('PROTON_YT_CONTAINER', 'deploy-server-1')
TESTER = os.environ.get('PROTON_YT_TESTER', '/app/proton_yt_test.py')   # path inside the API container
SCRATCH_PORT = int(os.environ.get('PROTON_YT_SCRATCH_PORT', '40290'))
SERVERS_URL = os.environ.get('PROTON_YT_SERVERS_URL',
                             'https://raw.githubusercontent.com/qdm12/gluetun-servers/main/pkg/servers/protonvpn.json')
FULL_HOURS = float(os.environ.get('PROTON_YT_FULL_HOURS', '12'))
RETEST_HOURS = float(os.environ.get('PROTON_YT_RETEST_HOURS', '168'))   # benched exits: once a week (owner, 15.12)
REST_HOURS = float(os.environ.get('PROTON_YT_SERVER_REST_HOURS', '6'))
CANDIDATES = int(os.environ.get('PROTON_YT_CANDIDATES', '4'))
TESTS_PER_HOUR = int(os.environ.get('PROTON_YT_TESTS_PER_HOUR', '24'))
# Countries close to the server first (the box is in Helsinki); the rest of the paid list after them.
NEAR = [c.strip() for c in os.environ.get(
    'PROTON_YT_COUNTRIES', 'Finland,Sweden,Norway,Denmark,Estonia,Latvia,Lithuania,Poland,Germany,Netherlands,'
    'Belgium,Austria,Czech Republic,Switzerland,France,Italy,Spain,Portugal,Ireland,United Kingdom,Hungary,'
    'Romania,Slovakia,Slovenia,Croatia,Bulgaria,Greece,Luxembourg').split(',') if c.strip()]

_tests = []   # times of recent tests (hourly budget)


def log(msg):
    os.makedirs(os.path.dirname(LOG), exist_ok=True)
    with open(LOG, 'a') as f:
        f.write(time.strftime('%Y-%m-%d %H:%M:%S ') + msg + '\n')


def _write_json(path, data, mode=0o644):
    tmp = path + '.tmp'
    with open(tmp, 'w') as f:
        json.dump(data, f, indent=1, sort_keys=True)
    os.chmod(tmp, mode)
    os.replace(tmp, path)


def load_state():
    try:
        with open(STATE) as f:
            data = json.load(f)
        if isinstance(data, dict):
            data.setdefault('exits', {})
            data.setdefault('rest', {})
            return data
    except (OSError, ValueError):
        pass
    return {'exits': {}, 'rest': {}, 'full_at': 0}


def save(state):
    _write_json(STATE, state, 0o600)
    ok = sorted(int(e['port']) for e in state['exits'].values() if e.get('status') == 'ok')
    tested = {str(e['port']): e.get('tested', 0) for e in state['exits'].values() if e.get('port')}
    _write_json(ROTATION, {'ok': ok, 'updated': time.time(), 'tested': tested,
                           'exits': {k: {'status': v.get('status'), 'server': v.get('server', '')}
                                     for k, v in sorted(state['exits'].items())}})


def slots():
    out = {}
    for name in sorted(os.listdir(SRC)):
        m = re.fullmatch(r'wg(\d+)\.conf', name)
        if m:
            n = int(m.group(1))
            out[f'proton{n}'] = {'n': n, 'port': 40200 + n}
    return out


def config_of(n):
    for path in (os.path.join(ACTIVE, f'wg{n}.conf'), os.path.join(SRC, f'wg{n}.conf')):
        if os.path.isfile(path) and os.path.getsize(path):
            with open(path) as f:
                return f.read()
    return ''


def _field(conf, key):
    m = re.search(r'^\s*' + key + r'\s*=\s*(.+?)\s*$', conf, re.M | re.I)
    return m.group(1) if m else ''


def server_list():
    fresh = os.path.isfile(SERVERS) and time.time() - os.path.getmtime(SERVERS) < 7 * 86400
    if not fresh:
        try:
            req = urllib.request.Request(SERVERS_URL, headers={'User-Agent': 'bmd-proton-yt'})
            with urllib.request.urlopen(req, timeout=60) as r:
                data = json.loads(r.read().decode())
            if len(data.get('servers', [])) > 100:
                _write_json(SERVERS, data)
        except Exception as e:
            log(f'server list refresh failed ({type(e).__name__}); using the saved one')
    try:
        with open(SERVERS) as f:
            data = json.load(f)
    except (OSError, ValueError):
        return []
    return [s for s in data.get('servers', []) if s.get('vpn') == 'wireguard' and s.get('wgpubkey') and s.get('ips')
            and not s.get('free') and not s.get('secure_core') and not s.get('tor')]


def server_name(conf, servers):
    pub = _field(conf, 'PublicKey')
    for s in servers:
        if s['wgpubkey'] == pub:
            return s['server_name']
    return 'own config'


def _traffic(port, tries=10):
    for _ in range(tries):
        r = subprocess.run(['curl', '-s', '-m', '10', '-x', f'socks5h://127.0.0.1:{port}', 'https://api.ipify.org'],
                           capture_output=True, text=True)
        if r.returncode == 0 and r.stdout.strip():
            return True
        time.sleep(2)
    return False


def budget_ok():
    now = time.time()
    _tests[:] = [t for t in _tests if t > now - 3600]
    return len(_tests) < TESTS_PER_HOUR


def yt_test(port):
    """-> (passed, short reason). A real short YouTube download through 127.0.0.1:port, inside the API container."""
    _tests.append(time.time())
    if not _traffic(port):
        return False, 'no traffic'
    try:
        r = subprocess.run(['docker', 'exec', CONTAINER, 'timeout', '150', 'python', TESTER,
                            f'socks5://127.0.0.1:{port}'], capture_output=True, text=True, timeout=200)
    except subprocess.TimeoutExpired:
        return False, 'test timed out'
    line = (r.stdout.strip().splitlines() or [''])[-1]
    try:
        res = json.loads(line)
    except ValueError:
        return False, 'test did not run'
    if res.get('ok'):
        return True, 'saved a YouTube video' + (' (PO token)' if res.get('pot') else '')
    return False, 'YouTube bot check' if res.get('bot_check') else ('failed: ' + str(res.get('error', ''))[:120])


def restart_exit(name, n, port):
    """Point exit n at its active config (same steps as proton-exits.sh) and restart its wireproxy."""
    d = os.path.join(MULTI, name)
    os.makedirs(d, mode=0o700, exist_ok=True)
    conf = config_of(n)
    tmp = os.path.join(d, 'wg.conf.tmp')
    with open(tmp, 'w') as f:
        f.write(conf)
    os.chmod(tmp, 0o600)
    os.replace(tmp, os.path.join(d, 'wg.conf'))
    with open(os.path.join(d, 'wireproxy.conf'), 'w') as f:
        f.write(f'WGConfig = {d}/wg.conf\n\n[Socks5]\nBindAddress = 127.0.0.1:{port}\n')
    os.chmod(os.path.join(d, 'wireproxy.conf'), 0o600)
    subprocess.run(['systemctl', 'restart', f'bmd-wireproxy@{name}'], capture_output=True)


def candidate_conf(base, server):
    iface = base.split('[Peer]')[0].rstrip() + '\n\n'
    allowed = _field(base, 'AllowedIPs') or '0.0.0.0/0'
    ep = _field(base, 'Endpoint')
    port = ep.rsplit(':', 1)[-1] if ':' in ep else '51820'
    keep = _field(base, 'PersistentKeepalive') or '25'
    return (iface + f'[Peer]\nPublicKey = {server["wgpubkey"]}\nAllowedIPs = {allowed}\n'
            f'Endpoint = {random.choice(server["ips"])}:{port}\nPersistentKeepalive = {keep}\n')


def test_scratch(conf):
    d = os.path.join(DIR, 'scratch')
    os.makedirs(d, mode=0o700, exist_ok=True)
    with open(os.path.join(d, 'wg.conf'), 'w') as f:
        f.write(conf)
    os.chmod(os.path.join(d, 'wg.conf'), 0o600)
    with open(os.path.join(d, 'wireproxy.conf'), 'w') as f:
        f.write(f'WGConfig = {d}/wg.conf\n\n[Socks5]\nBindAddress = 127.0.0.1:{SCRATCH_PORT}\n')
    proc = subprocess.Popen([WIREPROXY, '-c', os.path.join(d, 'wireproxy.conf')],
                            stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    try:
        return yt_test(SCRATCH_PORT)
    finally:
        proc.terminate()
        try:
            proc.wait(10)
        except subprocess.TimeoutExpired:
            proc.kill()
        try:
            os.remove(os.path.join(d, 'wg.conf'))
        except OSError:
            pass


def rest(state, server, hours=REST_HOURS):
    if server and server != 'own config':
        state['rest'][server] = time.time() + hours * 3600


def try_swap(state, name, info, servers):
    """Look for another Proton server that passes the YouTube test for this exit. True when the exit is back."""
    n, port = info['n'], info['port']
    base = config_of(n)
    if not base or not servers:
        return False
    now = time.time()
    state['rest'] = {k: v for k, v in state['rest'].items() if v > now}
    used = {e.get('server') for k, e in state['exits'].items() if k != name}
    pool = [s for s in servers if s['server_name'] not in used and s['server_name'] not in state['rest']
            and s['wgpubkey'] != _field(base, 'PublicKey')]
    near = [s for s in pool if s.get('country') in NEAR]
    random.shuffle(near)
    far = [s for s in pool if s.get('country') not in NEAR]
    random.shuffle(far)
    for server in (near + far)[:CANDIDATES]:
        if not budget_ok():
            log(f'{name}: hourly test limit reached; trying again later')
            return False
        conf = candidate_conf(base, server)
        ok, why = test_scratch(conf)
        if not ok:
            rest(state, server['server_name'])
            log(f'{name}: candidate {server["server_name"]} ({server.get("country", "")}) not used: {why}')
            continue
        os.makedirs(ACTIVE, mode=0o700, exist_ok=True)
        path = os.path.join(ACTIVE, f'wg{n}.conf')
        with open(path + '.tmp', 'w') as f:
            f.write(conf)
        os.chmod(path + '.tmp', 0o600)
        os.replace(path + '.tmp', path)
        restart_exit(name, n, port)
        info_state = state['exits'].setdefault(name, {'port': port})
        info_state['server'] = server['server_name']
        ok2, why2 = yt_test(port)   # the same server again, now on the exit's own port
        if ok2:
            info_state.update(status='ok', tested=time.time(), why=why2)
            log(f'{name}: moved to {server["server_name"]} ({server.get("country", "")}); {why2}; back in the YouTube rotation')
            save(state)
            return True
        rest(state, server['server_name'])
        log(f'{name}: {server["server_name"]} passed on the scratch port but not on its own port ({why2}); stays out')
    return False


def check(state, name, info, servers, swap=True):
    e = state['exits'].setdefault(name, {'port': info['port']})
    e['port'] = info['port']
    e['server'] = server_name(config_of(info['n']), servers)
    if not budget_ok():
        return
    ok, why = yt_test(info['port'])
    e['tested'] = time.time()
    e['why'] = why
    if ok:
        if e.get('status') != 'ok':
            log(f'{name} ({e["server"]}): {why}; in the YouTube rotation')
        e['status'] = 'ok'
        save(state)
        return
    was = e.get('status')
    e['status'] = 'benched'
    e['benched_at'] = e.get('benched_at') if was == 'benched' else time.time()
    save(state)
    log(f'{name} ({e["server"]}): {why}; not in the YouTube rotation')
    if swap:
        rest(state, e['server'])
        try_swap(state, name, info, servers)
        save(state)


def bench(state, name, info, servers, reason):
    e = state['exits'].setdefault(name, {'port': info['port']})
    e['server'] = server_name(config_of(info['n']), servers)
    e.update(status='benched', benched_at=time.time(), tested=time.time(), why=reason)
    save(state)
    log(f'{name} ({e["server"]}): {reason} on a download; out of the YouTube rotation, looking for another server')
    rest(state, e['server'])
    if not try_swap(state, name, info, servers):
        log(f'{name}: no tested replacement yet; tried again in {RETEST_HOURS:g} h')
    save(state)


def main():
    os.makedirs(DIR, mode=0o755, exist_ok=True)
    os.makedirs(ACTIVE, mode=0o700, exist_ok=True)
    state = load_state()
    known = slots()
    for name in list(state['exits']):
        if name not in known:
            state['exits'].pop(name)
    # Nothing untested goes in: an exit this script has not passed yet starts out of the rotation.
    for name, info in known.items():
        state['exits'].setdefault(name, {'port': info['port'], 'status': 'untested'})
    save(state)
    log('started')
    while True:
        servers = server_list()
        known = slots()
        for f in sorted(os.listdir(DIR)):
            m = re.fullmatch(r'request\.(\d+)', f)
            if not m:
                continue
            port = int(m.group(1))
            try:
                with open(os.path.join(DIR, f)) as fh:
                    reason = (fh.read().splitlines() + ['', ''])[1] or 'youtube bot check'
            except OSError:
                reason = 'youtube bot check'
            os.remove(os.path.join(DIR, f))
            for name, info in known.items():
                if info['port'] == port and state['exits'].get(name, {}).get('status') != 'benched':
                    bench(state, name, info, servers, reason)
        now = time.time()
        if now - state.get('full_at', 0) > FULL_HOURS * 3600:
            state['full_at'] = now
            for name, info in known.items():
                if state['exits'].get(name, {}).get('status') == 'benched':
                    continue   # benched exits are only retested once a week
                check(state, name, info, servers)
            ok = [k for k, v in state['exits'].items() if v.get('status') == 'ok']
            log(f'full check: {len(ok)} of {len(known)} exits pass YouTube: {", ".join(sorted(ok)) or "none"}')
            save(state)
        for name, info in known.items():
            e = state['exits'].get(name, {})
            if e.get('status') in ('benched', 'untested') and now - e.get('tested', 0) > RETEST_HOURS * 3600:
                check(state, name, info, servers)
        time.sleep(5)


if __name__ == '__main__':
    if len(sys.argv) > 1 and sys.argv[1] == 'status':
        st = load_state()
        for k, v in sorted(st['exits'].items()):
            print(k, v.get('status'), v.get('server', ''), v.get('why', ''))
        sys.exit(0)
    if len(sys.argv) > 2 and sys.argv[1] == 'swap':
        # Manual swap of benched exits, run by root. Re-read the state right before each swap so a change the
        # service made meanwhile is kept.
        servers = server_list()
        known = slots()
        for name in sys.argv[2:]:
            if name not in known:
                print('unknown exit', name)
                continue
            state = load_state()
            e = state['exits'].setdefault(name, {'port': known[name]['port']})
            if e.get('status') == 'ok':
                print(name, 'already passes, left as is')
                continue
            log(f'{name}: manual swap requested')
            ok = try_swap(state, name, known[name], servers)
            state['exits'][name]['tested'] = time.time()
            save(state)
            print(name, 'back in rotation' if ok else 'no tested replacement found', state['exits'][name].get('server', ''))
        sys.exit(0)
    main()
