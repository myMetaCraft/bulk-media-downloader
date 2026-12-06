"""Offline tests for country lookup, download stats, return visits, and the private /stats page."""
import io, json, os, tempfile, threading, time, unittest, urllib.error, urllib.request
from datetime import date, timedelta
from http.server import ThreadingHTTPServer
from pathlib import Path

ROOT = tempfile.mkdtemp(prefix='bmd-stats-')
os.environ['WORK_DIR'] = ROOT
os.environ['YTDLP_UPDATE'] = '0'
os.environ['MAX_LINKS'] = '3'
os.environ['LINKS_PER_HOUR'] = '50'
os.environ['LICENSE_DB_PATH'] = os.path.join(ROOT, 'licenses.sqlite')
os.environ['VISITORS_DB_PATH'] = os.path.join(ROOT, 'visitors.sqlite')
os.environ['GEO_DB_PATH'] = os.path.join(ROOT, 'missing.mmdb')
os.environ.pop('STATS_PASSWORD', None)
os.environ.pop('ADMIN_STATS_TOKEN', None)
os.environ.pop('TURNSTILE_SECRET', None)
os.environ.pop('PROXY_URL', None)

import geo  # noqa: E402
import meta  # noqa: E402
import stats  # noqa: E402
import visitors  # noqa: E402
import dashboard  # noqa: E402
import web  # noqa: E402
import engine  # noqa: E402
import extract  # noqa: E402


def fake_download(item, quality, folder, overrides=None):
    path = os.path.join(folder, 'clip.mp4')
    with open(path, 'wb') as fh:
        fh.write(b'video-bytes')
    item['files'] = [path]
    item['title'] = 'clip'


class GeoAndMetaTest(unittest.TestCase):
    def tearDown(self):
        geo.set_lookup_for_tests(None)

    def test_client_ip_prefers_forwarded_for_set_by_caddy(self):
        headers = {
            'X-Forwarded-For': '203.0.113.9',
            'CF-Connecting-IP': '198.51.100.10',
        }
        self.assertEqual(geo.client_ip(headers, '10.0.0.2'), '203.0.113.9')
        self.assertEqual(geo.client_ip({'CF-Connecting-IP': '198.51.100.10'}, '10.0.0.2'), '198.51.100.10')
        self.assertEqual(geo.client_ip({}, '192.0.2.1'), '192.0.2.1')
        self.assertEqual(geo.client_ip({'X-Forwarded-For': 'not-an-ip'}, '192.0.2.1'), '192.0.2.1')

    def test_country_lookup_and_cloudflare_fallback(self):
        geo.set_lookup_for_tests({'203.0.113.9': 'SK'})
        self.assertEqual(geo.country_for_ip('203.0.113.9'), 'SK')
        self.assertEqual(geo.country_for_ip('203.0.113.10'), '')
        headers = {'X-Forwarded-For': '203.0.113.9', 'CF-IPCountry': 'US'}
        self.assertEqual(geo.country_for_request(headers), 'SK')
        headers = {'X-Forwarded-For': '203.0.113.10', 'CF-IPCountry': 'US'}
        self.assertEqual(geo.country_for_request(headers), 'US')
        self.assertEqual(geo.normalize_country('xx'), '')
        self.assertEqual(geo.normalize_country('T1'), '')
        self.assertEqual(geo.normalize_country('sk'), 'SK')

    def test_browser_lang_kind_and_fail_reason(self):
        self.assertEqual(meta.browser_lang('sk-SK,sk;q=0.9,en;q=0.8'), 'sk')
        self.assertEqual(meta.browser_lang(''), '?')
        self.assertEqual(meta.browser_lang('*'), '?')
        self.assertEqual(meta.item_kind({'quality': 'audio'}, {}), 'mp3')
        self.assertEqual(meta.item_kind({}, {'assets': [{'name': 'a.jpg'}]}), 'photo')
        self.assertEqual(meta.item_kind({}, {'assets': [{'name': 'a.mp4'}]}), 'video')
        self.assertEqual(meta.fail_reason('This video is longer than 10 minutes. The free limit on this website is 10 minutes.'), 'too_long')
        self.assertEqual(meta.fail_reason('This post is private or needs a login.'), 'private')
        self.assertEqual(meta.fail_reason('This TikTok video came back only with the TikTok watermark'), 'watermark')

    def test_update_db_is_not_called_on_import_and_needs_no_network_for_lookup(self):
        self.assertEqual(geo.country_for_ip('8.8.8.8'), '')  # no database in tests


class VisitorsAndStatsTest(unittest.TestCase):
    def setUp(self):
        self.folder = tempfile.mkdtemp()
        self.db = os.path.join(self.folder, 'v.sqlite')
        os.environ['VISITORS_DB_PATH'] = self.db

    def test_new_versus_returning_and_d1(self):
        first = date(2026, 11, 1)
        visitors.remember('a' * 32, when=first, path=self.db)
        visitors.remember('a' * 32, when=first + timedelta(days=1), path=self.db)
        visitors.remember('b' * 32, when=first + timedelta(days=2), path=self.db)
        ret = visitors.returns(path=self.db, today=first + timedelta(days=10),
                               start='2026-11-01', end='2026-11-10')
        self.assertEqual(ret['new'], 2)
        self.assertEqual(ret['d1']['returned'], 1)
        self.assertEqual(ret['d1']['eligible'], 2)
        self.assertEqual(visitors.normalize_vid('nope'), '')
        self.assertEqual(visitors.normalize_vid('A' * 32), 'a' * 32)

    def test_stats_script_breaks_down_logs_and_weekly_text(self):
        now = int(time.time())
        log = Path(self.folder, 'api.log')
        events = [
            {'t': now - 60, 'e': 'job_created', 'country': 'SK', 'lang': 'sk', 'platforms': {'tiktok': 1}},
            {'t': now - 50, 'e': 'item_result', 'country': 'SK', 'lang': 'sk', 'platform': 'tiktok',
             'type': 'video', 'ok': True, 'duration': 90, 'bytes': 8_000_000, 'wait': 12,
             'proxy_bytes': 2_000_000, 'proxy': 'cheap'},
            {'t': now - 40, 'e': 'item_result', 'country': 'SK', 'lang': 'sk', 'platform': 'youtube',
             'type': 'video', 'ok': False, 'fail': 'too_long', 'duration': 800, 'bytes': 0, 'wait': 3,
             'proxy_bytes': 0, 'proxy': 'direct'},
            {'t': now - 30, 'e': 'job_result', 'country': 'SK', 'proxy': 'cheap', 'proxy_bytes': 2_000_000},
        ]
        log.write_text(''.join('evt ' + json.dumps(e) + '\n' for e in events))
        report = stats.summarize(self.folder, days=1, now=now)
        self.assertEqual(report['jobs'], 1)
        self.assertEqual(report['items_ok'], 1)
        self.assertEqual(report['items_fail'], 1)
        self.assertEqual(report['by_country']['SK'], 1)
        self.assertEqual(report['by_fail']['too_long'], 1)
        self.assertEqual(report['proxy_bytes_by_tier']['cheap'], 2_000_000)
        self.assertGreater(report['proxy_cost_total'], 0)
        self.assertEqual(report['returns']['unknown'], 1)
        self.assertEqual(report['returns']['new'], 0)
        text = stats.weekly(report)
        self.assertIn('Top countries: SK 1', text)
        self.assertIn('unknown 1', text)
        self.assertIn('D1', text)
        out = io.StringIO()
        import contextlib
        with contextlib.redirect_stdout(out):
            stats.main(['--log-dir', self.folder, '--days', '1', '--weekly'])
        self.assertIn('Download stats', out.getvalue())


    def test_jobs_without_vid_are_unknown_and_same_vid_is_one_person(self):
        now = int(time.time())
        log = Path(self.folder, 'api.log')
        vid = 'ab' * 16
        events = [
            {'t': now - 80, 'e': 'job_created', 'country': 'IN', 'lang': 'en', 'platforms': {'youtube': 1}},
            {'t': now - 70, 'e': 'job_created', 'country': 'SK', 'lang': 'sk', 'platforms': {'tiktok': 1},
             'vid': vid, 'first': date.today().isoformat(), 'returning': False},
            {'t': now - 60, 'e': 'job_created', 'country': 'SK', 'lang': 'sk', 'platforms': {'tiktok': 1},
             'vid': vid, 'first': date.today().isoformat(), 'returning': False},
        ]
        log.write_text(''.join('evt ' + json.dumps(e) + '\n' for e in events))
        visitors.remember(vid, when=now, path=self.db)
        report = stats.summarize(self.folder, days=1, now=now)
        self.assertEqual(report['jobs'], 3)
        self.assertEqual(report['returns']['unknown'], 1)
        self.assertEqual(report['returns']['new'], 1)
        self.assertEqual(report['returns']['returning'], 0)
        self.assertEqual(report['returns']['visitors'], 1)
        text = stats.render(report)
        self.assertIn('unknown 1', text)
        self.assertIn('new 1', text)

    def test_safe_deepcopy_copies_playlist_generators(self):
        import copy
        raw = {'_type': 'playlist', 'id': 'PLtest',
               'entries': (e for e in ({'id': 'a', 'title': 'one'}, {'id': 'b'}))}
        with self.assertRaises(TypeError):
            copy.deepcopy({'_type': 'playlist', 'entries': (x for x in [{'id': 'a'}])})
        saved = engine.safe_deepcopy(raw)
        self.assertEqual(saved['_type'], 'playlist')
        self.assertEqual([e['id'] for e in saved['entries']], ['a', 'b'])
        again = engine.safe_deepcopy(saved)
        self.assertEqual(len(again['entries']), 2)


class JobLogAndDashboardTest(unittest.TestCase):
    def setUp(self):
        extract.plan = lambda *a, **k: {'title': 'clip', 'delivery': 'server', 'assets': [], 'reason': 'test'}
        engine._download = fake_download
        web.SEEN.clear()
        web.JOBS.clear()
        geo.set_lookup_for_tests({'203.0.113.9': 'SK'})
        os.environ['VISITORS_DB_PATH'] = os.path.join(ROOT, 'visitors.sqlite')
        os.environ.pop('STATS_PASSWORD', None)
        self.httpd = ThreadingHTTPServer(('127.0.0.1', 0), web.H)
        self.port = self.httpd.server_address[1]
        threading.Thread(target=self.httpd.serve_forever, daemon=True).start()

    def tearDown(self):
        self.httpd.shutdown()
        geo.set_lookup_for_tests(None)
        os.environ.pop('STATS_PASSWORD', None)

    def url(self, path):
        return f'http://127.0.0.1:{self.port}{path}'

    def test_job_log_has_country_lang_and_no_raw_ip(self):
        buf = io.StringIO()
        import contextlib
        with contextlib.redirect_stdout(buf):
            req = urllib.request.Request(
                self.url('/api/jobs'),
                data=json.dumps({'text': 'https://www.tiktok.com/@a/video/1', 'format': 'mp4', 'quality': '720',
                                 'vid': 'ab' * 16}).encode(),
                headers={'Content-Type': 'application/json', 'Origin': 'https://bulkmediadownloader.com',
                         'X-Forwarded-For': '203.0.113.9', 'Accept-Language': 'sk-SK,en;q=0.8',
                         'User-Agent': 'Mozilla/5.0 TestBrowser/1.0', 'CF-IPCountry': 'US'})
            with urllib.request.urlopen(req, timeout=5) as resp:
                jid = json.loads(resp.read().decode())['id']
            job = web.JOBS[jid]
            web._run_item(job, job['items'][0], 'other')
            web._finish_if_done(job)
        out = buf.getvalue()
        self.assertIn('"e":"job_created"', out)
        self.assertIn('"country":"SK"', out)
        self.assertIn('"lang":"sk"', out)
        self.assertIn('"vid":"' + 'ab' * 16, out)
        self.assertIn('"returning":false', out)
        self.assertNotIn('203.0.113.9', out)
        self.assertNotIn('Mozilla/5.0', out)
        self.assertNotIn('TestBrowser', out)
        # Anonymous id is not logged next to an IP hash.
        created = [json.loads(line[4:]) for line in out.splitlines() if line.startswith('evt ') and '"job_created"' in line][0]
        self.assertNotIn('visitor', created)
        self.assertIn('"e":"item_result"', out)
        self.assertIn('"type":"video"', out)
        self.assertIn('"platform":"tiktok"', out)

    def test_job_without_vid_is_logged_unknown_not_an_ip_hash(self):
        buf = io.StringIO()
        import contextlib
        with contextlib.redirect_stdout(buf):
            req = urllib.request.Request(
                self.url('/api/jobs'),
                data=json.dumps({'text': 'https://www.tiktok.com/@a/video/1', 'format': 'mp4', 'quality': '720'}).encode(),
                headers={'Content-Type': 'application/json', 'Origin': 'https://bulkmediadownloader.com',
                         'X-Forwarded-For': '203.0.113.9', 'Accept-Language': 'sk-SK',
                         'User-Agent': 'Mozilla/5.0 TestBrowser/1.0'})
            with urllib.request.urlopen(req, timeout=5) as resp:
                resp.read()
        out = buf.getvalue()
        created = [json.loads(line[4:]) for line in out.splitlines() if line.startswith('evt ') and '"job_created"' in line][0]
        self.assertTrue(created.get('unknown'))
        self.assertNotIn('visitor', created)
        self.assertNotIn('vid', created)
        self.assertNotIn('203.0.113.9', out)

    def test_stats_page_is_off_without_password_and_protected_with_it(self):
        try:
            urllib.request.urlopen(self.url('/stats'), timeout=5)
            self.fail('expected 404')
        except urllib.error.HTTPError as e:
            self.assertEqual(e.code, 404)
        os.environ['STATS_PASSWORD'] = 'unit-test-only'
        with urllib.request.urlopen(self.url('/stats'), timeout=5) as resp:
            page = resp.read().decode()
            self.assertIn('noindex', page)
            self.assertIn('name="password"', page)
            self.assertNotIn('unit-test-only', page)
            self.assertIn('X-Robots-Tag', str(resp.headers) + 'X-Robots-Tag: ' + (resp.headers.get('X-Robots-Tag') or ''))
        self.assertEqual(resp.headers.get('X-Robots-Tag'), 'noindex, nofollow, noarchive')
        # Wrong password
        try:
            urllib.request.urlopen(urllib.request.Request(
                self.url('/stats/login'), data=b'password=nope', method='POST',
                headers={'Content-Type': 'application/x-www-form-urlencoded'}), timeout=5)
            self.fail('expected 401')
        except urllib.error.HTTPError as e:
            self.assertEqual(e.code, 401)
            self.assertNotIn(b'unit-test-only', e.read())
        # Right password sets a cookie and redirects.
        class CatchRedirect(urllib.request.HTTPRedirectHandler):
            def redirect_request(self, req, fp, code, msg, headers, newurl):
                raise urllib.error.HTTPError(req.full_url, code, msg, headers, fp)
        opener = urllib.request.build_opener(CatchRedirect)
        try:
            opener.open(urllib.request.Request(
                self.url('/stats/login'), data=b'password=unit-test-only', method='POST',
                headers={'Content-Type': 'application/x-www-form-urlencoded'}), timeout=5)
            self.fail('expected 303')
        except urllib.error.HTTPError as e:
            self.assertEqual(e.code, 303)
            self.assertEqual(e.headers.get('Location'), '/stats')
            cookie = e.headers.get('Set-Cookie') or ''
            self.assertIn('bmd_stats=', cookie)
            self.assertIn('HttpOnly', cookie)
            self.assertIn('Path=/stats', cookie)
            self.assertNotIn('unit-test-only', cookie)
            req = urllib.request.Request(self.url('/stats'), headers={'Cookie': cookie.split(';', 1)[0]})
            with urllib.request.urlopen(req, timeout=5) as resp:
                dash = resp.read().decode()
            self.assertIn('Download stats', dash)
            self.assertIn('noindex', dash)
            self.assertNotIn('unit-test-only', dash)
            data_req = urllib.request.Request(self.url('/stats/data?days=7'), headers={'Cookie': cookie.split(';', 1)[0]})
            with urllib.request.urlopen(data_req, timeout=5) as resp:
                payload = json.loads(resp.read().decode())
            self.assertIn('by_country', payload)
            self.assertIn('returns', payload)
        finally:
            os.environ.pop('STATS_PASSWORD', None)

    def test_privacy_policy_mentions_country_logs_and_return_visits(self):
        site = os.path.join(os.path.dirname(__file__), '..', 'site', 'privacy', 'index.html')
        text = Path(site).read_text(encoding='utf-8')
        self.assertIn('DB-IP', text)
        self.assertIn('two-letter country code', text)
        self.assertIn('14 days', text)
        self.assertIn('local storage', text.lower())
        self.assertNotIn('User-Agent', text)
        # A sample downloader page sends the anonymous id.
        home = Path(os.path.join(os.path.dirname(__file__), '..', 'site', 'index.html')).read_text(encoding='utf-8')
        self.assertIn('bmd_vid', home)
        self.assertIn('vid: visitorId()', home)


if __name__ == '__main__':
    unittest.main()
