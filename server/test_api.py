"""Offline checks for the web API: limits, a mixed batch, and the ZIP failure report.

Run from anywhere:
    python server/test_api.py
No network and no yt-dlp download. The real download check is separate.
"""
import base64, hashlib, hmac, io, json, os, shutil, tempfile, threading, time, unittest, zipfile
from http.server import ThreadingHTTPServer

ROOT = tempfile.mkdtemp(prefix='bmd-test-')
os.environ['WORK_DIR'] = ROOT
os.environ['YTDLP_UPDATE'] = '0'
os.environ['MAX_LINKS'] = '3'
os.environ['LINKS_PER_HOUR'] = '5'
os.environ['MAX_JOB_BYTES'] = '100000'
os.environ['MAX_QUALITY'] = '720'
os.environ['KEEP_SECONDS'] = '3600'
os.environ.pop('TURNSTILE_SECRET', None)
os.environ.pop('PROXY_URL', None)
os.environ.pop('BUCKET', None)
os.environ['LICENSE_DB_PATH'] = os.path.join(ROOT, 'licenses.sqlite')
os.environ['FASTSPRING_WEBHOOK_SECRET'] = 'test-webhook-secret'
os.environ['FASTSPRING_PRODUCT_MONTHLY'] = 'premium-monthly'
os.environ['FASTSPRING_PRODUCT_YEARLY'] = 'premium-yearly'

import engine  # noqa: E402
import extract  # noqa: E402
import extractcache  # noqa: E402
import photos  # noqa: E402
import fastspring  # noqa: E402
import proxycount  # noqa: E402
import web  # noqa: E402

ORIG_IMAGES = photos.download_images
ORIG_PLAN = extract.plan


def server_plan(url, quality, photos_too, proxy=None, cookies=None, match_filter=None):
    return {'title': 'clip', 'delivery': 'server', 'assets': [], 'reason': 'test'}


def fake_download(item, quality, folder, overrides=None):
    if 'bad.example' in item['url']:
        raise RuntimeError('Unsupported URL: ' + item['url'])
    if 'huge.example' in item['url']:
        path = os.path.join(folder, 'huge.mp4')
        with open(path, 'wb') as f:
            f.write(b'x' * 200_000)
        item['files'] = [path]
        item['title'] = 'huge'
        return
    path = os.path.join(folder, 'clip.mp4')
    with open(path, 'wb') as f:
        f.write(b'video-bytes')
    item['files'] = [path]
    item['title'] = 'clip'
    item['percent'] = 40


class ApiTest(unittest.TestCase):
    def setUp(self):
        engine._download = fake_download
        extract.plan = server_plan
        photos.download_images = ORIG_IMAGES
        web.SEEN.clear()
        web.JOBS.clear()
        for kind in ('instagram', 'other'):
            for level in ('premium', 'free'):
                web.QUEUE[kind][level].clear()

    def test_quality_is_capped_at_720(self):
        self.assertEqual(web.resolve_request({'quality': 'best'}), ('720', False))
        self.assertEqual(web.resolve_request({'quality': '1080'}), ('720', False))
        self.assertEqual(web.resolve_request({'format': 'mp4', 'quality': '480'}), ('480', False))
        self.assertEqual(web.resolve_request({'format': 'auto', 'quality': '1080'}), ('720', True))
        self.assertEqual(web.resolve_request({'format': 'mp3', 'quality': '720'}), ('audio', False))
        self.assertEqual(web.resolve_request({'quality': 'audio'}), ('audio', False))
        with open(web.__file__, encoding='utf-8') as fh:
            self.assertIn("_int_env('MAX_LINKS', 33)", fh.read())

    def test_auto_saves_a_picture_when_there_is_no_video(self):
        def images(url, folder, proxy=None, cookies=None, limit=40):
            path = os.path.join(folder, '01.jpg')
            with open(path, 'wb') as f:
                f.write(b'\xff\xd8' + b'x' * 80)
            return [path]

        def no_video(item, quality, folder, overrides=None):
            raise RuntimeError('No video formats found')

        photos.download_images = images
        engine._download = no_video
        jid = web.new_job('https://photo.example/carousel', '720', '203.0.113.4', photos=True)
        job = web.JOBS[jid]
        web._run_item(job, job['items'][0], 'other')
        self.assertEqual(job['items'][0]['state'], 'done')
        self.assertTrue(job['items'][0]['files'][0].endswith('.jpg'))

    def test_video_mode_does_not_ask_for_pictures(self):
        calls = []
        photos.download_images = lambda *a, **k: calls.append(1)
        jid = web.new_job('https://good.example/clip', '720', '203.0.113.3')
        job = web.JOBS[jid]
        web._run_item(job, job['items'][0], 'other')
        self.assertEqual(calls, [])
        self.assertEqual(job['items'][0]['state'], 'done')

    def test_premium_allows_a_larger_batch_than_free(self):
        text = '\n'.join(f'https://good.example/p{i}' for i in range(4))
        with self.assertRaises(ValueError):
            web.new_job(text, '720', '203.0.113.20', tier='free')
        jid = web.new_job(text, '1080', '203.0.113.21', tier='premium')
        self.assertEqual(web.JOBS[jid]['tier'], 'premium')
        self.assertEqual(web.JOBS[jid]['limits']['max_quality'], 1080)
        self.assertTrue(web.JOBS[jid]['limits']['ads'])
        self.assertTrue(web.JOBS[jid]['limits']['fewer_ads'])

    def test_unknown_license_is_free(self):
        self.assertEqual(web.LICENSES.lookup(''), 'free')
        self.assertEqual(web.LICENSES.lookup('not-a-real-token'), 'free')

    def test_cache_respects_signed_url_expiry(self):
        soon = int(time.time()) + 80
        plan = {'assets': [{'upstream': f'https://cdn.example/a.mp4?expire={soon}'}]}
        ttl = extractcache.ttl_for(plan, 600)
        self.assertLess(ttl, 80)
        self.assertGreater(ttl, 15)
        later = int(time.time()) + 5000
        long_plan = {'assets': [{'upstream': f'https://cdn.example/a.mp4?expire={later}'}]}
        self.assertEqual(extractcache.ttl_for(long_plan, 600), 600)
        cache = extractcache.ExtractCache()
        key = extractcache.cache_key('https://cdn.example/a', '720', True, 600)
        cache.put(key, {'delivery': 'direct'}, 0)
        self.assertIsNone(cache.get(key))
        cache.put(key, {'delivery': 'direct'}, 30)
        self.assertEqual(cache.get(key)['delivery'], 'direct')

    def test_counting_proxy_measures_a_forwarded_request(self):
        import socket
        upstream = socket.socket()
        upstream.bind(('127.0.0.1', 0))
        upstream.listen(1)
        port = upstream.getsockname()[1]

        def serve():
            client, _ = upstream.accept()
            client.recv(65536)
            client.sendall(b'HTTP/1.1 200 OK\r\nContent-Length: 2\r\n\r\nok')
            client.close()

        threading.Thread(target=serve, daemon=True).start()
        local, counter = proxycount.start(f'http://127.0.0.1:{port}', 'cheap')
        host, local_port = local.rsplit(':', 1)
        sock = socket.create_connection((host.replace('http://', ''), int(local_port)), timeout=5)
        sock.sendall(b'GET http://example.test/ HTTP/1.1\r\nHost: example.test\r\n\r\n')
        data = sock.recv(1024)
        sock.close()
        self.assertIn(b'200', data)
        self.assertGreater(counter.snapshot()['out'], 0)
        self.assertGreater(counter.snapshot()['in'], 0)

    def test_direct_when_the_browser_may_read_the_file(self):
        self.assertEqual(extract.classify(True, False, False), 'direct')
        self.assertEqual(extract.classify(False, False, False), 'tunnel')
        self.assertEqual(extract.classify(True, True, False), 'server')
        self.assertEqual(extract.classify(True, False, True), 'tunnel')

    def test_a_failed_direct_fetch_becomes_a_tunnel(self):
        jid = web.new_job('https://cdn.example/a.jpg', '720', '203.0.113.11', photos=True)
        job = web.JOBS[jid]
        it = job['items'][0]
        it['assets'] = [{'name': 'a.jpg', 'upstream': 'https://cdn.example/a.jpg', 'delivery': 'direct', 'size': 10}]
        it['delivery'] = 'direct'
        web._publish_assets(job, it)
        self.assertTrue(it['links'][0]['url'].startswith('https://cdn.example/'))
        web.promote_to_tunnel(job, 0, 0)
        self.assertEqual(it['delivery'], 'tunnel')
        self.assertTrue(it['links'][0]['url'].startswith('/tunnel/'))

    def test_youtube_is_not_treated_as_a_photo_site(self):
        self.assertFalse(photos.supports_images('https://www.youtube.com/watch?v=jNQXAC9IVRw'))
        self.assertFalse(photos.supports_images('https://vimeo.com/76979871'))
        self.assertTrue(photos.supports_images('https://www.instagram.com/p/abc/'))
        self.assertTrue(photos.supports_images('https://www.reddit.com/r/pics/comments/abc/title/'))
        self.assertTrue(photos.supports_images('https://www.pinterest.com/pin/12345/'))

    def test_batch_keeps_going_and_zip_lists_failures(self):
        text = 'https://good.example/a\nhttps://bad.example/nope\nhttps://good.example/b'
        jid = web.new_job(text, '720', '203.0.113.5')
        job = web.JOBS[jid]
        for it in job['items']:
            web._run_item(job, it, 'other')
        web._finish_if_done(job)
        states = [it['state'] for it in job['items']]
        self.assertEqual(states, ['done', 'error', 'done'])
        self.assertTrue(job['items'][1]['error'])
        self.assertTrue(job['done'] is True)
        self.assertTrue(job['zip'])
        with zipfile.ZipFile(job['_zip_path']) as z:
            names = z.namelist()
            self.assertIn('failures.txt', names)
            report = z.read('failures.txt').decode()
            self.assertIn('https://bad.example/nope', report)
            self.assertEqual(sum(1 for n in names if n.endswith('.mp4')), 2)

    def test_too_many_links_and_rate_limit(self):
        four = '\n'.join(f'https://good.example/{i}' for i in range(4))
        with self.assertRaises(ValueError):
            web.new_job(four, '720', '203.0.113.9')
        web.new_job('https://good.example/one\nhttps://good.example/two', '360', '203.0.113.8')
        web.new_job('https://good.example/three\nhttps://good.example/four', '360', '203.0.113.8')
        with self.assertRaises(PermissionError):
            web.new_job('https://good.example/five\nhttps://good.example/six', '360', '203.0.113.8')

    def test_size_limit_does_not_fail_the_whole_batch(self):
        jid = web.new_job('https://huge.example/a\nhttps://good.example/b', '720', '203.0.113.7')
        job = web.JOBS[jid]
        for it in job['items']:
            web._run_item(job, it, 'other')
        self.assertEqual(job['items'][0]['state'], 'error')
        self.assertIn('size', job['items'][0]['error'])
        self.assertEqual(job['items'][1]['state'], 'done')

    def test_cors_allows_the_public_site_and_local_dev(self):
        self.assertTrue(web._origin_allowed('https://bulkmediadownloader.com'))
        self.assertTrue(web._origin_allowed('https://www.bulkmediadownloader.com'))
        self.assertTrue(web._origin_allowed('http://localhost:8765'))
        self.assertFalse(web._origin_allowed('https://evil.example'))

    def test_health_and_job_over_http(self):
        engine._download = fake_download
        httpd = ThreadingHTTPServer(('127.0.0.1', 0), web.H)
        port = httpd.server_address[1]
        threading.Thread(target=httpd.serve_forever, daemon=True).start()
        try:
            import urllib.request
            with urllib.request.urlopen(f'http://127.0.0.1:{port}/healthz') as r:
                body = json.loads(r.read().decode())
            self.assertTrue(body['ok'])
            self.assertIn('yt_dlp', body)
            self.assertIn('deno', body)
            self.assertNotIn('hours_left', body)
            req = urllib.request.Request(
                f'http://127.0.0.1:{port}/api/jobs',
                data=json.dumps({'text': 'https://good.example/z', 'format': 'mp4', 'quality': '1080'}).encode(),
                headers={'Content-Type': 'application/json', 'Origin': 'https://bulkmediadownloader.com'})
            with urllib.request.urlopen(req) as r:
                self.assertEqual(r.headers['Access-Control-Allow-Origin'], 'https://bulkmediadownloader.com')
                jid = json.loads(r.read().decode())['id']
            job = web.JOBS[jid]
            web._run_item(job, job['items'][0], 'other')
            web._finish_if_done(job)
            with urllib.request.urlopen(f'http://127.0.0.1:{port}/api/jobs/{jid}') as r:
                status = json.loads(r.read().decode())
            self.assertEqual(status['items'][0]['state'], 'done')
            self.assertTrue(status['done'])
            self.assertEqual(status['phase'], 'done')
            with urllib.request.urlopen(f'http://127.0.0.1:{port}/files/{jid}/zip') as r:
                blob = r.read()
            self.assertTrue(blob.startswith(b'PK'))
        finally:
            httpd.shutdown()

    def test_turnstile_rejects_when_secret_is_set(self):
        web.TURNSTILE_SECRET = 'test-secret'
        try:
            self.assertIsNotNone(web.verify_turnstile('', '127.0.0.1'))
            self.assertIsNotNone(web.verify_turnstile(None, '127.0.0.1'))
        finally:
            web.TURNSTILE_SECRET = ''


class FastSpringTest(unittest.TestCase):
    def setUp(self):
        httpd = ThreadingHTTPServer(('127.0.0.1', 0), web.H)
        self.port = httpd.server_address[1]
        self.httpd = httpd
        threading.Thread(target=httpd.serve_forever, daemon=True).start()

    def tearDown(self):
        self.httpd.shutdown()

    def _post(self, body, secret='test-webhook-secret', header=None):
        import urllib.error
        import urllib.request
        raw = json.dumps(body).encode()
        if header is None and secret is not None:
            header = base64.b64encode(hmac.new(secret.encode(), raw, hashlib.sha256).digest()).decode()
        req = urllib.request.Request(
            f'http://127.0.0.1:{self.port}/webhooks/fastspring', data=raw,
            headers={'Content-Type': 'application/json', 'X-FS-Signature': header or ''})
        try:
            with urllib.request.urlopen(req) as r:
                return r.status, json.loads(r.read().decode())
        except urllib.error.HTTPError as e:
            return e.code, json.loads(e.read().decode())

    def test_signature_rejects_a_tampered_body(self):
        raw = b'{"events":[]}'
        good = base64.b64encode(hmac.new(b'test-webhook-secret', raw, hashlib.sha256).digest()).decode()
        self.assertTrue(fastspring.signature_ok(raw, good, 'test-webhook-secret'))
        self.assertFalse(fastspring.signature_ok(raw + b' ', good, 'test-webhook-secret'))
        self.assertFalse(fastspring.signature_ok(raw, good, 'other-secret'))
        code, body = self._post({'events': []}, header='not-a-signature')
        self.assertEqual(code, 401)
        self.assertIn('signature', body['error'].lower())

    def test_activation_and_cancel(self):
        code, body = self._post({'events': [{
            'id': 'evt-activate-1',
            'type': 'subscription.activated',
            'data': {
                'id': 'sub-1',
                'subscription': 'sub-1',
                'product': 'premium-monthly',
                'initialOrderId': 'order-1',
                'account': {'contact': {'email': 'Buyer@Example.com'}},
            },
        }]})
        self.assertEqual(code, 200)
        self.assertTrue(body['ok'])
        found = fastspring.lookup_order('order-1')
        self.assertEqual(found['status'], 'active')
        self.assertEqual(found['email'], 'buyer@example.com')
        self.assertEqual(web.LICENSES.lookup(found['key']), 'premium')
        code, _ = self._post({'events': [{
            'id': 'evt-activate-1',
            'type': 'subscription.activated',
            'data': {'id': 'sub-1', 'subscription': 'sub-1', 'product': 'premium-monthly',
                     'initialOrderId': 'order-1', 'account': {'contact': {'email': 'buyer@example.com'}}},
        }]})
        self.assertEqual(code, 200)
        self.assertEqual(fastspring.lookup_order('order-1')['key'], found['key'])
        code, _ = self._post({'events': [{
            'id': 'evt-order-1',
            'type': 'order.completed',
            'data': {
                'id': 'order-year',
                'reference': 'ref-year',
                'account': {'contact': {'email': 'year@example.com'}},
                'items': [{'product': 'premium-yearly', 'subscription': 'sub-year'}],
            },
        }]})
        self.assertEqual(code, 200)
        self.assertEqual(web.LICENSES.lookup(fastspring.lookup_order('ref-year')['key']), 'premium')
        code, _ = self._post({'events': [{
            'id': 'evt-other-product',
            'type': 'subscription.activated',
            'data': {'id': 'sub-other', 'subscription': 'sub-other', 'product': 'some-other-product',
                     'initialOrderId': 'order-other', 'account': {'contact': {'email': 'x@example.com'}}},
        }]})
        self.assertEqual(code, 200)
        self.assertIsNone(fastspring.lookup_order('order-other'))
        code, _ = self._post({'events': [{
            'id': 'evt-cancel-1',
            'type': 'subscription.deactivated',
            'data': {'id': 'sub-1', 'subscription': 'sub-1', 'product': 'premium-monthly'},
        }]})
        self.assertEqual(code, 200)
        self.assertEqual(fastspring.lookup_order('sub-1')['status'], 'revoked')
        self.assertEqual(web.LICENSES.lookup(found['key']), 'free')


if __name__ == '__main__':
    try:
        unittest.main()
    finally:
        shutil.rmtree(ROOT, ignore_errors=True)
