"""Offline checks for the web API: limits, a mixed batch, and the ZIP failure report.

Run from anywhere:
    python server/test_api.py
No network and no yt-dlp download. The real download check is separate.
"""
import base64, hashlib, hmac, io, json, os, re, stat, shutil, tempfile, threading, time, unittest, urllib.error, urllib.request, zipfile
from http.server import ThreadingHTTPServer

ROOT = tempfile.mkdtemp(prefix='bmd-test-')
os.environ['WORK_DIR'] = ROOT
os.environ['YTDLP_UPDATE'] = '0'
os.environ['EXIT_HEALTH_CHECK'] = '0'
os.environ['MAX_LINKS'] = '3'
os.environ['LINKS_PER_HOUR'] = '5'
os.environ['MAX_JOB_BYTES'] = '100000'
os.environ.pop('MAX_DURATION_SECONDS', None)
os.environ['MAX_QUALITY'] = '720'
os.environ['KEEP_SECONDS'] = '3600'
os.environ.pop('TURNSTILE_SECRET', None)
os.environ.pop('PROXY_URL', None)
os.environ.pop('BUCKET', None)
os.environ['LICENSE_DB_PATH'] = os.path.join(ROOT, 'licenses.sqlite')
os.environ['FASTSPRING_WEBHOOK_SECRET'] = 'test-webhook-secret'
os.environ['FASTSPRING_PRODUCT_MONTHLY'] = 'premium-monthly'
os.environ['FASTSPRING_PRODUCT_YEARLY'] = 'premium-yearly'
os.environ['STRIPE_WEBHOOK_SECRET'] = 'whsec_test'
os.environ['PAYMENT_PROVIDER'] = 'stripe'

import engine  # noqa: E402
import extract  # noqa: E402
import extractcache  # noqa: E402
import hikerapi  # noqa: E402
import photos  # noqa: E402
import fastspring  # noqa: E402
import tiers  # noqa: E402
import auth  # noqa: E402
import mailer  # noqa: E402
import stripepay  # noqa: E402
import proxycount  # noqa: E402
import ipv6pool  # noqa: E402
import proton  # noqa: E402
import warp  # noqa: E402
import web  # noqa: E402

ORIG_IMAGES = photos.download_images
ORIG_PLAN = extract.plan


def server_plan(url, quality, photos_too, proxy=None, cookies=None, match_filter=None, **_kw):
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
        web.CACHE._items.clear()
        web.DIRECT_REFUSED.clear()
        for kind in ('instagram', 'other'):
            for level in ('premium', 'free'):
                web.QUEUE[kind][level].clear()
        self._open_media = web._open_media
        self._cheap = web.CHEAP_LOCAL
        self._res = web.RES_LOCAL
        self._counters = dict(web.COUNTERS)

    def tearDown(self):
        web._open_media = self._open_media
        web.CHEAP_LOCAL = self._cheap
        web.RES_LOCAL = self._res
        web.COUNTERS.clear()
        web.COUNTERS.update(self._counters)

    def test_the_site_does_not_offer_an_app(self):
        site = os.path.join(os.path.dirname(__file__), '..', 'site')
        banned = (
            r'windows app', r'desktop app', r'desktop program', r'mobile app',
            r'setup\.exe', r'(?<![a-z])\.exe\b', r'microsoft store',
            r'download for windows', r'free for windows', r'softwareapplication',
            r'\binstaller\b', r'get the free windows',
        )
        hits = []
        for dirpath, _, files in os.walk(site):
            for name in files:
                if not name.endswith(('.html', '.xml')):
                    continue
                path = os.path.join(dirpath, name)
                with open(path, encoding='utf-8') as handle:
                    text = handle.read().lower()
                for phrase in banned:
                    if re.search(phrase, text):
                        hits.append(f'{os.path.relpath(path, site)}: {phrase}')
        self.assertEqual(hits, [])

    def test_ads_stay_off_pricing_account_and_legal_pages(self):
        site = os.path.join(os.path.dirname(__file__), '..', 'site')
        quiet = (
            'pricing/index.html', 'login/index.html', 'account/index.html',
            'privacy/index.html', 'terms/index.html', 'refund/index.html',
            'thanks/index.html', '404.html',
        )
        for rel in quiet:
            with open(os.path.join(site, rel), encoding='utf-8') as handle:
                text = handle.read()
            self.assertNotIn('accountut.com', text, rel)
            self.assertNotIn('bellnewyork.org', text, rel)
            self.assertNotIn('data-ad="', text, rel)
            self.assertNotIn('/ads.js', text, rel)
        with open(os.path.join(site, 'index.html'), encoding='utf-8') as handle:
            home = handle.read()
        self.assertNotIn('<script src="/ads.js"', home)
        self.assertNotIn('class="ad-slot"', home)
        self.assertNotIn('class="ad-placeholder"', home)
        self.assertNotIn('data-ad="banner-leader"', home)
        self.assertNotIn('accountut.com', home)
        self.assertNotIn('bellnewyork.org', home)
        self.assertNotIn('bmdMaybePopunder', home)
        self.assertNotIn('bmdShowInterstitial', home)
        self.assertNotIn('ad-interstitial', home)
        self.assertNotIn('location.href = pendingZip', home)
        with open(os.path.join(site, 'ads.js'), encoding='utf-8') as handle:
            script = handle.read()
        self.assertIn('BMD_ADS_ENABLED', script)
        self.assertNotIn('accountut.com', script)
        self.assertNotIn('popunder', script.lower())
        self.assertNotIn('allow-popups', script)
        self.assertNotIn('allow-top-navigation', script)
        self.assertNotIn('https://bellnewyork.org/21/006e9b72e5c8a4a88b8392b06ab89f00', script)
        self.assertNotIn('banner-native', script)
        # Banner URLs stay in the file so ads can be turned back on without a rewrite.
        self.assertIn('https://bellnewyork.org/22/f4491afeec6ac93aa2b253fecfc5afa0', script)
        self.assertIn('https://bellnewyork.org/22/45a65db613211852d937882bdc335cce', script)
        self.assertIn('sandbox", "allow-scripts"', script)
        with open(os.path.join(site, 'config.js'), encoding='utf-8') as handle:
            config = handle.read()
        self.assertIn('BMD_ADS_ENABLED = false', config)

    def test_pages_load_analytics_only_after_consent(self):
        site = os.path.join(os.path.dirname(__file__), '..', 'site')
        for rel in ('index.html', 'privacy/index.html', '404.html', 'faq/index.html'):
            with open(os.path.join(site, rel), encoding='utf-8') as handle:
                text = handle.read()
            head, body = text.split('</head>', 1)
            self.assertNotIn('googletagmanager.com/gtag/js', head, rel)
            self.assertNotIn("gtag('config'", head, rel)
            self.assertNotIn('G-F0VVLE71P2', head, rel)
            default_at = head.find("analytics_storage: 'denied'")
            self.assertGreater(default_at, -1, rel)
            for key in ('ad_storage', 'ad_user_data', 'ad_personalization'):
                self.assertIn(f"{key}: 'denied'", head, rel)
            self.assertIn('G-F0VVLE71P2', body, rel)
            self.assertIn("gtag('config'", body, rel)
            self.assertIn('id="cookie-settings"', text, rel)
            self.assertIn('id="consent-yes"', text, rel)
            self.assertIn('id="consent-no"', text, rel)
        with open(os.path.join(site, 'privacy', 'index.html'), encoding='utf-8') as handle:
            privacy = handle.read()
        self.assertNotIn('no analytics cookies', privacy)
        self.assertIn('Google Analytics 4', privacy)
        self.assertIn('Cookie settings', privacy)
        self.assertIn('withdraw', privacy.lower())
        with open(os.path.join(site, 'index.html'), encoding='utf-8') as handle:
            home = handle.read()
        for name in ('link_submitted', 'download_success', 'download_error', 'limit_hit', 'bmdTrack'):
            self.assertIn(name, home)
        self.assertIn("indexOf('http')", home)
        self.assertIn("indexOf('@')", home)
        self.assertNotIn('gtag(\'event\', name, params)', home)
        self.assertFalse(os.path.exists(os.path.join(site, 'checkout.js')))
        self.assertNotIn('checkout.js', home)

    def test_paste_click_reads_the_clipboard_without_an_overlay(self):
        site = os.path.join(os.path.dirname(__file__), '..', 'site')
        with open(os.path.join(site, 'index.html'), encoding='utf-8') as handle:
            home = handle.read()
        start = home.find("paste.addEventListener('click'")
        end = home.find("remove.addEventListener", start)
        chunk = home[start:end]
        self.assertIn('readText()', chunk)
        self.assertNotIn('bmdShowInterstitial', chunk)
        then = chunk.split('.then(function (text)', 1)[1].split('}).catch', 1)[0]
        self.assertIn('input.value', then)
        add = home[home.find("$('add-link').onclick"):home.find("$('go').onclick")]
        self.assertNotIn('bmdShowInterstitial', add)
        self.assertNotIn('bmdMaybePopunder', home)

    def test_robots_llms_sitemap_and_prices(self):
        site = os.path.join(os.path.dirname(__file__), '..', 'site')
        robots = open(os.path.join(site, 'robots.txt'), encoding='utf-8').read()
        for bot in ('GPTBot', 'OAI-SearchBot', 'ChatGPT-User', 'PerplexityBot', 'ClaudeBot',
                    'Claude-Web', 'anthropic-ai', 'Google-Extended', 'Applebot-Extended', 'Bingbot', 'CCBot'):
            self.assertIn(f'User-agent: {bot}', robots)
            self.assertIn('Allow: /', robots)
        self.assertIn('Sitemap: https://bulkmediadownloader.com/sitemap.xml', robots)
        llms = open(os.path.join(site, 'llms.txt'), encoding='utf-8').read()
        self.assertIn('# Bulk Media Downloader', llms)
        for word in ('$28', '$120', 'Premium', '500 links', 'pricing'):
            self.assertNotIn(word, llms)
        for name in ('YouTube', 'Instagram', 'TikTok', 'Facebook', 'Pinterest', 'Reddit', 'Vimeo', 'Dailymotion', 'Wikimedia', 'Imgur', 'Flickr'):
            self.assertIn(name, llms)
        self.assertTrue(os.path.isfile(os.path.join(site, 'llms-full.txt')))
        index = open(os.path.join(site, 'sitemap.xml'), encoding='utf-8').read()
        self.assertIn('<sitemapindex', index)
        self.assertIn('https://bulkmediadownloader.com/sitemap-en.xml', index)
        sitemap = open(os.path.join(site, 'sitemap-en.xml'), encoding='utf-8').read()
        for path in ('/faq/', '/how-to/tiktok/', '/how-to/instagram/', '/how-to/youtube/', '/limits/'):
            self.assertIn('https://bulkmediadownloader.com' + path, sitemap)
        for path in ('/pricing/', '/thanks/', '/login/', '/account/', '/refund/'):
            self.assertNotIn('https://bulkmediadownloader.com' + path + '<', sitemap)
        retired = open(os.path.join(site, 'pricing', 'index.html'), encoding='utf-8').read()
        self.assertIn('noindex', retired)
        self.assertIn('http-equiv="refresh"', retired)
        self.assertNotIn('Premium', retired)
        home = open(os.path.join(site, 'index.html'), encoding='utf-8').read()
        raw = home.split('<script type="application/ld+json">', 1)[1].split('</script>', 1)[0]
        graph = json.loads(raw)[0]['@graph']
        types = {node.get('@type') for node in graph}
        self.assertIn('Organization', types)
        self.assertIn('WebSite', types)
        self.assertIn('WebApplication', types)
        self.assertNotIn('SoftwareApplication', types)
        offers = next(node['offers'] for node in graph if node.get('@type') == 'WebApplication')
        prices = {offer['name']: offer['price'] for offer in offers}
        self.assertEqual(prices['Free'], '0')
        self.assertEqual(list(prices), ['Free'])
        faq = open(os.path.join(site, 'faq', 'index.html'), encoding='utf-8').read()
        faq_graph = json.loads(faq.split('<script type="application/ld+json">', 1)[1].split('</script>', 1)[0])[0]['@graph']
        self.assertIn('FAQPage', {node.get('@type') for node in faq_graph})
        self.assertNotIn('/ads.js', faq)
        howto = open(os.path.join(site, 'how-to', 'tiktok', 'index.html'), encoding='utf-8').read()
        howto_graph = json.loads(howto.split('<script type="application/ld+json">', 1)[1].split('</script>', 1)[0])[0]['@graph']
        self.assertIn('HowTo', {node.get('@type') for node in howto_graph})
        self.assertIn('rel="canonical" href="https://bulkmediadownloader.com/how-to/tiktok/"', howto)
        self.assertIn('property="og:title"', howto)
        self.assertIn('name="twitter:description"', howto)
        self.assertIn('href="/"', howto)
        self.assertNotIn('/ads.js', howto)

    def test_adsense_verification_without_ad_units(self):
        site = os.path.join(os.path.dirname(__file__), '..', 'site')
        ads = open(os.path.join(site, 'ads.txt'), encoding='utf-8').read()
        self.assertEqual(ads, 'google.com, pub-3268132968970296, DIRECT, f08c47fec0942fa0\n')
        meta = '<meta name="google-adsense-account" content="ca-pub-3268132968970296">'
        pages = []
        for dirpath, _, files in os.walk(site):
            for name in files:
                if name.endswith('.html'):
                    pages.append(os.path.join(dirpath, name))
        self.assertGreater(len(pages), 100)
        for path in pages:
            with open(path, encoding='utf-8') as handle:
                text = handle.read()
            self.assertIn(meta, text, os.path.relpath(path, site))
            self.assertNotIn('pagead2.googlesyndication.com', text, os.path.relpath(path, site))
            self.assertNotIn('adsbygoogle', text, os.path.relpath(path, site))
        for name in ('sitemap.xml', 'sitemap-en.xml', 'sitemap-hi.xml'):
            sitemap = open(os.path.join(site, name), encoding='utf-8').read()
            self.assertNotIn('/ads.txt', sitemap, name)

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
        self.assertEqual(extract.classify(False, False, False, True), 'link')
        self.assertEqual(extract.classify(True, False, False, True), 'direct')

    def test_free_youtube_stays_at_720p_and_other_sites_do_not(self):
        item = {'url': 'https://www.youtube.com/watch?v=jNQXAC9IVRw', 'platform': 'youtube',
                'title': '', 'error': '', 'percent': 0, 'files': []}
        opts = engine._options('720', '/tmp', item, [], engine._Log(item))
        self.assertEqual(opts['extractor_args']['youtube']['player_client'], ['default'])
        self.assertIn('height<=720', opts['format'])
        self.assertIn('[aspect_ratio<1][width<=720]', opts['format'])
        self.assertEqual(opts['format_sort'][0], 'res:720')
        self.assertIn('vcodec:h264:vp9', opts['format_sort'])
        self.assertNotIn('height<=1080', opts['format'])
        hd = engine._options('1080', '/tmp', item, [], engine._Log(item))
        self.assertIn('height<=1080', hd['format'])
        self.assertIn('[aspect_ratio<1][width<=1080]', hd['format'])
        self.assertIn('bv*', hd['format'])
        audio = engine._options('audio', '/tmp', item, [], engine._Log(item))
        self.assertEqual(audio['format'], 'ba[ext=m4a]/ba')   # YouTube MP3: the audio stream only, never the video
        self.assertEqual(web.quality_for({'quality': '1080', 'tier': 'free'}, item), '720')
        self.assertEqual(web.quality_for({'quality': '480', 'tier': 'free'}, item), '480')
        self.assertEqual(web.quality_for({'quality': 'audio', 'tier': 'free'}, item), 'audio')
        self.assertEqual(web.quality_for({'quality': '1080', 'tier': 'premium'}, item), '1080')
        limits = {'max_duration': 600}
        long_video = {'duration': 601, 'bytes': 1000}
        self.assertIn('longer than', web.youtube_free_refusal({'quality': '720', 'tier': 'free'}, item, long_video, limits))
        huge = {'duration': 30, 'bytes': 3_000_000_001}
        big_ok = {'duration': 30, 'bytes': 500 * 1024 * 1024}   # over the old 300 MB cap, under 3 GB
        self.assertIsNone(web.youtube_free_refusal({'quality': '720', 'tier': 'free'}, item, big_ok, limits))
        self.assertEqual(web.MAX_FILE_BYTES, 3_000_000_000)
        self.assertIn('larger than', web.youtube_free_refusal({'quality': '720', 'tier': 'free'}, item, huge, limits))
        self.assertIsNone(web.youtube_free_refusal({'quality': '720', 'tier': 'premium'}, item, huge, limits))
        self.assertIsNone(web.youtube_free_refusal({'quality': 'audio', 'tier': 'free'}, item, huge, limits))
        self.assertIsNone(web.youtube_free_refusal({'quality': '720', 'tier': 'free'}, item, {'duration': 30, 'bytes': 1000}, limits))
        other = dict(item, platform='tiktok', url='https://www.tiktok.com/@name/video/1')
        self.assertEqual(web.quality_for({'quality': '1080', 'tier': 'free'}, other), '1080')
        self.assertIsNone(web.youtube_free_refusal({'quality': '720', 'tier': 'free'}, other, huge, limits))
        facebook = dict(item, platform='facebook', url='https://www.facebook.com/watch/?v=1')
        self.assertTrue(engine._options('720', '/tmp', facebook, [], engine._Log(facebook))['format'].startswith('hd/sd'))
        self.assertIs(engine._options('720', '/tmp', other, [], engine._Log(other))['format'], engine.tiktok_format_selector)

    def test_a_cross_ip_file_is_a_redirect_and_cookies_wait_for_a_gated_reel(self):
        jid = web.new_job('https://www.facebook.com/watch/?v=1', '720', '203.0.113.81')
        job = web.JOBS[jid]
        it = job['items'][0]
        it['state'] = 'done'
        it['assets'] = [{
            'name': 'hd.mp4', 'upstream': 'https://video.xx.fbcdn.net/v/hd.mp4',
            'delivery': 'link', 'size': 10,
        }]
        it['delivery'] = 'link'
        web._publish_assets(job, it)
        self.assertTrue(it['links'][0]['url'].startswith('/go/'))
        web._finish_if_done(job)
        self.assertTrue(job['client_zip'])
        self.assertIsNone(job.get('zip_error'))

        calls = []
        real_choice = extract.video_choice
        real_access = extract.access

        def gated(url, quality, proxy=None, match_filter=None, cookies=None, **_kw):
            calls.append(cookies)
            if not cookies:
                raise RuntimeError('Instagram sent an empty media response')
            return 'reel', ['https://scontent.cdninstagram.com/v/reel.mp4'], False

        extract.video_choice = gated
        extract.access = lambda url, timeout=20: (True, True)
        try:
            with tempfile.NamedTemporaryFile() as cookies:
                first = ORIG_PLAN('https://www.instagram.com/reel/AbCdEfGhIjK/', '720', False, None, cookies.name, None)
                self.assertEqual(calls, [None, cookies.name])
                self.assertEqual(first['assets'][0]['upstream'], 'https://scontent.cdninstagram.com/v/reel.mp4')
                self.assertEqual(first['assets'][0]['delivery'], 'direct')
            calls.clear()

            def opened(url, quality, proxy=None, match_filter=None, cookies=None, **_kw):
                calls.append(cookies)
                return 'reel', ['https://scontent.cdninstagram.com/v/reel.mp4'], False

            extract.video_choice = opened
            extract.access = lambda url, timeout=20: (False, True)
            second = ORIG_PLAN('https://www.instagram.com/reel/public/', '720', False, None, '/tmp/does-not-exist-cookies', None)
            self.assertEqual(calls, [None])
            self.assertEqual(second['assets'][0]['delivery'], 'link')
        finally:
            extract.video_choice = real_choice
            extract.access = real_access

    def test_cookies_retry_when_anonymous_extract_returns_no_media(self):
        calls = []
        real_choice = extract.video_choice
        real_access = extract.access

        def empty_then_login(url, quality, proxy=None, match_filter=None, cookies=None, **_kw):
            calls.append(cookies)
            if not cookies:
                return 'Video by segmentzerostories', [], False
            return 'Video by segmentzerostories', ['https://scontent.cdninstagram.com/v/reel.mp4'], False

        extract.video_choice = empty_then_login
        extract.access = lambda url, timeout=20: (True, True)
        try:
            with tempfile.NamedTemporaryFile() as cookies:
                result = ORIG_PLAN('https://www.instagram.com/reel/DgVVKIItCu4/', '720', False, None, cookies.name, None)
                self.assertEqual(calls, [None, cookies.name])
                self.assertEqual(result['assets'][0]['upstream'], 'https://scontent.cdninstagram.com/v/reel.mp4')
                self.assertEqual(result['title'], 'Video by segmentzerostories')
            calls.clear()
            with self.assertRaisesRegex(RuntimeError, 'Nothing to download was found in this post'):
                ORIG_PLAN('https://www.instagram.com/reel/DgVVKIItCu4/', '720', False, None, None, None)
            self.assertEqual(calls, [None])
        finally:
            extract.video_choice = real_choice
            extract.access = real_access

    def test_an_instagram_mp4_with_unknown_codecs_is_a_video_not_a_still(self):
        reel = {'ext': 'mp4', 'url': 'https://scontent.cdninstagram.com/o1/v/reel.mp4',
                'vcodec': None, 'acodec': None, 'duration': None}
        self.assertFalse(extract._still(reel))
        self.assertTrue(extract._still({'ext': 'jpg', 'url': 'https://scontent.cdninstagram.com/p.jpg'}))
        self.assertTrue(extract._still({'vcodec': None, 'acodec': None}))

    def test_instagram_400_retries_anonymously_then_uses_cookies_then_the_proxy(self):
        bad = 'ERROR: [Instagram] DgXAKX0N26O: Video info extraction failed: HTTP Error 400: Bad Request'
        self.assertTrue(extract.bad_request(bad))
        self.assertFalse(extract.bad_request('HTTP Error 404: Not Found'))
        calls = []
        real_choice = extract.video_choice
        real_access = extract.access
        real_wait = extract.RETRY_400_SECONDS
        extract.RETRY_400_SECONDS = 0
        extract._cookies_paused_until = 0.0

        def flaky(url, quality, proxy=None, match_filter=None, cookies=None, **_kw):
            calls.append(cookies)
            if len(calls) == 1:
                raise RuntimeError(bad)
            return 'Video by czechcloud_kick', ['https://scontent.cdninstagram.com/v/reel.mp4'], False

        def always_bad(url, quality, proxy=None, match_filter=None, cookies=None, **_kw):
            calls.append(cookies)
            raise RuntimeError(bad)

        extract.access = lambda url, timeout=20: (True, True)
        try:
            with tempfile.NamedTemporaryFile() as cookies:
                extract.video_choice = flaky
                result = ORIG_PLAN('https://www.instagram.com/reel/DgXAKX0N26O/', '720', False, None, cookies.name, None)
                self.assertEqual(calls, [None, None])
                self.assertEqual(result['assets'][0]['upstream'], 'https://scontent.cdninstagram.com/v/reel.mp4')
                calls.clear()
                extract.video_choice = always_bad
                with self.assertRaisesRegex(RuntimeError, 'HTTP Error 400'):
                    ORIG_PLAN('https://www.instagram.com/reel/DgXAKX0N26O/', '720', False, None, cookies.name, None)
                self.assertEqual(calls, [None, None, cookies.name])
        finally:
            extract.video_choice = real_choice
            extract.access = real_access
            extract.RETRY_400_SECONDS = real_wait
            extract._cookies_paused_until = 0.0

        web.CHEAP_LOCAL = ''
        web.RES_LOCAL = 'http://res.example:9'
        steps = []

        def plan(url, quality, photos_too, proxy=None, cookies=None, match_filter=None, **_kw):
            steps.append(proxy)
            raise RuntimeError(bad)

        extract.plan = plan
        jid = web.new_job('https://www.instagram.com/reel/DgXAKX0N26O/', '720', '203.0.113.81')
        job = web.JOBS[jid]
        it = job['items'][0]
        web._run_item(job, it, 'other')
        self.assertEqual(it.get('proxy_tier'), 'residential')
        self.assertTrue(it.get('direct_skipped'))
        self.assertEqual(steps, ['http://res.example:9'])
        self.assertEqual(it['state'], 'error')
        web.RES_LOCAL = ''

        # A 400 from another site is an ordinary error and does not switch on the proxy.
        web.CHEAP_LOCAL = 'http://proxy.example:9'
        steps.clear()
        jid = web.new_job('https://www.tiktok.com/@name/video/123', '720', '203.0.113.82')
        job = web.JOBS[jid]
        web._run_item(job, job['items'][0], 'other')
        self.assertEqual(steps, [None])
        self.assertEqual(job['items'][0]['state'], 'error')
        web.CHEAP_LOCAL = ''

    def test_a_refused_login_does_not_hide_the_gated_reason_and_is_paused(self):
        gated = "ERROR: [Instagram] DgWHPDcgSP2: This content isn't available to everyone: It can't be seen by certain audiences."
        bad = 'ERROR: [Instagram] DgWHPDcgSP2: Video info extraction failed: HTTP Error 400: Bad Request'
        calls = []
        real_choice = extract.video_choice

        def choice(url, quality, proxy=None, match_filter=None, cookies=None, **_kw):
            calls.append(cookies)
            raise RuntimeError(bad if cookies else gated)

        extract.video_choice = choice
        extract._cookies_paused_until = 0.0
        try:
            with tempfile.NamedTemporaryFile() as cookies:
                with self.assertRaisesRegex(RuntimeError, 'certain audiences'):
                    ORIG_PLAN('https://www.instagram.com/reel/DgWHPDcgSP2/', '720', False, None, cookies.name, None)
                self.assertEqual(calls, [None, cookies.name])
                self.assertTrue(extract.cookies_paused())
                calls.clear()
                with self.assertRaisesRegex(RuntimeError, 'certain audiences'):
                    ORIG_PLAN('https://www.instagram.com/reel/DgWHPDcgSP2/', '720', False, None, cookies.name, None)
                self.assertEqual(calls, [None])
        finally:
            extract.video_choice = real_choice
            extract._cookies_paused_until = 0.0
        self.assertTrue(web._blocked(gated))

    def test_turnstile_is_required_only_after_the_hour_limit(self):
        who = '203.0.113.82'
        self.assertFalse(web.over_hour_limit(who, 1))
        web.new_job('https://good.example/a\nhttps://good.example/b', '360', who)
        web.new_job('https://good.example/c\nhttps://good.example/d', '360', who)
        web.new_job('https://good.example/e', '360', who)
        self.assertTrue(web.over_hour_limit(who, 1))
        web.TURNSTILE_SECRET = ''
        with self.assertRaises(PermissionError):
            web.new_job('https://good.example/f', '360', who)
        web.TURNSTILE_SECRET = 'test-secret'
        try:
            self.assertIsNotNone(web.verify_turnstile('', who))
            web.new_job('https://good.example/f', '360', who, over_limit_ok=True)
        finally:
            web.TURNSTILE_SECRET = ''

    def _file_download(self, item, quality, folder, overrides=None):
        path = os.path.join(folder, 'clip.mp4')
        with open(path, 'wb') as handle:
            handle.write(b'video-bytes')
        item['files'] = [path]

    def test_direct_lookup_and_download_do_not_use_a_proxy(self):
        steps = []

        def plan(url, quality, photos_too, proxy=None, cookies=None, match_filter=None, **_kw):
            steps.append(('extract', proxy))
            return {'title': 'clip', 'delivery': 'server', 'assets': [], 'reason': 'merge'}

        def download(item, quality, folder, overrides=None):
            steps.append(('media', (overrides or {}).get('proxy')))
            self._file_download(item, quality, folder, overrides)

        extract.plan = plan
        engine._download = download
        jid = web.new_job('https://www.youtube.com/watch?v=abcdefghijk', '720', '203.0.113.41')
        job = web.JOBS[jid]
        web._run_item(job, job['items'][0], 'other')
        self.assertEqual(steps, [('extract', None), ('media', None)])
        self.assertEqual(job['items'][0]['state'], 'done')
        self.assertFalse(job['items'][0].get('proxy_extract'))
        self.assertFalse(job['items'][0].get('proxy_media'))

    def test_a_cors_open_url_is_not_downloaded_on_the_server(self):
        downloads = []

        def plan(url, quality, photos_too, proxy=None, cookies=None, match_filter=None, **_kw):
            return {'title': 'clip', 'delivery': 'direct', 'assets': [
                {'name': 'a.mp4', 'upstream': 'https://cdn.tiktok.com/a.mp4', 'delivery': 'direct', 'size': 4},
            ]}

        extract.plan = plan
        engine._download = lambda *args, **kwargs: downloads.append(1)
        jid = web.new_job('https://www.tiktok.com/@name/video/123', '720', '203.0.113.42')
        job = web.JOBS[jid]
        web._run_item(job, job['items'][0], 'other')
        self.assertEqual(downloads, [])
        self.assertEqual(job['items'][0]['delivery'], 'direct')
        self.assertTrue(job['items'][0]['links'][0]['url'].startswith('https://cdn.tiktok.com/'))
        self.assertFalse(job['items'][0].get('proxy_media'))

    def test_blocked_lookup_then_direct_media_then_proxy_media(self):
        saved_first = web.PROXY_FIRST_PLATFORMS
        web.PROXY_FIRST_PLATFORMS = {'instagram', 'youtube'}   # these proxy mechanics are tested on a proxy-first platform
        self.addCleanup(setattr, web, 'PROXY_FIRST_PLATFORMS', saved_first)
        web.CHEAP_LOCAL = 'http://proxy.example:9'
        steps = []

        def plan(url, quality, photos_too, proxy=None, cookies=None, match_filter=None, **_kw):
            steps.append(('extract', proxy))
            if proxy is None:
                raise RuntimeError('HTTP Error 403: Forbidden')
            return {'title': 'clip', 'delivery': 'server', 'assets': [], 'reason': 'merge'}

        def download(item, quality, folder, overrides=None):
            proxy = (overrides or {}).get('proxy')
            steps.append(('media', proxy))
            if not proxy:
                raise RuntimeError('HTTP Error 403: Forbidden')
            self._file_download(item, quality, folder, overrides)

        extract.plan = plan
        engine._download = download
        jid = web.new_job('https://www.youtube.com/watch?v=abcdefghijk', '720', '203.0.113.43')
        job = web.JOBS[jid]
        it = job['items'][0]
        web._run_item(job, it, 'other')
        self.assertEqual(it.get('proxy_tier'), 'cheap')
        self.assertTrue(it.get('direct_skipped'))
        self.assertEqual(steps, [
            ('extract', 'http://proxy.example:9'),
            ('media', None),
            ('media', 'http://proxy.example:9'),
        ])
        self.assertEqual(it['state'], 'done')
        self.assertEqual(it['proxy_extract'], 'cheap')
        self.assertEqual(it['proxy_media'], 'cheap')
        web._finish_if_done(job)
        self.assertTrue(job['proxy']['extract'])
        self.assertTrue(job['proxy']['media'])
        self.assertIn('proxy', web.public(job))

    def test_proxy_extract_keeps_media_direct_when_that_read_works(self):
        saved_first = web.PROXY_FIRST_PLATFORMS
        web.PROXY_FIRST_PLATFORMS = {'instagram', 'youtube'}   # these proxy mechanics are tested on a proxy-first platform
        self.addCleanup(setattr, web, 'PROXY_FIRST_PLATFORMS', saved_first)
        web.CHEAP_LOCAL = 'http://proxy.example:9'
        steps = []

        def plan(url, quality, photos_too, proxy=None, cookies=None, match_filter=None, **_kw):
            steps.append(('extract', proxy))
            if proxy is None:
                raise RuntimeError('Sign in to confirm you’re not a bot')
            return {'title': 'clip', 'delivery': 'server', 'assets': [], 'reason': 'merge'}

        def download(item, quality, folder, overrides=None):
            steps.append(('media', (overrides or {}).get('proxy')))
            self._file_download(item, quality, folder, overrides)

        extract.plan = plan
        engine._download = download
        jid = web.new_job('https://www.instagram.com/reel/AbCdEfGhIjK/', '720', '203.0.113.44')
        job = web.JOBS[jid]
        it = job['items'][0]
        web._run_item(job, it, 'other')
        self.assertEqual(steps, [
            ('extract', 'http://proxy.example:9'),
            ('media', None),
        ])
        self.assertEqual(it['state'], 'done')
        self.assertEqual(it['proxy_extract'], 'cheap')
        self.assertFalse(it.get('proxy_media'))

    def test_instagram_share_params_are_stripped_and_an_audience_block_can_use_the_proxy(self):
        raw = "ERROR: [Instagram] DgTyJOlNawY: This content isn't available to everyone: It can't be seen by certain audiences."
        plain = 'Instagram blocked or restricted this post. Try again later, or use a public post that opens without logging in.'
        self.assertEqual(engine.friendly(raw), plain)
        self.assertEqual(engine.friendly('Instagram sent an empty media response. Check if this post is accessible.'), plain)
        curly = 'This content isn\u2019t available to everyone: It can\u2019t be seen by certain audiences.'
        self.assertEqual(engine.friendly(curly), plain)
        self.assertTrue(web._blocked(raw))
        self.assertTrue(web._blocked(curly))
        pasted = 'https://www.instagram.com/reel/DgTyJOlNawY/?igsh=MXYzZjE1dGVzdA&utm_source=ig_web_copy_link'
        self.assertEqual(engine.links_in(pasted), ['https://www.instagram.com/reel/DgTyJOlNawY/'])
        self.assertEqual(
            engine.links_in('https://www.instagram.com/p/AbCdEfGhIjK/?img_index=2&igsh=zzz'),
            ['https://www.instagram.com/p/AbCdEfGhIjK/?img_index=2'])
        self.assertEqual(
            engine.links_in('https://www.youtube.com/watch?v=abcdefghijk&si=tracking'),
            ['https://www.youtube.com/watch?v=abcdefghijk'])

        web.CHEAP_LOCAL = 'http://proxy.example:9'
        web.RES_LOCAL = ''
        steps = []

        def plan(url, quality, photos_too, proxy=None, cookies=None, match_filter=None, **_kw):
            steps.append((url, proxy))
            raise RuntimeError(raw)

        extract.plan = plan
        jid = web.new_job(pasted, '720', '203.0.113.71')
        job = web.JOBS[jid]
        it = job['items'][0]
        self.assertEqual(it['url'], 'https://www.instagram.com/reel/DgTyJOlNawY/')
        web._run_item(job, it, 'other')
        self.assertEqual(it.get('proxy_tier'), 'cheap')
        self.assertTrue(it.get('direct_skipped'))
        self.assertEqual(steps, [
            ('https://www.instagram.com/reel/DgTyJOlNawY/', 'http://proxy.example:9'),
        ])
        self.assertEqual(it['state'], 'error')
        self.assertEqual(it['error'], plain)
        self.assertNotIn('certain audiences', it['error'])

        web.CHEAP_LOCAL = ''
        jid = web.new_job('https://www.instagram.com/reel/DgTyJOlNawY/', '720', '203.0.113.72')
        job = web.JOBS[jid]
        web._run_item(job, job['items'][0], 'other')
        self.assertEqual(job['items'][0]['state'], 'error')
        self.assertEqual(job['items'][0]['error'], plain)
        self.assertEqual(len(steps), 2)

    def test_a_block_without_a_proxy_is_just_an_error(self):
        web.CHEAP_LOCAL = ''
        web.RES_LOCAL = ''
        steps = []

        def plan(url, quality, photos_too, proxy=None, cookies=None, match_filter=None, **_kw):
            steps.append(proxy)
            raise RuntimeError('HTTP Error 403: Forbidden')

        extract.plan = plan
        jid = web.new_job('https://www.tiktok.com/@name/video/123', '720', '203.0.113.45')
        job = web.JOBS[jid]
        web._run_item(job, job['items'][0], 'other')
        self.assertEqual(steps, [None])
        self.assertEqual(job['items'][0]['state'], 'error')
        self.assertFalse(job['items'][0].get('proxy_extract'))

    def test_an_ordinary_media_error_does_not_switch_on_the_proxy(self):
        saved_first = web.PROXY_FIRST_PLATFORMS
        web.PROXY_FIRST_PLATFORMS = {'instagram', 'youtube'}   # these proxy mechanics are tested on a proxy-first platform
        self.addCleanup(setattr, web, 'PROXY_FIRST_PLATFORMS', saved_first)
        web.CHEAP_LOCAL = 'http://proxy.example:9'
        steps = []

        def plan(url, quality, photos_too, proxy=None, cookies=None, match_filter=None, **_kw):
            steps.append(('extract', proxy))
            if proxy is None:
                raise RuntimeError('HTTP Error 403: Forbidden')
            return {'title': 'clip', 'delivery': 'server', 'assets': [], 'reason': 'merge'}

        def download(item, quality, folder, overrides=None):
            steps.append(('media', (overrides or {}).get('proxy')))
            raise RuntimeError('Unsupported URL: ' + item['url'])

        extract.plan = plan
        engine._download = download
        jid = web.new_job('https://www.youtube.com/watch?v=abcdefghijk', '720', '203.0.113.46')
        job = web.JOBS[jid]
        it = job['items'][0]
        web._run_item(job, it, 'other')
        self.assertEqual(steps, [
            ('extract', 'http://proxy.example:9'),
            ('media', None),
        ])
        self.assertEqual(it['state'], 'error')
        self.assertFalse(it.get('proxy_media'))

    def test_extract_falls_through_cheap_then_residential(self):
        saved_first = web.PROXY_FIRST_PLATFORMS
        web.PROXY_FIRST_PLATFORMS = {'instagram', 'youtube'}   # these proxy mechanics are tested on a proxy-first platform
        self.addCleanup(setattr, web, 'PROXY_FIRST_PLATFORMS', saved_first)
        web.CHEAP_LOCAL = 'http://cheap.example:9'
        web.RES_LOCAL = 'http://residential.example:9'
        steps = []

        def plan(url, quality, photos_too, proxy=None, cookies=None, match_filter=None, **_kw):
            steps.append(proxy)
            raise RuntimeError('blocked in your country')

        extract.plan = plan
        jid = web.new_job('https://www.youtube.com/watch?v=abcdefghijk', '720', '203.0.113.47')
        job = web.JOBS[jid]
        it = job['items'][0]
        for _ in range(3):
            web._run_item(job, it, 'other')
        # Starts on cheap (no direct try). One more cheap try comes before the dearer residential proxy.
        self.assertEqual(steps, ['http://cheap.example:9', 'http://cheap.example:9', 'http://residential.example:9'])
        self.assertEqual(it['state'], 'error')

    def test_tunnel_reads_direct_then_the_extract_proxy(self):
        saved_first = web.PROXY_FIRST_PLATFORMS
        web.PROXY_FIRST_PLATFORMS = {'instagram', 'youtube'}   # these proxy mechanics are tested on a proxy-first platform
        self.addCleanup(setattr, web, 'PROXY_FIRST_PLATFORMS', saved_first)
        web.CHEAP_LOCAL = 'http://proxy.example:9'
        calls = []

        class Resp:
            pass

        def opener(url, proxy=None, timeout=60, headers=None):
            calls.append(proxy)
            if proxy is None:
                raise RuntimeError('HTTP Error 403: Forbidden')
            return Resp()

        web._open_media = opener
        jid = web.new_job('https://www.youtube.com/watch?v=abcdefghijk', '720', '203.0.113.48')
        job = web.JOBS[jid]
        it = job['items'][0]
        it['proxy_extract'] = 'cheap'
        got = web._fetch_upstream(job, it, 'https://cdn.example/videoplayback.mp4')
        self.assertIsInstance(got, Resp)
        self.assertEqual(calls, [None, 'http://proxy.example:9'])
        # A googlevideo address from a proxy lookup is bound to the proxy's IP: no doomed direct read.
        calls.clear()
        web._fetch_upstream(job, it, 'https://rr3.googlevideo.com/videoplayback')
        self.assertEqual(calls, ['http://proxy.example:9'])
        self.assertEqual(it['proxy_media'], 'cheap')
        self.assertTrue(job['proxy']['media'])

        calls.clear()
        web._open_media = lambda url, proxy=None, timeout=60, headers=None: calls.append(proxy) or Resp()
        it['proxy_media'] = None
        web._fetch_upstream(job, it, 'https://cdn.instagram.com/a.mp4')
        self.assertEqual(calls, [None])

    def test_tiktok_tunnel_uses_extraction_headers_after_a_403(self):
        class Resp:
            headers = {'Content-Type': 'video/mp4', 'Content-Length': '4'}

            def read(self, n=-1):
                return b'clip'

            def close(self):
                pass

        calls = []
        headers = {
            'User-Agent': 'TikTok 1',
            'Referer': 'https://www.tiktok.com/@scout2015/video/6718335390845095173',
            'Cookie': 'tt_chain_token=session-token',
        }

        def plain(url, proxy=None, timeout=60, headers=None):
            calls.append(('plain', dict(headers or {})))
            raise RuntimeError('HTTP Error 403: Forbidden')

        def impersonated(url, headers=None, timeout=60):
            calls.append(('impersonate', dict(headers or {})))
            sent = headers or {}
            if 'tt_chain_token=' not in sent.get('Cookie', '') or 'tiktok.com' not in sent.get('Referer', ''):
                raise RuntimeError('HTTP Error 403: Forbidden')
            if sent.get('User-Agent') != 'TikTok 1':
                raise RuntimeError('HTTP Error 403: Forbidden')
            return Resp()

        web._open_media = plain
        web._open_impersonated = impersonated
        jid = web.new_job('https://www.tiktok.com/@scout2015/video/6718335390845095173', '720', '203.0.113.83')
        job = web.JOBS[jid]
        it = job['items'][0]
        asset = {
            'name': 'clip.mp4',
            'upstream': 'https://v16-webapp-prime.us.tiktok.com/video/play',
            'headers': headers,
            'format_id': 'bytevc1_720p',
            'delivery': 'tunnel',
        }
        got = web.open_for_tunnel(job, it, asset)
        self.assertIsInstance(got, Resp)
        self.assertEqual([name for name, _ in calls], ['plain', 'impersonate'])
        self.assertIn('tt_chain_token=session-token', calls[0][1]['Cookie'])
        self.assertEqual(calls[1][1]['Referer'], headers['Referer'])

        calls.clear()

        def impersonate_fails(url, headers=None, timeout=60):
            calls.append(('impersonate', dict(headers or {})))
            raise RuntimeError('HTTP Error 403: Forbidden')

        web._open_impersonated = impersonate_fails
        saved = {}

        def download(item, quality, folder, overrides=None):
            saved['format'] = (overrides or {}).get('format')
            saved['url'] = item['url']
            path = os.path.join(folder, 'clip.mp4')
            with open(path, 'wb') as handle:
                handle.write(b'video-bytes')
            item['files'] = [path]

        engine._download = download
        path = web.open_for_tunnel(job, it, asset)
        self.assertTrue(os.path.isfile(path))
        self.assertEqual(saved['format'], 'bytevc1_720p')
        self.assertEqual(saved['url'], it['url'])
        self.assertEqual([name for name, _ in calls], ['plain', 'impersonate'])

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


class StripeTest(unittest.TestCase):
    def setUp(self):
        httpd = ThreadingHTTPServer(('127.0.0.1', 0), web.H)
        self.port = httpd.server_address[1]
        self.httpd = httpd
        threading.Thread(target=httpd.serve_forever, daemon=True).start()

    def tearDown(self):
        self.httpd.shutdown()

    def _sign(self, raw, secret='whsec_test', stamp=None):
        stamp = int(time.time()) if stamp is None else stamp
        signed = f'{stamp}.'.encode() + raw
        digest = hmac.new(secret.encode(), signed, hashlib.sha256).hexdigest()
        return stamp, f't={stamp},v1={digest}'

    def _post(self, event, header=None, secret='whsec_test'):
        import urllib.error
        import urllib.request
        raw = json.dumps(event).encode()
        if header is None:
            _, header = self._sign(raw, secret)
        req = urllib.request.Request(
            f'http://127.0.0.1:{self.port}/webhooks/stripe', data=raw,
            headers={'Content-Type': 'application/json', 'Stripe-Signature': header or ''})
        try:
            with urllib.request.urlopen(req) as r:
                return r.status, json.loads(r.read().decode())
        except urllib.error.HTTPError as e:
            return e.code, json.loads(e.read().decode())

    def test_signature_rejects_a_bad_or_stale_header(self):
        raw = b'{"id":"evt_x"}'
        stamp, header = self._sign(raw)
        self.assertTrue(stripepay.signature_ok(raw, header, 'whsec_test', now=stamp))
        self.assertFalse(stripepay.signature_ok(raw + b' ', header, 'whsec_test', now=stamp))
        self.assertFalse(stripepay.signature_ok(raw, header, 'whsec_test', now=stamp + 1000))
        code, body = self._post({'id': 'evt_bad', 'type': 'invoice.paid', 'data': {'object': {}}}, header='t=1,v1=nope')
        self.assertEqual(code, 401)
        self.assertIn('signature', body['error'].lower())

    def test_checkout_form_uses_the_live_prices_and_success_url(self):
        pairs = dict(stripepay.checkout_pairs('monthly'))
        self.assertEqual(pairs['mode'], 'subscription')
        self.assertEqual(pairs['line_items[0][price]'], 'price_1UhA2dD4yx4F1IOBP3bGgaXs')
        self.assertEqual(pairs['allow_promotion_codes'], 'true')
        self.assertIn('{CHECKOUT_SESSION_ID}', pairs['success_url'])
        self.assertIn('pricing', pairs['cancel_url'])
        yearly = dict(stripepay.checkout_pairs('yearly'))
        self.assertEqual(yearly['line_items[0][price]'], 'price_1UhA2eD4yx4F1IOBIK4UO1hX')
        os.environ['STRIPE_SECRET_KEY'] = 'sk_test_placeholder'
        try:
            class Resp:
                def read(self):
                    return b'{"data":[{"id":"price_from_lookup"}]}'
                def __enter__(self):
                    return self
                def __exit__(self, *args):
                    return False
            def opener(req, timeout=30):
                self.assertIn('bmd_premium_yearly', req.full_url)
                return Resp()
            self.assertEqual(stripepay.resolve_price('yearly', opener), 'price_from_lookup')
        finally:
            os.environ.pop('STRIPE_SECRET_KEY', None)
        encoded = stripepay._form(stripepay.checkout_pairs('monthly')).decode()
        self.assertIn('{CHECKOUT_SESSION_ID}', encoded)
        previous = os.environ.get('SITE_URL')
        os.environ['SITE_URL'] = 'https://example.test'
        try:
            again = dict(stripepay.checkout_pairs('yearly'))
            self.assertEqual(again['success_url'], 'https://example.test/thanks/?session_id={CHECKOUT_SESSION_ID}')
            self.assertEqual(again['cancel_url'], 'https://example.test/pricing/')
            self.assertEqual(stripepay.portal_return(), 'https://example.test/pricing/')
        finally:
            if previous is None:
                os.environ.pop('SITE_URL', None)
            else:
                os.environ['SITE_URL'] = previous

    def test_lifecycle_issues_and_revokes_a_key(self):
        code, body = self._post({
            'id': 'evt_checkout_1',
            'type': 'checkout.session.completed',
            'data': {'object': {
                'id': 'cs_test_1',
                'mode': 'subscription',
                'payment_status': 'paid',
                'customer': 'cus_1',
                'subscription': 'sub_stripe_1',
                'customer_details': {'email': 'Buyer@Example.com'},
            }},
        })
        self.assertEqual(code, 200)
        self.assertTrue(body['ok'])
        found = fastspring.lookup_session('cs_test_1')
        self.assertEqual(found['status'], 'active')
        self.assertEqual(found['email'], 'buyer@example.com')
        self.assertEqual(found['customer_id'], 'cus_1')
        self.assertEqual(web.LICENSES.lookup(found['key']), 'premium')
        code, _ = self._post({
            'id': 'evt_checkout_1',
            'type': 'checkout.session.completed',
            'data': {'object': {
                'id': 'cs_test_1', 'mode': 'subscription', 'payment_status': 'paid',
                'customer': 'cus_1', 'subscription': 'sub_stripe_1',
                'customer_details': {'email': 'buyer@example.com'},
            }},
        })
        self.assertEqual(code, 200)
        self.assertEqual(fastspring.lookup_session('cs_test_1')['key'], found['key'])
        code, _ = self._post({
            'id': 'evt_invoice_1',
            'type': 'invoice.paid',
            'data': {'object': {
                'customer': 'cus_1',
                'subscription': 'sub_stripe_1',
                'customer_email': 'buyer@example.com',
            }},
        })
        self.assertEqual(code, 200)
        self.assertEqual(web.LICENSES.lookup(found['key']), 'premium')
        code, _ = self._post({
            'id': 'evt_unpaid_1',
            'type': 'customer.subscription.updated',
            'data': {'object': {'id': 'sub_stripe_1', 'status': 'unpaid', 'customer': 'cus_1'}},
        })
        self.assertEqual(code, 200)
        self.assertEqual(fastspring.lookup_session('cs_test_1')['status'], 'revoked')
        self.assertEqual(web.LICENSES.lookup(found['key']), 'free')
        fastspring.issue_license('buyer@example.com', 'sub_stripe_1', session_id='cs_test_1', customer_id='cus_1')
        self.assertEqual(web.LICENSES.lookup(found['key']), 'premium')
        code, _ = self._post({
            'id': 'evt_refund_1',
            'type': 'charge.refunded',
            'data': {'object': {'id': 'ch_1', 'customer': 'cus_1', 'refunded': True}},
        })
        self.assertEqual(code, 200)
        self.assertEqual(fastspring.lookup_key(found['key'])['status'], 'revoked')
        fastspring.issue_license('buyer@example.com', 'sub_stripe_1', session_id='cs_test_1', customer_id='cus_1')
        code, _ = self._post({
            'id': 'evt_deleted_1',
            'type': 'customer.subscription.deleted',
            'data': {'object': {'id': 'sub_stripe_1', 'status': 'canceled', 'customer': 'cus_1'}},
        })
        self.assertEqual(code, 200)
        self.assertEqual(web.LICENSES.lookup(found['key']), 'free')

    def test_price_interval_is_stored_as_the_plan(self):
        code, _ = self._post({
            'id': 'evt_plan_month',
            'type': 'invoice.paid',
            'data': {'object': {
                'customer': 'cus_plan',
                'subscription': 'sub_plan',
                'customer_email': 'plan@example.com',
                'lines': {'data': [{'price': {
                    'id': 'price_1UhA2dD4yx4F1IOBP3bGgaXs',
                    'recurring': {'interval': 'month'},
                }, 'period': {'end': 1800000000}}]},
            }},
        })
        self.assertEqual(code, 200)
        self.assertEqual(fastspring.premium_for_email('plan@example.com')['plan'], 'monthly')
        self.assertEqual(auth.link_limit_for('monthly'), 500)
        code, _ = self._post({
            'id': 'evt_plan_year',
            'type': 'customer.subscription.updated',
            'data': {'object': {
                'id': 'sub_plan',
                'status': 'active',
                'customer': 'cus_plan',
                'items': {'data': [{'price': {
                    'id': 'price_1UhA2eD4yx4F1IOBIK4UO1hX',
                    'recurring': {'interval': 'year'},
                }}]},
            }},
        })
        self.assertEqual(code, 200)
        self.assertEqual(fastspring.premium_for_email('plan@example.com')['plan'], 'yearly')
        self.assertEqual(auth.link_limit_for('yearly'), 500)
        self.assertEqual(stripepay._plan_from_price({'id': 'price_other', 'recurring': {'interval': 'year'}}), 'yearly')


class MagicLinkTest(unittest.TestCase):
    def test_no_enumeration_expiry_single_use_and_rate_limit(self):
        unknown = auth.request_link('nobody@example.com', '203.0.113.80')
        fastspring.issue_license('buyer@example.com', 'sub_mail', plan='yearly', renews_at='2027-06-01T00:00:00Z', customer_id='cus_mail')
        known = auth.request_link('buyer@example.com', '203.0.113.81')
        self.assertEqual(unknown, known)
        self.assertTrue(known['ok'])
        self.assertNotIn('error', known)
        conn = auth._conn()
        try:
            self.assertEqual(conn.execute('SELECT COUNT(*) FROM magic_links').fetchone()[0], 1)
            for i in range(5):
                auth.request_link('buyer@example.com', f'198.51.100.{i}')
            self.assertEqual(conn.execute('SELECT COUNT(*) FROM magic_links').fetchone()[0], 5)
            limited = auth.request_link('buyer@example.com', '198.51.100.9')
            self.assertEqual(limited, known)
            self.assertEqual(conn.execute('SELECT COUNT(*) FROM magic_links').fetchone()[0], 5)
            raw = 'once-token'
            future = '2099-01-01T00:00:00Z'
            past = '2000-01-01T00:00:00Z'
            conn.execute(
                'INSERT INTO magic_links (token_hash, email, created_at, expires_at, used) VALUES (?, ?, ?, ?, 0)',
                (auth._hash(raw), 'buyer@example.com', future, future))
            conn.execute(
                'INSERT INTO magic_links (token_hash, email, created_at, expires_at, used) VALUES (?, ?, ?, ?, 0)',
                (auth._hash('old-token'), 'buyer@example.com', past, past))
            conn.commit()
        finally:
            conn.close()
        self.assertIsNone(auth.verify_link('old-token'))
        self.assertEqual(auth.verify_link(raw), 'buyer@example.com')
        self.assertIsNone(auth.verify_link(raw))
        session = auth.start_session('buyer@example.com')
        header = auth.cookie_header(session, True)
        self.assertIn('HttpOnly', header)
        self.assertIn('Secure', header)
        self.assertIn('SameSite=Lax', header)
        self.assertNotIn('Domain=', header)
        self.assertIn('Max-Age=15552000', header)
        self.assertEqual(auth.session_email(f'{auth.COOKIE}={session}'), 'buyer@example.com')
        account = auth.account_for('buyer@example.com')
        self.assertTrue(account['premium'])
        self.assertEqual(account['plan'], 'yearly')
        self.assertTrue(auth.use_secure({'X-Forwarded-Proto': 'https'}))

    def test_cors_sends_credentials_for_the_site(self):
        import urllib.request
        httpd = ThreadingHTTPServer(('127.0.0.1', 0), web.H)
        threading.Thread(target=httpd.serve_forever, daemon=True).start()
        try:
            for origin in ('https://bulkmediadownloader.com', 'https://www.bulkmediadownloader.com'):
                req = urllib.request.Request(
                    f'http://127.0.0.1:{httpd.server_address[1]}/api/config',
                    headers={'Origin': origin})
                with urllib.request.urlopen(req) as response:
                    self.assertEqual(response.headers['Access-Control-Allow-Origin'], origin)
                    self.assertEqual(response.headers['Access-Control-Allow-Credentials'], 'true')
        finally:
            httpd.shutdown()

    def test_resend_sends_and_a_missing_provider_is_logged(self):
        import io
        import contextlib
        saved = {name: os.environ.get(name) for name in (
            'RESEND_API_KEY', 'CLOUDFLARE_ACCOUNT_ID', 'CLOUDFLARE_EMAIL_API_TOKEN', 'RAILWAY_ENVIRONMENT')}
        os.environ.pop('CLOUDFLARE_ACCOUNT_ID', None)
        os.environ.pop('CLOUDFLARE_EMAIL_API_TOKEN', None)
        os.environ['RESEND_API_KEY'] = 're_test'
        seen = {}

        class Resp:
            def read(self):
                return b'{}'
            def __enter__(self):
                return self
            def __exit__(self, *args):
                return False

        def opener(req, timeout=20):
            seen['url'] = req.full_url
            seen['auth'] = req.get_header('Authorization')
            return Resp()

        try:
            self.assertEqual(mailer.configured(), 'resend')
            self.assertEqual(mailer.send('buyer@example.com', 'https://bulkmediadownloader.com/login/?token=abc', opener), 'sent')
            self.assertEqual(seen['url'], 'https://api.resend.com/emails')
            self.assertIn('re_test', seen['auth'])
            os.environ.pop('RESEND_API_KEY', None)
            os.environ['RAILWAY_ENVIRONMENT'] = 'production'
            log = io.StringIO()
            with contextlib.redirect_stdout(log):
                self.assertEqual(mailer.send('buyer@example.com', 'https://example.test/login/?token=abc'), 'unconfigured')
            self.assertIn('RESEND_API_KEY', log.getvalue())
            self.assertIn('not configured', log.getvalue().lower())
        finally:
            for name, value in saved.items():
                if value is None:
                    os.environ.pop(name, None)
                else:
                    os.environ[name] = value

    def test_each_plan_has_its_own_cap_and_over_cap_keeps_downloads(self):
        import urllib.error
        import urllib.request
        saved = {name: os.environ.get(name) for name in (
            'PREMIUM_LINK_LIMIT_MONTHLY', 'PREMIUM_LINK_LIMIT_YEARLY', 'PREMIUM_MONTHLY_LINK_LIMIT')}
        os.environ.pop('PREMIUM_MONTHLY_LINK_LIMIT', None)
        os.environ.pop('PREMIUM_LINK_LIMIT_MONTHLY', None)
        os.environ.pop('PREMIUM_LINK_LIMIT_YEARLY', None)
        self.assertEqual(auth.link_limit_for('monthly'), 500)
        self.assertEqual(auth.link_limit_for('yearly'), 500)
        os.environ['PREMIUM_MONTHLY_LINK_LIMIT'] = '9'
        self.assertEqual(auth.link_limit_for('monthly'), 9)
        self.assertEqual(auth.link_limit_for('yearly'), 9)
        os.environ['PREMIUM_LINK_LIMIT_MONTHLY'] = '3'
        os.environ['PREMIUM_LINK_LIMIT_YEARLY'] = '2'
        httpd = ThreadingHTTPServer(('127.0.0.1', 0), web.H)
        threading.Thread(target=httpd.serve_forever, daemon=True).start()
        try:
            fastspring.issue_license('month@example.com', 'sub_month', plan='monthly', customer_id='cus_month')
            fastspring.issue_license('year@example.com', 'sub_year', plan='yearly', customer_id='cus_year')
            month_cookie = f'{auth.COOKIE}={auth.start_session("month@example.com")}'
            year_cookie = f'{auth.COOKIE}={auth.start_session("year@example.com")}'

            def call(cookie, method, path, body=None, who='203.0.113.91'):
                data = json.dumps(body).encode() if body is not None else None
                req = urllib.request.Request(
                    f'http://127.0.0.1:{httpd.server_address[1]}{path}', data=data, method=method,
                    headers={'Cookie': cookie, 'Content-Type': 'application/json', 'X-Forwarded-For': who})
                try:
                    with urllib.request.urlopen(req) as r:
                        return r.status, json.loads(r.read().decode())
                except urllib.error.HTTPError as e:
                    return e.code, json.loads(e.read().decode())

            code, cfg = call(month_cookie, 'GET', '/api/config')
            self.assertEqual(code, 200)
            self.assertEqual(cfg['tier'], 'premium')
            self.assertNotIn('premium', cfg['plans'])
            self.assertFalse(cfg['premium_sales'])
            code, sold = call(month_cookie, 'POST', '/api/checkout', {'plan': 'monthly'})
            self.assertEqual(code, 410, sold)
            code, created = call(month_cookie, 'POST', '/api/jobs', {'text': 'https://www.youtube.com/watch?v=stillpremium'})
            self.assertEqual(code, 200, created)
            self.assertEqual(web.JOBS[created['id']]['tier'], 'premium')
            self.assertEqual(web.JOBS[created['id']]['limits']['max_quality'], 1080)
            self.assertEqual(web.JOBS[created['id']]['items'][0]['platform'], 'youtube')
            _, account = call(month_cookie, 'GET', '/api/account')
            self.assertEqual(account['plan'], 'monthly')
            self.assertEqual(account['links_this_month'], 1)
            self.assertEqual(account['links_remaining'], 2)
            self.assertEqual(account['monthly_link_limit'], 3)
            self.assertFalse(account['fair_use_reached'])
            auth.add_month_links('month@example.com', 2)
            _, cfg = call(month_cookie, 'GET', '/api/config')
            self.assertEqual(cfg['tier'], 'free')
            self.assertEqual(cfg['max_quality'], '720')
            self.assertFalse(cfg['priority'])
            _, account = call(month_cookie, 'GET', '/api/account')
            self.assertTrue(account['premium'])
            self.assertTrue(account['fair_use_reached'])
            self.assertEqual(account['links_this_month'], 3)
            self.assertEqual(account['links_remaining'], 0)
            sites = '\n'.join([
                'https://www.youtube.com/watch?v=overcap',
                'https://www.instagram.com/p/overcap/',
                'https://www.tiktok.com/@name/video/123',
            ])
            code, created = call(month_cookie, 'POST', '/api/jobs', {'text': sites}, who='203.0.113.92')
            self.assertEqual(code, 200, created)
            self.assertEqual(web.JOBS[created['id']]['tier'], 'free')
            self.assertEqual([it['platform'] for it in web.JOBS[created['id']]['items']], ['youtube', 'instagram', 'tiktok'])
            self.assertEqual(auth.links_this_month('month@example.com'), 6)
            too_many = '\n'.join(f'https://www.youtube.com/watch?v=nope{i}' for i in range(4))
            code, _ = call(month_cookie, 'POST', '/api/jobs', {'text': too_many}, who='203.0.113.93')
            self.assertEqual(code, 400)
            self.assertEqual(auth.links_this_month('month@example.com'), 6)

            code, created = call(year_cookie, 'POST', '/api/jobs', {'text': 'https://www.instagram.com/reel/yearly/'}, who='203.0.113.94')
            self.assertEqual(code, 200, created)
            self.assertEqual(web.JOBS[created['id']]['tier'], 'premium')
            _, account = call(year_cookie, 'GET', '/api/account')
            self.assertEqual(account['plan'], 'yearly')
            self.assertEqual(account['monthly_link_limit'], 2)
            self.assertEqual(account['links_remaining'], 1)
            auth.add_month_links('year@example.com', 1)
            _, cfg = call(year_cookie, 'GET', '/api/config', who='203.0.113.95')
            self.assertEqual(cfg['tier'], 'free')
            _, account = call(year_cookie, 'GET', '/api/account')
            self.assertTrue(account['fair_use_reached'])
            self.assertEqual(account['links_remaining'], 0)
            self.assertEqual(account['links_this_month'], 2)
            self.assertEqual(auth.links_this_month('year@example.com', '2020-01'), 0)
        finally:
            httpd.shutdown()
            for name, value in saved.items():
                if value is None:
                    os.environ.pop(name, None)
                else:
                    os.environ[name] = value


GATED = "ERROR: [Instagram] DgWHPDcgSP2: This content isn't available to everyone: It can't be seen by certain audiences."
HIKER_VIDEO = {
    'code': 'DgWHPDcgSP2', 'media_type': 2, 'caption_text': 'Restricted reel\nsecond line',
    'user': {'username': 'someone'}, 'video_duration': 12.5,
    'video_url': 'https://scontent.cdninstagram.com/o1/v/t16/f2/m86/AQOabc123.mp4?oe=7FFFFFFF&_nc_ht=x',
    'thumbnail_url': 'https://scontent.cdninstagram.com/v/t51/thumb.jpg?oe=7FFFFFFF',
}


class HikerApiTest(unittest.TestCase):
    def setUp(self):
        self.env = os.environ.get('HIKERAPI_KEY')
        os.environ['HIKERAPI_KEY'] = 'test-key-not-real'
        hikerapi._cache.clear()
        hikerapi._used.clear()
        self.requests = []
        self.real_request = hikerapi._request
        self.real_choice = extract.video_choice
        self.real_access = extract.access
        self.answer = dict(HIKER_VIDEO)

        def fake_request(url):
            self.requests.append(url)
            if isinstance(self.answer, Exception):
                raise self.answer
            return self.answer

        hikerapi._request = fake_request
        extract.access = lambda url, timeout=20: (False, True)
        extract.plan = ORIG_PLAN
        web.JOBS.clear()
        web.CACHE._items.clear()
        web.SEEN.clear()
        self.cheap, self.res = web.CHEAP_LOCAL, web.RES_LOCAL
        web.CHEAP_LOCAL = web.RES_LOCAL = ''

    def tearDown(self):
        hikerapi._request = self.real_request
        extract.video_choice = self.real_choice
        extract.access = self.real_access
        extract.plan = server_plan
        web.CHEAP_LOCAL, web.RES_LOCAL = self.cheap, self.res
        if self.env is None:
            os.environ.pop('HIKERAPI_KEY', None)
        else:
            os.environ['HIKERAPI_KEY'] = self.env

    def _job(self, url, who, tier='free'):
        jid = web.new_job(url, '720', who, tier=tier, over_limit_ok=True)
        job = web.JOBS[jid]
        return job, job['items'][0]

    def test_gate_words(self):
        self.assertTrue(extract._gated(GATED))
        self.assertTrue(extract._gated('This video is age-restricted'))
        self.assertTrue(extract._gated('{"gating_type": "age"}'))
        self.assertTrue(extract._gated('require_login: true'))
        self.assertFalse(extract._gated('Requested content is not available, rate-limit reached or login required'))
        self.assertFalse(extract._gated('HTTP Error 400: Bad Request'))

    def test_shortcode_and_expiry(self):
        self.assertEqual(hikerapi.shortcode('https://www.instagram.com/reel/DgWHPDcgSP2/?igsh=x'), 'DgWHPDcgSP2')
        self.assertEqual(hikerapi.shortcode('https://instagram.com/someone/p/AbCdE_123/'), 'AbCdE_123')
        self.assertEqual(hikerapi.shortcode('https://www.instagram.com/someone/'), '')
        now = 1_800_000_000
        soon = dict(HIKER_VIDEO, video_url='https://x.cdninstagram.com/v.mp4?oe=%X' % (now + 600), thumbnail_url='')
        self.assertEqual(hikerapi.ttl_for(soon, now), 540)
        self.assertEqual(hikerapi.ttl_for({'media_type': 2, 'video_url': 'https://x/v.mp4'}, now), 3600)

    def test_media_mapping_photo_video_carousel(self):
        self.assertEqual(hikerapi.media_items(HIKER_VIDEO), [(HIKER_VIDEO['video_url'], 'mp4')])
        photo = {'media_type': 1, 'image_versions': [
            {'url': 'https://x.cdninstagram.com/small.jpg', 'width': 320, 'height': 320},
            {'url': 'https://x.cdninstagram.com/big.jpg', 'width': 1080, 'height': 1350}]}
        self.assertEqual(hikerapi.media_items(photo), [('https://x.cdninstagram.com/big.jpg', 'jpg')])
        photo2 = {'media_type': 1, 'image_versions2': {'candidates': [{'url': 'https://x/a.jpg', 'width': 1, 'height': 1}]}}
        self.assertEqual(hikerapi.media_items(photo2), [('https://x/a.jpg', 'jpg')])
        carousel = {'media_type': 8, 'resources': [
            {'media_type': 2, 'video_url': 'https://x/one.mp4', 'thumbnail_url': 'https://x/one.jpg'},
            {'media_type': 1, 'thumbnail_url': 'https://x/two.jpg'}]}
        self.assertEqual(hikerapi.media_items(carousel), [('https://x/one.mp4', 'mp4'), ('https://x/two.jpg', 'jpg')])
        self.assertEqual(hikerapi.media_items(carousel, photos_too=False), [('https://x/one.mp4', 'mp4')])
        plan = extract.hiker_plan('https://www.instagram.com/p/X1234/', True, carousel)
        self.assertEqual([a['name'] for a in plan['assets']], ['one.mp4', 'two.jpg'])
        self.assertEqual(plan['delivery'], 'link')
        self.assertTrue(plan['hikerapi'])
        with self.assertRaisesRegex(RuntimeError, 'longer than'):
            extract.hiker_plan('https://www.instagram.com/p/X1234/', True, dict(HIKER_VIDEO, video_duration=900), 600)

    def test_gated_reel_goes_straight_to_hikerapi_and_is_cached(self):
        calls = []

        def choice(url, quality, proxy=None, match_filter=None, cookies=None, **_kw):
            calls.append(cookies)
            raise RuntimeError(GATED)

        extract.video_choice = choice
        web.COOKIES_FILE, saved = __file__, web.COOKIES_FILE
        try:
            job, it = self._job('https://www.instagram.com/reel/DgWHPDcgSP2/', '203.0.113.150')
            web._run_item(job, it, 'other')
        finally:
            web.COOKIES_FILE = saved
        self.assertEqual(calls, [None])  # no cookies, no proxy
        self.assertEqual(it['state'], 'done')
        self.assertTrue(it['hikerapi'])
        self.assertEqual(it['title'], 'Restricted reel')
        self.assertEqual(it['links'][0]['name'], 'AQOabc123.mp4')
        self.assertEqual(it['links'][0]['delivery'], 'link')
        self.assertEqual(len(self.requests), 1)
        web.CACHE._items.clear()
        job2, it2 = self._job('https://www.instagram.com/reel/DgWHPDcgSP2/?igsh=abc', '203.0.113.151')
        web._run_item(job2, it2, 'other')
        self.assertEqual(it2['state'], 'done')
        self.assertEqual(len(self.requests), 1)

    def test_public_reel_does_not_touch_hikerapi(self):
        extract.video_choice = lambda *a, **k: ('reel', ['https://scontent.cdninstagram.com/v/pub.mp4'], False)
        job, it = self._job('https://www.instagram.com/reel/DgXAKX0N26O/', '203.0.113.152')
        web._run_item(job, it, 'other')
        self.assertEqual(it['state'], 'done')
        self.assertFalse(it.get('hikerapi'))
        self.assertEqual(self.requests, [])

    def test_free_limit_and_premium(self):
        def choice(url, quality, proxy=None, match_filter=None, cookies=None, **_kw):
            raise RuntimeError(GATED)

        extract.video_choice = choice
        who = '203.0.113.153'
        for n in range(5):
            job, it = self._job(f'https://www.instagram.com/reel/Code{n}xyz/', who)
            web._run_item(job, it, 'other')
            self.assertEqual(it['state'], 'done')
        job, it = self._job('https://www.instagram.com/reel/Code9xyz/', who)
        web._run_item(job, it, 'other')
        self.assertEqual(it['state'], 'error')
        self.assertEqual(it['error'], hikerapi.LIMIT_MESSAGE)
        self.assertIn('Free limit for restricted posts reached (5/hour)', it['error'])
        self.assertEqual(len(self.requests), 5)
        web.SEEN.clear()
        job, it = self._job('https://www.instagram.com/reel/Code9xyz/', who, tier='premium')
        web._run_item(job, it, 'other')
        self.assertEqual(it['state'], 'done')

    def test_hikerapi_error_or_missing_key_keeps_the_old_message(self):
        def choice(url, quality, proxy=None, match_filter=None, cookies=None, **_kw):
            raise RuntimeError(GATED)

        extract.video_choice = choice
        self.answer = RuntimeError('boom')
        hikerapi._request = lambda url: (_ for _ in ()).throw(hikerapi.HTTPError(url, 404, 'nf', None, None))
        job, it = self._job('https://www.instagram.com/reel/DgWHPDcgSP2/', '203.0.113.154')
        web._run_item(job, it, 'other')
        self.assertEqual(it['state'], 'error')
        self.assertIn('restricted this post', it['error'])
        os.environ.pop('HIKERAPI_KEY', None)
        hikerapi._request = lambda url: self.fail('no key, no request')
        job, it = self._job('https://www.instagram.com/reel/DgWHPDcgSP3/', '203.0.113.155')
        web._run_item(job, it, 'other')
        self.assertEqual(it['state'], 'error')
        self.assertIn('restricted this post', it['error'])

    def test_last_resort_after_every_free_way_failed(self):
        extract.video_choice = lambda *a, **k: (_ for _ in ()).throw(RuntimeError('Some unknown Instagram failure'))
        job, it = self._job('https://www.instagram.com/p/LastOne1/', '203.0.113.156')
        web._run_item(job, it, 'other')
        self.assertEqual(it['state'], 'done')
        self.assertEqual(len(self.requests), 1)
        extract.video_choice = lambda *a, **k: (_ for _ in ()).throw(RuntimeError('This video is longer than 10 minutes. The free limit on this website is 10 minutes.'))
        job, it = self._job('https://www.instagram.com/p/LongOne1/', '203.0.113.157')
        web._run_item(job, it, 'other')
        self.assertEqual(it['state'], 'error')
        self.assertEqual(len(self.requests), 1)


class FormatAndSiteTest(unittest.TestCase):
    """Issues from the 33-link live test: Facebook doubles, Shorts at 360p, slow YouTube, Reddit, Vimeo,
    Dailymotion, Imgur/Flickr tunnels and Wikimedia revisions."""

    def setUp(self):
        self.saved = {
            'access': extract.access, 'probe': extract._probe, 'probe_proxy': extract.PROBE_PROXY,
            'deliver': extract._deliver, 'video_choice': extract.video_choice, 'image_urls': extract.image_urls,
            'plan': extract.plan, 'download': engine._download, 'download_info': engine.download_info,
            'open_media': web._open_media, 'cheap': web.CHEAP_LOCAL, 'res': web.RES_LOCAL,
        }
        web.JOBS.clear()
        web.SEEN.clear()
        web.DIRECT_REFUSED.clear()
        for kind in ('instagram', 'other'):
            for level in ('premium', 'free'):
                web.QUEUE[kind][level].clear()

    def tearDown(self):
        extract.access = self.saved['access']
        extract._probe = self.saved['probe']
        extract.PROBE_PROXY = self.saved['probe_proxy']
        extract._deliver = self.saved['deliver']
        extract.video_choice = self.saved['video_choice']
        extract.image_urls = self.saved['image_urls']
        extract.plan = self.saved['plan']
        engine._download = self.saved['download']
        engine.download_info = self.saved['download_info']
        web._open_media = self.saved['open_media']
        web.CHEAP_LOCAL = self.saved['cheap']
        web.RES_LOCAL = self.saved['res']
        web.DIRECT_REFUSED.clear()

    @staticmethod
    def _pick(quality, formats, platform='youtube'):
        from yt_dlp import YoutubeDL
        item = {'url': 'https://www.youtube.com/shorts/abc', 'platform': platform, 'title': '', 'error': '',
                'percent': 0, 'files': []}
        opts = engine._options(quality, '/tmp', item, [], engine._Log(item))
        info = {'id': 'abc', 'title': 't', 'extractor': 'youtube', 'extractor_key': 'Youtube',
                'webpage_url': item['url'], 'formats': [dict(f) for f in formats]}
        with YoutubeDL({'format': opts['format'], 'format_sort': opts['format_sort'], 'quiet': True,
                        'no_warnings': True, 'simulate': True, 'skip_download': True}) as ydl:
            return ydl.process_ie_result(info, download=False)['format_id']

    def _ladder(self, vertical):
        def fmt(fid, short, proto, ext='mp4'):
            long_side = short * 16 // 9
            width, height = (short, long_side) if vertical else (long_side, short)
            return {'format_id': fid, 'url': f'https://rr1.googlevideo.com/{fid}', 'ext': ext, 'protocol': proto,
                    'width': width, 'height': height, 'vcodec': 'avc1.4d401f', 'acodec': 'mp4a.40.2', 'tbr': short * 2}
        return [fmt('18', 360, 'https'), fmt('93', 360, 'm3u8_native'), fmt('94', 480, 'm3u8_native'),
                fmt('95', 720, 'm3u8_native'), fmt('96', 1080, 'm3u8_native')]

    def test_the_youtube_cap_is_on_the_short_side(self):
        # A Short is 720x1280 on Free, not 360x640; a landscape video stays 1280x720.
        self.assertEqual(self._pick('720', self._ladder(vertical=True)), '95')
        self.assertEqual(self._pick('720', self._ladder(vertical=False)), '95')
        # Premium keeps the same rule one step up.
        self.assertEqual(self._pick('1080', self._ladder(vertical=True)), '96')
        self.assertEqual(self._pick('1080', self._ladder(vertical=False)), '96')
        # At the same size the plain https file beats HLS (no server merge, no tunnel of pieces).
        self.assertEqual(self._pick('360', self._ladder(vertical=True)), '18')
        # Other sites use the same short-side cap.
        self.assertIn('[aspect_ratio<1][width<=?720]', engine.capped_format(720, missing_ok=True))

    FLICKR_PHOTO = 'https://www.flickr.com/photos/dennisfox/55699007522/'
    FLICKR_VIDEO = 'https://www.flickr.com/photos/nasa2explore/52508738666/'

    def _fake_gallery_dl(self, urls, seen=None):
        class Result:
            stdout = '\n'.join(urls) + '\n'
        def run(cmd, **kwargs):
            if seen is not None:
                seen.append(cmd)
            return Result()
        return run

    def test_flickr_photo_is_read_with_gallery_dl_when_yt_dlp_fails_502(self):
        seen = []
        got = extract._flickr_plan(self.FLICKR_PHOTO, 'socks5://127.0.0.1:40001',
                                   run=self._fake_gallery_dl(['https://live.staticflickr.com/65535/55699007522_085550d841_h.jpg'], seen))
        self.assertEqual([a['upstream'] for a in got['assets']],
                         ['https://live.staticflickr.com/65535/55699007522_085550d841_h.jpg'])
        self.assertTrue(got['assets'][0]['name'].endswith('.jpg'))
        self.assertIn('--proxy', seen[0])
        self.assertIn('socks5://127.0.0.1:40001', seen[0])
        self.assertIsNone(extract._flickr_plan('https://example.com/a', run=self._fake_gallery_dl(['https://x/a.jpg'])))

    def test_flickr_video_keeps_only_the_mp4_and_the_ipv6_address_is_passed(self):
        seen = []
        video = 'https://live.staticflickr.com/video/52508738666/ffa3bac8fb/720p.mp4?s=abc'
        got = extract._flickr_plan(self.FLICKR_VIDEO, source_address='2001:db8::1',
                                   run=self._fake_gallery_dl(['https://live.staticflickr.com/x_b.jpg', video], seen))
        self.assertEqual([a['upstream'] for a in got['assets']], [video])
        self.assertIn('--source-address', seen[0])
        self.assertNotIn('--proxy', seen[0])

    def test_flickr_plan_none_when_nothing_is_found(self):
        self.assertIsNone(extract._flickr_plan(self.FLICKR_PHOTO, run=self._fake_gallery_dl([])))

    def _plan_flickr(self, url, quality, photos_too, urls):
        def boom(*a, **k):
            raise RuntimeError('ERROR: [Flickr] 1: Unable to download JSON metadata: HTTP Error 502: Bad Gateway')
        extract.video_choice = boom
        extract.image_urls = lambda *a, **k: []
        extract._deliver = lambda asset, page, proxy=None: 'direct'
        real = extract._flickr_plan
        extract._flickr_plan = lambda u, proxy=None, source_address=None, **kw: real(
            u, proxy, source_address, run=self._fake_gallery_dl(urls))
        try:
            return ORIG_PLAN(url, quality, photos_too)
        finally:
            extract._flickr_plan = real

    def test_flickr_photo_works_in_video_mode_and_auto_mode(self):
        photo = 'https://live.staticflickr.com/65535/55699007522_085550d841_h.jpg'
        for photos_too in (False, True):
            got = self._plan_flickr(self.FLICKR_PHOTO, '720', photos_too, [photo])
            self.assertEqual([a['upstream'] for a in got['assets']], [photo])

    def test_flickr_video_is_delivered_when_yt_dlp_fails(self):
        video = 'https://live.staticflickr.com/video/52508738666/ffa3bac8fb/720p.mp4?s=abc'
        got = self._plan_flickr(self.FLICKR_VIDEO, '720', True, [video])
        self.assertEqual([a['upstream'] for a in got['assets']], [video])

    def test_flickr_audio_mode_and_other_sites_still_report_the_error(self):
        with self.assertRaises(RuntimeError):
            self._plan_flickr(self.FLICKR_VIDEO, 'audio', False, ['https://live.staticflickr.com/video/1/a/720p.mp4'])
        with self.assertRaises(RuntimeError):
            self._plan_flickr('https://vimeo.com/123456789', '720', True, ['https://live.staticflickr.com/x.jpg'])

    def test_vimeo_links_use_the_public_player(self):
        self.assertEqual(engine.ytdlp_url('https://vimeo.com/1235251718'), 'https://player.vimeo.com/video/1235251718')
        self.assertEqual(engine.ytdlp_url('https://vimeo.com/channels/staffpicks/1235251718'),
                         'https://player.vimeo.com/video/1235251718')
        self.assertEqual(engine.ytdlp_url('https://vimeo.com/123456/abcdef1234'),
                         'https://player.vimeo.com/video/123456?h=abcdef1234')
        self.assertEqual(engine.ytdlp_url('https://vimeo.com/showcase/42'), 'https://vimeo.com/showcase/42')
        self.assertEqual(engine.ytdlp_url('https://www.youtube.com/watch?v=x'), 'https://www.youtube.com/watch?v=x')

    def test_youtube_only_retries_other_clients_for_a_client_problem(self):
        item = {'platform': 'youtube'}
        self.assertTrue(engine.youtube_retry_clients(item, RuntimeError('Playback on other websites has been disabled')))
        self.assertFalse(engine.youtube_retry_clients(item, RuntimeError("Sign in to confirm you\u2019re not a bot")))
        self.assertFalse(engine.youtube_retry_clients(dict(item, yt_clients=['mweb']), RuntimeError('x')))
        self.assertFalse(engine.youtube_retry_clients({'platform': 'vimeo'}, RuntimeError('x')))

    def _fake_ytdlp(self, info):
        import yt_dlp

        class Jar:
            def get_cookie_header(self, url):
                return ''

        class Fake:
            def __init__(self, opts):
                self.cookiejar = Jar()

            def __enter__(self):
                return self

            def __exit__(self, *a):
                return False

            def extract_info(self, url, download=False, process=True):
                return {'raw': True, 'url_seen': url}

            def process_ie_result(self, raw, download=False):
                return info

        real = yt_dlp.YoutubeDL
        yt_dlp.YoutubeDL = Fake
        self.addCleanup(setattr, yt_dlp, 'YoutubeDL', real)

    def test_facebook_gives_one_file_hd_first(self):
        self._fake_ytdlp({'title': 'reel', 'formats': [
            {'format_id': 'sd', 'url': 'https://video.fbcdn.net/sd.mp4', 'protocol': 'https'},
            {'format_id': 'hd', 'url': 'https://video.fbcdn.net/hd.mp4', 'protocol': 'https'},
        ]})
        title, medias, server, meta = extract.video_choice('https://www.facebook.com/reel/587352057218646/', '720')
        self.assertEqual([m['format_id'] for m in medias], ['hd'])
        self.assertFalse(server)
        self._fake_ytdlp({'title': 'reel', 'formats': [
            {'format_id': 'sd', 'url': 'https://video.fbcdn.net/sd.mp4', 'protocol': 'https'}]})
        title, medias, server, meta = extract.video_choice('https://www.facebook.com/reel/1/', '720')
        self.assertEqual([m['format_id'] for m in medias], ['sd'])

    def test_an_hls_only_video_is_saved_on_the_server_with_its_lookup(self):
        # YouTube above 360p and Dailymotion only offer HLS; that used to end as "Nothing to download".
        self._fake_ytdlp({'title': 'clip', 'format_id': '95', 'ext': 'mp4', 'protocol': 'm3u8_native',
                          'url': 'https://manifest.googlevideo.com/x/index.m3u8', 'vcodec': 'avc1', 'acodec': 'mp4a',
                          'duration': 30, 'formats': []})
        title, medias, server, meta = extract.video_choice('https://www.dailymotion.com/video/x8jq4o2', '720')
        self.assertEqual(medias, [])
        self.assertTrue(server)
        self.assertEqual(meta['info'], {'raw': True, 'url_seen': 'https://www.dailymotion.com/video/x8jq4o2'})

    def test_reddit_embed_gives_the_packaged_mp4_under_the_cap(self):
        packed = json.dumps({'playbackMp4s': {'duration': 6, 'permutations': [
            {'source': {'url': 'https://packaged-media.redd.it/abc/pb/m2-res_360p.mp4?s=1',
                        'dimensions': {'width': 360, 'height': 640}}},
            {'source': {'url': 'https://packaged-media.redd.it/abc/pb/m2-res_1280p.mp4?s=2',
                        'dimensions': {'width': 720, 'height': 1280}}},
            {'source': {'url': 'https://packaged-media.redd.it/abc/pb/m2-res_1920p.mp4?s=3',
                        'dimensions': {'width': 1080, 'height': 1920}}},
        ]}})
        import html as htmllib
        body = (f'<h1 class="x">Of a rocket &amp; more</h1><shreddit-player packaged-media-json="'
                f'{htmllib.escape(packed)}"></shreddit-player>')
        found = extract.parse_reddit_embed(body, '720')
        self.assertEqual(found['title'], 'Of a rocket & more')
        self.assertEqual(found['medias'], ['https://packaged-media.redd.it/abc/pb/m2-res_1280p.mp4?s=2'])
        self.assertTrue(extract.parse_reddit_embed(body, '1080')['medias'][0].split('?')[0].endswith('res_1920p.mp4'))
        self.assertEqual(extract.parse_reddit_embed('<h1>text post</h1>', '720')['medias'], [])
        self.assertTrue(extract.REDDIT_POST_RE.match('https://www.reddit.com/r/space/comments/1sa0605/core_stage/'))
        self.assertFalse(extract.REDDIT_POST_RE.match('https://www.reddit.com/r/space/'))

    def test_reddit_text_post_gets_an_accurate_message(self):
        real = extract.reddit_embed
        extract.reddit_embed = lambda url, quality, proxy=None: {
            'title': 't', 'medias': [], 'duration': 0, 'kind': 'text', 'link_url': '', 'removed': False}
        real_choice = extract.video_choice
        extract.video_choice = lambda *a, **k: (_ for _ in ()).throw(RuntimeError('Account authentication is required'))
        try:
            with self.assertRaisesRegex(RuntimeError, 'text only'):
                ORIG_PLAN('https://www.reddit.com/r/space/comments/1sa0605/x/', '720', False)
        finally:
            extract.reddit_embed = real
            extract.video_choice = real_choice

    def test_reddit_embed_reads_images_and_galleries(self):
        import html as htmllib
        context = htmllib.escape(json.dumps({'post': {
            'id': 't3_abc', 'type': 'image', 'url': 'https://i.redd.it/moon.jpeg', 'nsfw': False}}))
        body = f'<h1>Moonlight</h1><a data-faceplate-tracking-context="{context}"></a>'
        found = extract.parse_reddit_embed(body, '720')
        self.assertEqual(found['title'], 'Moonlight')
        self.assertEqual(found['medias'], ['https://i.redd.it/moon.jpeg'])
        self.assertEqual(found['kind'], 'image')
        first = htmllib.escape(json.dumps({'post': {'type': 'gallery', 'url': 'https://i.redd.it/one.png'}}))
        body = (
            f'<h1>A gallery</h1><a data-faceplate-tracking-context="{first}"></a>'
            'https://i.redd.it/two.jpg'
        )
        found = extract.parse_reddit_embed(body, '720')
        self.assertEqual(found['kind'], 'gallery')
        self.assertEqual(found['medias'], ['https://i.redd.it/one.png', 'https://i.redd.it/two.jpg'])
        link_ctx = htmllib.escape(json.dumps({'post': {
            'type': 'link', 'url': 'https://news.example.com/story'}}))
        found = extract.parse_reddit_embed(
            f'<h1>A story</h1><a data-faceplate-tracking-context="{link_ctx}"></a>', '720')
        self.assertEqual(found['medias'], [])
        self.assertIn('another site', extract._reddit_empty_message(found))
        removed_ctx = htmllib.escape(json.dumps({'post': {
            'type': 'link', 'url': 'https://www.reddit.com/r/space/comments/abc/removed_by_moderator/'}}))
        found = extract.parse_reddit_embed(
            f'<h1></h1><a data-faceplate-tracking-context="{removed_ctx}"></a>', '720')
        self.assertIn('removed', extract._reddit_empty_message(found))
        # Preview copies of the same i.redd.it file collapse to one URL.
        preview = (
            'https://preview.redd.it/moonlight-reflecting-off-the-amazon-river-seen-from-the-v0-57ee6os2c4vh1.jpeg?width=640 '
            'https://preview.redd.it/moonlight-reflecting-off-the-amazon-river-seen-from-the-v0-57ee6os2c4vh1.jpeg?width=1080'
        )
        ctx = htmllib.escape(json.dumps({'post': {
            'type': 'image', 'url': 'https://i.redd.it/57ee6os2c4vh1.jpeg'}}))
        body = f'<h1>Moonlight</h1><a data-faceplate-tracking-context="{ctx}"></a>{preview}'
        found = extract.parse_reddit_embed(body, '720')
        self.assertEqual(found['medias'], ['https://i.redd.it/57ee6os2c4vh1.jpeg'])

    def test_titles_are_taken_from_the_page_url_when_missing(self):
        self.assertEqual(
            extract.title_from_url('https://commons.wikimedia.org/wiki/File:The_Earth_seen_from_Apollo_17.jpg'),
            'The Earth seen from Apollo 17.jpg')
        self.assertTrue(extract.title_from_url('https://i.imgur.com/hw2OUTi.mp4').startswith('Imgur '))
        self.assertEqual(extract.title_from_url('https://www.flickr.com/photos/nasa/12345/'), 'Flickr 12345')
        self.assertEqual(
            extract.title_from_url('https://www.pinterest.com/pin/142567144449081155/'),
            'Pinterest pin 142567144449081155')
        self.assertEqual(
            extract._human_title('', 'https://i.imgur.com/abc.jpg', [{'name': 'abc.jpg'}]),
            'Imgur abc')
        self.assertEqual(extract._human_title('A real title', 'https://i.imgur.com/abc.jpg'), 'A real title')
        long_fb = ('https://video.xx.fbcdn.net/v/t42.1790-2/'
                   'AQNTlwl3u1VcwMtkGFpD2B0OjOH9z9_AKbdrx1FtJyo8Vb4A1tWHjW3k6PvFwJ21LVvYMG_rOw6CMy1OvzZ51p4Krpuu0V50xqnbVaEbOvl8XA.mp4')
        self.assertEqual(extract._name_from_url(long_fb, 1, 'mp4'), 'facebook-01.mp4')
        long_ig = 'https://scontent.cdninstagram.com/v/t51.2885-15/31415926535897932384626433832795_n.jpg'
        self.assertEqual(extract._name_from_url(long_ig, 2, 'jpg'), 'instagram-02.jpg')
        self.assertEqual(
            extract._name_from_url('https://upload.wikimedia.org/wikipedia/commons/9/97/The_Earth_seen_from_Apollo_17.jpg', 1, 'jpg'),
            'The_Earth_seen_from_Apollo_17.jpg')

    def test_friendly_keeps_our_sentences_and_explains_vimeo_and_size_caps(self):
        reddit = 'This Reddit post is a link to another site, not a downloadable video or image.'
        self.assertEqual(engine.friendly(reddit), reddit)
        # The old wording mentioned "logged-in" and used to be rewritten as a login error.
        self.assertEqual(
            engine.friendly('This Reddit post has pictures, but they could not be downloaded.'),
            'This Reddit post has pictures, but they could not be downloaded.')
        self.assertEqual(
            engine.friendly('This Facebook live video has ended and no downloadable file was published.'),
            'This Facebook live video has ended and no downloadable file was published.')
        self.assertEqual(
            engine.friendly('ERROR: [vimeo] 123: Unable to download JSON metadata: HTTP Error 401: Unauthorized'),
            'This video is private or password-protected. Only public videos can be downloaded.')
        self.assertEqual(
            engine.friendly('This batch reached the free 3 GB size limit. Split the links into a smaller job.'),
            'This batch reached the free 3 GB size limit. Split the links into a smaller job.')

    def test_facebook_falls_back_to_other_formats_or_an_ended_live_message(self):
        self._fake_ytdlp({'title': 'ended live', 'was_live': True, 'formats': [
            {'format_id': 'progressive_720', 'url': 'https://video.fbcdn.net/live.mp4', 'protocol': 'https',
             'height': 720, 'ext': 'mp4', 'vcodec': 'avc1', 'acodec': 'mp4a'},
        ]})
        title, medias, server, meta = extract.video_choice('https://www.facebook.com/watch/?v=1', '720')
        self.assertEqual(title, 'ended live')
        self.assertEqual(medias[0]['url'], 'https://video.fbcdn.net/live.mp4')
        self.assertFalse(server)
        self._fake_ytdlp({'title': 'NASA Science Live', 'was_live': True, 'live_status': 'was_live', 'formats': []})
        with self.assertRaisesRegex(RuntimeError, 'ended and no downloadable file'):
            extract.video_choice('https://www.facebook.com/NASA/videos/nasa-science-live/1', '720')

    def test_pinterest_page_picks_an_original_image_or_a_720_mp4(self):
        body = (
            'https://i.pinimg.com/236x/bb/a1/e7/bba1e7fb6fe37433e1314ad3cf4e3434.jpg '
            'https://i.pinimg.com/originals/bb/a1/e7/bba1e7fb6fe37433e1314ad3cf4e3434.jpg '
            'https://i.pinimg.com/736x/bb/a1/e7/bba1e7fb6fe37433e1314ad3cf4e3434.jpg'
        )
        self.assertEqual(
            extract._pinterest_images(body),
            ['https://i.pinimg.com/originals/bb/a1/e7/bba1e7fb6fe37433e1314ad3cf4e3434.jpg'])
        videos = (
            'https://v1.pinimg.com/videos/iht/hevcMp4V3/a5/b8/1c/a5b81cf1bc68541b1a38dfecf537f270_720w.mp4 '
            'https://v1.pinimg.com/videos/iht/expMp4/a5/b8/1c/a5b81cf1bc68541b1a38dfecf537f270_720w.mp4 '
            'https://v1.pinimg.com/videos/iht/expMp4/a5/b8/1c/a5b81cf1bc68541b1a38dfecf537f270_540w.mp4'
        )
        self.assertEqual(
            extract._pinterest_videos(videos, '720'),
            ['https://v1.pinimg.com/videos/iht/expMp4/a5/b8/1c/a5b81cf1bc68541b1a38dfecf537f270_720w.mp4'])

    def test_a_facebook_no_formats_error_becomes_the_ended_live_message(self):
        self.assertTrue(extract._facebook_no_formats('ERROR: [Facebook] 123: No video formats found!'))
        real = extract.video_choice
        extract.video_choice = lambda *a, **k: (_ for _ in ()).throw(RuntimeError('ERROR: [Facebook] 1: No video formats found!'))
        extract.image_urls = lambda *a, **k: []
        try:
            with self.assertRaisesRegex(RuntimeError, 'ended and no downloadable file'):
                ORIG_PLAN('https://www.facebook.com/NASA/videos/nasa-science-live/1', '720', False)
        finally:
            extract.video_choice = real

    def test_unreadable_files_on_the_same_cdn_are_dropped_individually(self):
        extract.PROBE_PROXY = None

        def deliver(asset, page_url, proxy=None):
            if asset['upstream'].endswith('bad.png'):
                asset['refused'] = 403
                return None
            return 'link'

        extract._deliver = deliver
        kept = extract._readable([
            {'upstream': 'https://i.pinimg.com/originals/aa/bb/cc/good.png'},
            {'upstream': 'https://i.pinimg.com/originals/dd/ee/ff/bad.png'},
        ], 'https://www.pinterest.com/pin/1/')
        self.assertEqual([a['upstream'] for a in kept], ['https://i.pinimg.com/originals/aa/bb/cc/good.png'])
        self.assertEqual(kept[0]['delivery'], 'link')

    def test_imgur_tunnel_files_are_not_marked_done_when_a_full_get_fails(self):
        def probe(url, headers=None, proxy=None, timeout=20, use_range=True):
            if use_range:
                return 206, False, True
            return 502, False, False
        extract._probe = probe
        extract.access = lambda url, timeout=20: (False, False)
        extract.PROBE_PROXY = None
        with self.assertRaisesRegex(RuntimeError, 'HTTP 502'):
            extract._readable([{'upstream': 'https://i.imgur.com/hw2OUTi.mp4'}], 'https://i.imgur.com/hw2OUTi.mp4')

    def test_wikimedia_old_revisions_are_dropped(self):
        self.assertTrue(extract._old_revision(
            'https://upload.wikimedia.org/wikipedia/commons/archive/9/97/20200925203543%21The_Earth.jpg'))
        self.assertFalse(extract._old_revision('https://upload.wikimedia.org/wikipedia/commons/9/97/The_Earth.jpg'))

    def test_delivery_for_refused_picture_cdns(self):
        calls = []
        extract.access = lambda url, timeout=20: calls.append(('access', url)) or (False, False)
        # A googlevideo address from a proxy lookup goes straight to the tunnel, no probe at all.
        asset = {'upstream': 'https://rr1.googlevideo.com/videoplayback?ip=1.2.3.4'}
        self.assertEqual(extract._deliver(asset, 'https://www.youtube.com/watch?v=x', 'http://proxy:9'), 'tunnel')
        self.assertEqual(calls, [])
        # Flickr: refused plainly, served with an image Accept and a Referer -> tunnel with those headers.
        extract._probe = lambda url, headers=None, proxy=None, timeout=20: (200, True, True) if headers and not proxy else (429, False, False)
        asset = {'upstream': 'https://live.staticflickr.com/1/2_o.jpg'}
        self.assertEqual(extract._deliver(asset, 'https://www.flickr.com/photos/x/2/'), 'tunnel')
        self.assertEqual(asset['headers']['Referer'], 'https://www.flickr.com/')
        # Imgur: this address gets 429 every way; a 1 KB check through the cheap proxy shows a CORS file.
        extract.PROBE_PROXY = 'http://cheap:9'
        extract._probe = lambda url, headers=None, proxy=None, timeout=20: (200, True, True) if proxy else (429, False, False)
        asset = {'upstream': 'https://i.imgur.com/a.jpg'}
        self.assertEqual(extract._deliver(asset, 'https://i.imgur.com/a.jpg'), 'direct')
        self.assertTrue(asset['proxy_ok'])
        # Nothing reads it: the post is an error, not "done" with a link that fails.
        extract._probe = lambda url, headers=None, proxy=None, timeout=20: (429, False, False)
        with self.assertRaisesRegex(RuntimeError, 'HTTP 429'):
            extract._readable([{'upstream': 'https://i.imgur.com/b.jpg'}], 'https://i.imgur.com/b.jpg')

    def test_a_proxy_checked_file_is_tunnelled_through_the_cheap_proxy(self):
        saved_first = web.PROXY_FIRST_PLATFORMS
        web.PROXY_FIRST_PLATFORMS = {'instagram', 'youtube'}   # these proxy mechanics are tested on a proxy-first platform
        self.addCleanup(setattr, web, 'PROXY_FIRST_PLATFORMS', saved_first)
        web.CHEAP_LOCAL = 'http://cheap.example:9'
        calls = []

        class Resp:
            pass

        def opener(url, proxy=None, timeout=60, headers=None):
            calls.append(proxy)
            if proxy is None:
                raise urllib.error.HTTPError(url, 429, 'Too Many Requests', None, None)
            return Resp()

        web._open_media = opener
        jid = web.new_job('https://i.imgur.com/a.jpg', '720', '203.0.113.201')
        job = web.JOBS[jid]
        it = job['items'][0]
        asset = {'name': 'a.jpg', 'upstream': 'https://i.imgur.com/a.jpg', 'delivery': 'tunnel', 'proxy_ok': True}
        self.assertIsInstance(web.open_for_tunnel(job, it, asset), Resp)
        self.assertEqual(calls, [None, 'http://cheap.example:9'])
        self.assertEqual(it['proxy_media'], 'cheap')

    def test_youtube_tries_a_fresh_ipv6_address_first_then_the_cheap_proxy(self):
        web.CHEAP_LOCAL = 'http://cheap.example:9'
        web.RES_LOCAL = ''
        steps = []
        addresses = iter(['2001:db8::1:1', '2001:db8::2:2', '2001:db8::3:3'])
        saved_pick = web.ipv6pool.pick
        web.ipv6pool.pick = lambda: next(addresses)
        self.addCleanup(setattr, web.ipv6pool, 'pick', saved_pick)

        def plan(url, quality, photos_too, proxy=None, cookies=None, match_filter=None, source_address=None, notes=None):
            steps.append((proxy, source_address))
            if proxy is None:
                raise RuntimeError("ERROR: [youtube] x: Sign in to confirm you\u2019re not a bot")
            return {'title': 't', 'delivery': 'tunnel', 'reason': '',
                    'assets': [{'name': 'a.mp4', 'upstream': 'https://rr1.googlevideo.com/a', 'delivery': 'tunnel'}]}

        extract.plan = plan
        jid = web.new_job('https://www.youtube.com/watch?v=aaaaaaaaaaa\nhttps://www.youtube.com/watch?v=bbbbbbbbbbb',
                          '720', '203.0.113.202')
        job = web.JOBS[jid]
        first, second = job['items']
        web._run_item(job, first, 'other')       # a fresh IPv6 address: bot check, so the server's own address is next
        self.assertEqual(first['state'], 'queued')
        self.assertEqual(first.get('proxy_tier'), 'direct')
        web._run_item(job, first, 'other')       # the server's own address (no rotated source): bot check again
        self.assertEqual(first.get('proxy_tier'), 'cheap')
        web._run_item(job, first, 'other')
        self.assertEqual(first['state'], 'done')
        self.assertEqual(first.get('routes'), ['ipv6', 'direct', 'cheap'])
        web._run_item(job, second, 'other')      # the next link still tries this server first, on a new address
        self.assertEqual(steps[:3], [(None, '2001:db8::1:1'), (None, None), ('http://cheap.example:9', None)])
        self.assertEqual(steps[3], (None, '2001:db8::2:2'))
        self.assertFalse(web._direct_refused('youtube'))

    def test_a_server_video_reuses_its_lookup_through_the_proxy(self):
        saved_first = web.PROXY_FIRST_PLATFORMS
        web.PROXY_FIRST_PLATFORMS = {'instagram', 'youtube'}   # these proxy mechanics are tested on a proxy-first platform
        self.addCleanup(setattr, web, 'PROXY_FIRST_PLATFORMS', saved_first)
        web.CHEAP_LOCAL = 'http://cheap.example:9'
        steps = []

        def plan(url, quality, photos_too, proxy=None, cookies=None, match_filter=None, **_kw):
            return {'title': 't', 'delivery': 'server', 'assets': [], 'reason': 'merge', 'info': {'id': 'saved'}}

        def download_info(item, quality, folder, info, overrides=None):
            steps.append(('saved', info['id'], (overrides or {}).get('proxy'),
                          (overrides or {}).get('concurrent_fragment_downloads')))
            path = os.path.join(folder, 'clip.mp4')
            with open(path, 'wb') as handle:
                handle.write(b'video-bytes')
            item['files'] = [path]

        extract.plan = plan
        engine.download_info = download_info
        engine._download = lambda *a, **k: self.fail('no second lookup')
        jid = web.new_job('https://www.youtube.com/watch?v=ddddddddddd', '720', '203.0.113.204')
        job = web.JOBS[jid]
        it = job['items'][0]
        it['proxy_tier'] = 'cheap'
        web._run_item(job, it, 'other')
        self.assertEqual(it['state'], 'done')
        # Straight through the proxy (the direct try is known to fail), many pieces at once.
        self.assertEqual(steps, [('saved', 'saved', 'http://cheap.example:9', web.PROXY_FRAGMENT_THREADS)])
        self.assertNotIn('info', it)
        self.assertNotIn('info', web.CACHE._items.get(next(iter(web.CACHE._items), ''), {}) or {})



class Dec3FixesTest(unittest.TestCase):
    def test_zero_width_characters_are_stripped_from_pasted_links(self):
        links = engine.links_in('https://vm.tiktok.com/ZGd4r7yDU/\u2060 https://example.com/a\u200b\ufeff')
        self.assertEqual(links, ['https://vm.tiktok.com/ZGd4r7yDU/', 'https://example.com/a'])

    def test_tiktok_short_links_are_recognised(self):
        self.assertTrue(engine.is_tiktok_short('https://vm.tiktok.com/ZGd4r7yDU/'))
        self.assertTrue(engine.is_tiktok_short('https://vt.tiktok.com/ZS123/'))
        self.assertTrue(engine.is_tiktok_short('https://www.tiktok.com/t/ZT123/'))
        self.assertFalse(engine.is_tiktok_short('https://www.tiktok.com/@a/video/1'))
        self.assertEqual(engine.resolve_tiktok_short('https://example.com/x'), 'https://example.com/x')

    def test_ip_is_hashed_never_logged_raw(self):
        import io, contextlib
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            web.log_event('job_created', job='a', visitor=web.ip_hash('203.0.113.9'))
        out = buf.getvalue()
        self.assertTrue(out.startswith('evt '))
        self.assertNotIn('203.0.113.9', out)
        self.assertEqual(web.ip_hash('203.0.113.9'), web.ip_hash('203.0.113.9'))
        self.assertNotEqual(web.ip_hash('203.0.113.9'), web.ip_hash('203.0.113.10'))

    def test_empty_erome_page_is_retried_through_the_proxy(self):
        self.assertTrue(web._empty_for_visitors({'url': 'https://www.erome.com/a/x'}, 'Nothing to download was found in this post.'))
        self.assertFalse(web._empty_for_visitors({'url': 'https://example.com/a'}, 'Nothing to download was found in this post.'))
        self.assertTrue(web._empty_for_visitors({'url': 'https://imgur.com/gallery/abc'}, 'Nothing to download was found in this post.'))
        self.assertTrue(web._empty_for_visitors({'url': 'https://imgur.com/gallery/abc'}, 'ERROR: [Imgur] abc: abc is not a video or animated image'))
        self.assertFalse(web._empty_for_visitors({'url': 'https://example.com/a'}, 'ERROR: [Imgur] abc: abc is not a video or animated image'))

    def test_go_redirect_logs_via_and_returns_302(self):
        import io, contextlib
        from http.server import ThreadingHTTPServer
        jid = web.new_job('https://www.erome.com/a/x', '720', '203.0.113.210')
        job = web.JOBS[jid]
        it = job['items'][0]
        it['state'] = 'done'
        it['assets'] = [{'name': 'a.mp4', 'upstream': 'https://cdn.example/a.mp4', 'delivery': 'link'}]
        web._publish_assets(job, it)
        self.assertTrue(it['links'][0]['url'].startswith('/go/'))
        httpd = ThreadingHTTPServer(('127.0.0.1', 0), web.H)
        port = httpd.server_address[1]
        threading.Thread(target=httpd.serve_forever, daemon=True).start()
        buf = io.StringIO()
        try:
            with contextlib.redirect_stdout(buf):
                req = urllib.request.Request(
                    f"http://127.0.0.1:{port}/go/{jid}/0/0", method='GET',
                    headers={'Origin': 'https://bulkmediadownloader.com'})

                class NoFollow(urllib.request.HTTPRedirectHandler):
                    def redirect_request(self, req, fp, code, msg, headers, newurl):
                        raise urllib.error.HTTPError(req.full_url, code, msg, headers, fp)

                opener = urllib.request.build_opener(NoFollow)
                try:
                    opener.open(req, timeout=5)
                    self.fail('expected 302')
                except urllib.error.HTTPError as e:
                    self.assertEqual(e.code, 302)
                    self.assertEqual(e.headers['Location'], 'https://cdn.example/a.mp4')
        finally:
            httpd.shutdown()
        out = buf.getvalue()
        self.assertIn('"e":"hit"', out)
        self.assertIn('"via":"go"', out)
        self.assertNotIn('TypeError', out)
        self.assertNotIn('203.0.113.210', out)

    def test_log_event_rejects_kind_kwarg_at_the_old_call_site_shape(self):
        # The previous /go/ bug was log_event('hit', kind='go', ...): TypeError at the call site.
        with self.assertRaises(TypeError):
            web.log_event('hit', kind='go', job='x')

    def test_cookies_file_is_mode_600(self):
        with tempfile.NamedTemporaryFile(delete=False) as fh:
            path = fh.name
            fh.write(b'# Netscape HTTP Cookie File\n')
        os.chmod(path, 0o644)
        try:
            self.assertTrue(web.harden_cookies_file(path))
            self.assertEqual(stat.S_IMODE(os.stat(path).st_mode), 0o600)
        finally:
            os.remove(path)

    def test_flaky_proxy_media_retries_then_uses_residential(self):
        saved_first = web.PROXY_FIRST_PLATFORMS
        web.PROXY_FIRST_PLATFORMS = {'instagram', 'youtube'}   # these proxy mechanics are tested on a proxy-first platform
        self.addCleanup(setattr, web, 'PROXY_FIRST_PLATFORMS', saved_first)
        web.CHEAP_LOCAL = 'http://cheap.example:9'
        web.RES_LOCAL = 'http://residential.example:9'
        steps = []

        def plan(url, quality, photos_too, proxy=None, cookies=None, match_filter=None, **_kw):
            steps.append(('extract', proxy))
            return {'title': 't', 'delivery': 'server', 'assets': [], 'reason': 'merge', 'info': {'id': proxy or 'none'}}

        def download_info(item, quality, folder, info, overrides=None):
            proxy = (overrides or {}).get('proxy')
            steps.append(('saved', proxy, info['id']))
            raise RuntimeError('ERROR: unable to download video data: [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: self-signed certificate in certificate chain (_ssl.c:1035)')

        def download(item, quality, folder, overrides=None):
            proxy = (overrides or {}).get('proxy')
            steps.append(('media', proxy))
            if proxy == 'http://cheap.example:9':
                raise RuntimeError('ERROR: The downloaded file is empty')
            if proxy != 'http://residential.example:9':
                raise RuntimeError('HTTP Error 403: Forbidden')
            path = os.path.join(folder, 'clip.mp4')
            with open(path, 'wb') as handle:
                handle.write(b'video-bytes')
            item['files'] = [path]

        extract.plan = plan
        saved = engine.download_info, engine._download, web.CHEAP_LOCAL, web.RES_LOCAL
        engine.download_info = download_info
        engine._download = download
        try:
            jid = web.new_job('https://www.youtube.com/watch?v=eeeeeeeeeee', '720', '203.0.113.211')
            job = web.JOBS[jid]
            it = job['items'][0]
            web._run_item(job, it, 'other')
            self.assertEqual(it['state'], 'done')
            self.assertEqual(it.get('proxy_extract'), 'residential')
            self.assertEqual(it.get('proxy_media'), 'residential')
            self.assertNotIn(('extract', None), steps)
            self.assertIn(('extract', 'http://cheap.example:9'), steps)
            self.assertIn(('extract', 'http://residential.example:9'), steps)
            self.assertIn(('media', 'http://residential.example:9'), steps)
        finally:
            engine.download_info, engine._download, web.CHEAP_LOCAL, web.RES_LOCAL = saved

    def test_file_logs_write_evt_lines_without_raw_ips(self):
        import io, contextlib
        folder = tempfile.mkdtemp()
        try:
            saved_out, saved_err = __import__('sys').stdout, __import__('sys').stderr
            __import__('sys').stdout, __import__('sys').stderr = io.StringIO(), io.StringIO()
            # Re-wrap fresh streams (start_file_logs is a no-op if a tee is already installed).
            from importlib import reload
            # Don't reload web; call the tee directly.
            tee_dir = web.start_file_logs(folder, keep_days=14)
            self.assertEqual(tee_dir, folder)
            web.log_event('job_created', job='abcd', visitor=web.ip_hash('198.51.100.9'))
            __import__('sys').stdout.flush()
            path = os.path.join(folder, 'api.log')
            data = Path(path).read_text() if False else open(path, encoding='utf-8').read()
            self.assertIn('"e":"job_created"', data)
            self.assertNotIn('198.51.100.9', data)
        finally:
            __import__('sys').stdout, __import__('sys').stderr = saved_out, saved_err
            shutil.rmtree(folder, ignore_errors=True)


def _tt(ident, height=None, vcodec='h264', note=None, tbr=1000, acodec='aac', **extra):
    fmt = {'format_id': ident, 'url': 'https://v16.example/' + ident, 'ext': 'mp4', 'vcodec': vcodec, 'acodec': acodec,
           'height': height and int(height * 16 / 9), 'width': height, 'format_note': note, 'protocol': 'https',
           'tbr': tbr, 'quality': 1}
    fmt.update(extra)
    return fmt


TT_AUDIO = {'format_id': 'audio', 'url': 'https://v16.example/a', 'ext': 'mp3', 'vcodec': 'none', 'acodec': 'mp3',
            'protocol': 'https'}
# What yt-dlp's TikTok web extractor really lists: one labelled watermarked copy, clean files with NO label.
TT_DOWNLOAD = _tt('download', None, note='watermarked', tbr=None, preference=-2)
TT_NORMAL = [TT_AUDIO, TT_DOWNLOAD, _tt('bytevc1_540p_1-0', 576, 'h265'), _tt('h264_720p_2-0', 720),
             _tt('bytevc1_720p_3-0', 720, 'h265'), _tt('bytevc1_1080p_4-0', 1080, 'h265')]
TT_LOW_H264 = [TT_AUDIO, TT_DOWNLOAD, _tt('h264_540p_1-0', 576), _tt('bytevc1_720p_2-0', 720, 'h265'),
               _tt('bytevc1_1080p_3-0', 1080, 'h265')]


def tt_pick(formats, spec=None):
    """Run yt-dlp's real format selection, offline, on a TikTok-shaped list."""
    from yt_dlp import YoutubeDL
    info = {'id': '1', 'title': 't', 'extractor': 'TikTok', 'ext': 'mp4', 'webpage_url': 'https://www.tiktok.com/@a/video/1',
            'formats': [dict(f) for f in formats]}
    with YoutubeDL({'format': spec or engine.tiktok_format_selector, 'quiet': True, 'no_warnings': True,
                    'format_sort': ['proto:https', 'ext:mp4']}) as ydl:
        return ydl.process_video_result(info, download=False)['format_id']


class TikTokWatermarkTest(unittest.TestCase):
    OLD_SELECTOR = 'b[format_note!*=watermark][ext=mp4]/b[format_note!*=watermark]/b[ext=mp4]/b'

    def test_the_watermarked_copy_is_recognised_by_label_or_id(self):
        self.assertTrue(engine.tiktok_watermarked(TT_DOWNLOAD))
        self.assertTrue(engine.tiktok_watermarked({'format_id': 'download_addr', 'format_note': 'Download video'}))
        self.assertTrue(engine.tiktok_watermarked({'format_id': 'x', 'format_note': 'Download video, watermarked'}))
        self.assertFalse(engine.tiktok_watermarked(_tt('play')))
        self.assertFalse(engine.tiktok_watermarked(_tt('h264_720p_2-0')))

    def test_a_clean_file_is_picked_and_h264_wins_at_720p(self):
        self.assertEqual(tt_pick(TT_NORMAL), 'h264_720p_2-0')

    def test_a_low_h264_rung_loses_to_a_taller_hevc_one_and_never_to_the_watermark(self):
        self.assertEqual(tt_pick(TT_LOW_H264), 'bytevc1_1080p_3-0')

    def test_the_old_format_string_delivered_the_watermark_when_it_was_the_only_video(self):
        # Root cause: unlabelled clean files fail "format_note!*=watermark", and the trailing /b takes anything.
        self.assertEqual(tt_pick([TT_AUDIO, TT_DOWNLOAD], self.OLD_SELECTOR), 'download')

    def test_only_a_watermarked_video_is_an_error_not_a_silent_download(self):
        with self.assertRaises(Exception) as caught:
            tt_pick([TT_AUDIO, TT_DOWNLOAD])
        self.assertIn('only with the TikTok watermark', str(caught.exception))
        with self.assertRaises(Exception):
            tt_pick([TT_DOWNLOAD])

    def test_unplayable_and_video_only_files_are_never_chosen(self):
        formats = [TT_DOWNLOAD, _tt('bytevc2_1080p-0', 1080, 'bytevc2', note='UNPLAYABLE'),
                   _tt('hvc1_only-0', 1080, 'h265', acodec='none'), _tt('h264_540p-0', 576)]
        self.assertEqual(tt_pick(formats), 'h264_540p-0')
        with self.assertRaises(Exception):
            tt_pick([TT_DOWNLOAD, _tt('bytevc2_1080p-0', 1080, 'bytevc2', note='UNPLAYABLE')])

    def test_the_app_api_copy_without_the_flag_is_not_the_one_we_take_when_a_play_file_exists(self):
        formats = [_tt('download_addr', 576, note='Download video, watermarked'), _tt('play_addr', 720, note='Direct video')]
        self.assertEqual(tt_pick(formats), 'play_addr')

    def test_a_slideshow_with_only_its_music_still_works(self):
        self.assertEqual(tt_pick([TT_AUDIO]), 'audio')

    def test_a_slideshow_whose_music_sits_next_to_a_watermarked_copy_is_still_refused_as_video(self):
        with self.assertRaises(Exception):
            tt_pick([TT_AUDIO, TT_DOWNLOAD])

    def test_tiktok_uses_the_selector_in_both_the_lookup_and_the_server_download(self):
        item = {'url': 'https://www.tiktok.com/@a/video/1', 'platform': 'tiktok', 'title': '', 'error': '', 'percent': 0, 'files': []}
        opts = engine._options('720', '/tmp', item, [], engine._Log(item))
        self.assertIs(opts['format'], engine.tiktok_format_selector)
        audio = engine._options('audio', '/tmp', item, [], engine._Log(item))
        self.assertEqual(audio['format'], 'ba/b')

    def test_pump_logs_a_hit_event_without_raising(self):
        import io, contextlib
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            web._pump(io.BytesIO(b'abc'), io.BytesIO(), 3, kind='tunnel', job='j', n=0, i=0, visitor='v')
        line = [l for l in buf.getvalue().splitlines() if l.startswith('evt ')][-1]
        event = json.loads(line[4:])
        self.assertEqual((event['e'], event['via'], event['bytes'], event['complete']), ('hit', 'tunnel', 3, True))

    def test_the_watermark_error_is_plain_for_the_visitor_and_moves_to_the_proxy(self):
        text = engine.friendly('ERROR: ' + engine.TIKTOK_WATERMARK_MESSAGE)
        self.assertEqual(text, engine.TIKTOK_WATERMARK_MESSAGE)
        self.assertIn('watermark', text)
        self.assertTrue(web._blocked(text))
        self.assertTrue(extract.watermark_only(RuntimeError(engine.TIKTOK_WATERMARK_MESSAGE)))
        self.assertFalse(extract.watermark_only(RuntimeError('Video not available')))

    def test_lookup_refuses_a_watermarked_pick_and_does_not_fall_back_to_the_smallest_file(self):
        info = {'id': '1', 'title': 't', 'extractor': 'TikTok', 'ext': 'mp4', 'webpage_url': 'https://www.tiktok.com/@a/video/1',
                'formats': [dict(TT_AUDIO), dict(TT_DOWNLOAD)]}

        import yt_dlp
        RealYDL = yt_dlp.YoutubeDL

        class FakeYDL:
            def __init__(self, opts): self.opts = opts
            def __enter__(self): return self
            def __exit__(self, *a): return False
            def extract_info(self, url, download=False, process=True): return dict(info)
            def process_ie_result(self, raw, download=False):
                with RealYDL({'format': self.opts['format'], 'quiet': True}) as real:
                    return real.process_video_result(raw, download=False)
        saved = yt_dlp.YoutubeDL
        yt_dlp.YoutubeDL = FakeYDL
        try:
            with self.assertRaises(Exception) as caught:
                extract.video_choice('https://www.tiktok.com/@a/video/1', '720')
        finally:
            yt_dlp.YoutubeDL = saved
        self.assertIn('TikTok watermark', str(caught.exception))


class _CleanWeb:
    """Same clean slate as ApiTest: no jobs, queues, cache or proxies left over from another test."""

    def setUp(self):
        engine._download = fake_download
        extract.plan = server_plan
        web.SEEN.clear()
        web.JOBS.clear()
        web.CACHE._items.clear()
        web.DIRECT_REFUSED.clear()
        for kind in ('instagram', 'other'):
            for level in ('premium', 'free'):
                web.QUEUE[kind][level].clear()
        self._cheap, self._res, self._counters = web.CHEAP_LOCAL, web.RES_LOCAL, dict(web.COUNTERS)
        web.CHEAP_LOCAL = web.RES_LOCAL = ''

    def tearDown(self):
        web.CHEAP_LOCAL, web.RES_LOCAL = self._cheap, self._res
        web.COUNTERS.clear()
        web.COUNTERS.update(self._counters)


class CollectionLinkTest(_CleanWeb, unittest.TestCase):
    """Every video is pasted on its own: playlists, channels, profiles and other collections are refused per row."""

    PLAYLIST = 'https://www.youtube.com/playlist?list=PL5aqr5w5fRe4DNaRNypkQp7snKVvR5qcp'
    WATCH_IN_LIST = 'https://www.youtube.com/watch?v=bEFNh4qEJTA&list=PL5aqr5w5fRe4DNaRNypkQp7snKVvR5qcp'

    COLLECTIONS = [
        PLAYLIST,
        'https://music.youtube.com/playlist?list=PLabc',
        'https://www.youtube.com/@GoogleChrome/videos',
        'https://www.youtube.com/@GoogleChrome',
        'https://www.youtube.com/channel/UC1234567890abcdefghijkl',
        'https://www.youtube.com/c/somebody',
        'https://www.youtube.com/watch?list=PLabc',
        'https://www.tiktok.com/@khaby.lame',
        'https://www.tiktok.com/tag/cats',
        'https://www.tiktok.com/music/original-sound-123',
        'https://www.instagram.com/natgeo/',
        'https://www.instagram.com/natgeo/reels/',
        'https://www.instagram.com/stories/natgeo/',
        'https://www.instagram.com/explore/tags/cats/',
        'https://x.com/NASA',
        'https://twitter.com/NASA/media',
        'https://vimeo.com/showcase/1234',
        'https://vimeo.com/channels/staffpicks',
        'https://vimeo.com/someuser',
        'https://soundcloud.com/artist/sets/best-of',
        'https://soundcloud.com/artist',
        'https://soundcloud.com/artist/tracks',
        'https://www.dailymotion.com/playlist/x6hynp',
        'https://www.pinterest.com/someone/recipes/',
        'https://www.reddit.com/r/videos/',
        'https://www.reddit.com/user/someone/submitted/',
        'https://www.flickr.com/photos/someone/albums/7215',
        'https://imgur.com/user/someone',
    ]
    SINGLES = [
        WATCH_IN_LIST,
        'https://www.youtube.com/watch?v=bEFNh4qEJTA',
        'https://youtu.be/bEFNh4qEJTA?list=PLabc',
        'https://www.youtube.com/shorts/bEFNh4qEJTA',
        'https://www.tiktok.com/@name/video/7300000000000000000',
        'https://www.tiktok.com/@name/photo/7300000000000000000',
        'https://vm.tiktok.com/ZMabc/',
        'https://www.instagram.com/p/DgTyJOlNawY/',
        'https://www.instagram.com/reel/DgTyJOlNawY/',
        'https://www.instagram.com/natgeo/p/DgTyJOlNawY/',
        'https://www.instagram.com/stories/natgeo/3300000000000000000/',
        'https://x.com/someone/status/123/video/2',
        'https://twitter.com/someone/status/123',
        'https://vimeo.com/76979871',
        'https://player.vimeo.com/video/76979871',
        'https://soundcloud.com/artist/a-track',
        'https://www.dailymotion.com/video/x8abc12',
        'https://www.pinterest.com/pin/123456789/',
        'https://pin.it/abc',
        'https://www.reddit.com/r/videos/comments/abc123/title/',
        'https://www.reddit.com/r/videos/s/AbCdEf',
        'https://www.flickr.com/photos/someone/52012345678/',
        'https://imgur.com/a/abcde',
        'https://www.facebook.com/watch/?v=123',
        'https://example.com/video.mp4',
    ]

    def test_collection_links_are_detected_and_single_posts_are_not(self):
        for url in self.COLLECTIONS:
            self.assertTrue(engine.is_collection_link(url), url)
        for url in self.SINGLES:
            self.assertFalse(engine.is_collection_link(url), url)

    def test_paste_is_never_expanded_and_the_link_cap_stays(self):
        links, notice = engine.expand_job_links(self.PLAYLIST + '\nhttps://good.example/a', 33)
        self.assertEqual(links, [self.PLAYLIST, 'https://good.example/a'])
        self.assertEqual(notice, '')
        four = '\n'.join(f'https://good.example/{i}' for i in range(4))
        with self.assertRaises(engine.TooManyLinks):
            engine.expand_job_links(four, 3)

    def test_a_playlist_row_is_refused_in_every_mode_and_a_watch_list_link_is_one_video(self):
        saved = extract.plan
        calls = []

        def plan(url, quality, photos_too, proxy=None, cookies=None, match_filter=None, **_kw):
            calls.append(url)
            return {'title': 't', 'delivery': 'link', 'assets': [{'name': 'a.mp4', 'upstream': 'https://cdn.example/a.mp4',
                                                                 'delivery': 'link'}]}

        extract.plan = plan
        try:
            for quality in ('720', 'audio'):
                calls.clear()
                jid = web.new_job(self.PLAYLIST + '\n' + self.WATCH_IN_LIST, quality, '203.0.113.70')
                job = web.JOBS[jid]
                self.assertEqual(len(job['items']), 2)
                for it in job['items']:
                    web._run_item(job, it, 'other')
                playlist, single = job['items']
                self.assertEqual(playlist['state'], 'error')
                self.assertEqual(playlist['error'], "Collections aren't supported. Paste each video link separately.")
                self.assertEqual(single['state'], 'done')
                self.assertEqual(calls, [self.WATCH_IN_LIST])
                self.assertNotIn('notice', web.public(job))
        finally:
            extract.plan = saved

    def test_a_collection_extractor_is_refused_but_a_multi_video_post_is_not(self):
        self.assertTrue(engine.is_collection_info({'_type': 'playlist', 'extractor_key': 'YoutubeTab'}))
        self.assertTrue(engine.is_collection_info({'_type': 'playlist', 'extractor_key': 'TikTokUser'}))
        self.assertTrue(engine.is_collection_info({'_type': 'playlist', 'extractor_key': 'SoundcloudSet'}))
        self.assertTrue(engine.is_collection_info({'_type': 'playlist', 'extractor_key': 'VimeoAlbum'}))
        self.assertTrue(engine.is_collection_info({'_type': 'playlist', 'extractor_key': 'InstagramUser'}))
        self.assertFalse(engine.is_collection_info({'_type': 'playlist', 'extractor_key': 'Twitter'}))
        self.assertFalse(engine.is_collection_info({'_type': 'playlist', 'extractor_key': 'Instagram'}))
        self.assertFalse(engine.is_collection_info({'_type': 'playlist', 'extractor_key': 'ImgurAlbum'}))
        self.assertFalse(engine.is_collection_info({'_type': 'video', 'extractor_key': 'Youtube'}))


class LongVideoTest(_CleanWeb, unittest.TestCase):
    """Up to 10 minutes keeps 720p; longer videos up to 3 hours are saved at 360p; MP3 is audio only; over 3 hours is refused."""

    def test_quality_rule(self):
        self.assertEqual(engine.long_video_quality('720', 300), ('720', False))
        self.assertEqual(engine.long_video_quality('720', 600), ('720', False))
        self.assertEqual(engine.long_video_quality('720', 601), ('360', True))
        self.assertEqual(engine.long_video_quality('best', 1800), ('360', True))
        self.assertEqual(engine.long_video_quality('360', 1800), ('360', False))
        self.assertEqual(engine.long_video_quality('audio', 3000), ('audio', False))

    def test_hour_limit_and_message(self):
        filt = web._duration_filter_for(web.MAX_DURATION)
        self.assertEqual(web.MAX_DURATION, 10800)
        self.assertIsNone(filt({'duration': 1800}))
        self.assertIsNone(filt({'duration': 3600}))
        self.assertIsNone(filt({'duration': 10800}))
        self.assertIn('longer than 180 minutes', filt({'duration': 10801}))

    def test_batch_size_limit_is_3_gb(self):
        with open(web.__file__, encoding='utf-8') as f:
            self.assertIn("MAX_JOB_BYTES = _int_env('MAX_JOB_BYTES', 3_000_000_000)", f.read())
        self.assertEqual(engine.batch_limit_message(3_000_000_000),
                         'This batch reached the free 3 GB size limit. Split the links into a smaller job.')

    def test_reduced_options_pick_the_light_360p_file_and_mp3_is_audio_only(self):
        item = {'url': 'https://www.youtube.com/watch?v=abcdefghijk', 'platform': 'youtube', 'title': '', 'reduced': 360}
        opts = engine._options('360', '/tmp', item, [], engine._Log(item))
        self.assertIn('[height<=360]', opts['format'])
        self.assertIn('+size', opts['format_sort'])
        audio = engine._options('audio', '/tmp', dict(item, reduced=None), [], engine._Log(item))
        self.assertEqual(audio['format'], 'ba[ext=m4a]/ba')
        self.assertNotIn('/b', audio['format'].replace('/ba', ''))
        tiktok = {'url': 'https://www.tiktok.com/@a/video/1', 'platform': 'tiktok', 'title': '', 'reduced': 360}
        self.assertIs(engine._options('360', '/tmp', tiktok, [], engine._Log(tiktok))['format'], engine.tiktok_format_selector)

    def test_a_long_video_row_is_saved_small_and_says_so(self):
        saved = extract.plan, engine.download_info
        seen = []

        def plan(url, quality, photos_too, proxy=None, cookies=None, match_filter=None, source_address=None, notes=None):
            notes['reduced'] = 360
            return {'title': 'long talk', 'delivery': 'server', 'assets': [], 'reason': 'merge', 'duration': 1800,
                    'info': {'id': 'x'}}

        def download_info(item, quality, folder, info, overrides=None):
            seen.append(quality)
            path = os.path.join(folder, 'talk.mp4')
            with open(path, 'wb') as handle:
                handle.write(b'small')
            item['files'] = [path]

        extract.plan, engine.download_info = plan, download_info
        try:
            jid = web.new_job('https://www.youtube.com/watch?v=abcdefghijk', '720', '203.0.113.80')
            job = web.JOBS[jid]
            it = job['items'][0]
            web._run_item(job, it, 'other')
            self.assertEqual(it['state'], 'done')
            self.assertEqual(seen, ['360'])
            self.assertEqual(web.public(job)['items'][0]['note'], engine.LONG_VIDEO_NOTE)
        finally:
            extract.plan, engine.download_info = saved


class ProxyCapTest(_CleanWeb, unittest.TestCase):
    """Each job may use about 100 MB of the paid proxy; its bytes are counted under its own tag."""

    def test_tagged_url_and_counting(self):
        url = proxycount.tagged('http://127.0.0.1:4000', 'abc123', 2)
        self.assertEqual(url, 'http://abc123.2:x@127.0.0.1:4000')
        self.assertEqual(proxycount.tagged('http://proxy.example:9', 'abc', 1), 'http://proxy.example:9')
        header = b'CONNECT a:443 HTTP/1.1\r\nProxy-Authorization: Basic ' + base64.b64encode(b'abc123.2:x') + b'\r\n\r\n'
        self.assertEqual(proxycount._tag_of(header), 'abc123.2')
        self.assertNotIn(b'Proxy-Authorization', proxycount._strip_auth(header))
        counter = proxycount.Counter('cheap')
        cap = proxycount.JOB_CAP_BYTES
        self.assertTrue(counter.add('in', cap - 10, 'abc123.0'))
        self.assertFalse(counter.over_cap('abc123'))
        self.assertFalse(counter.add('in', 20, 'abc123.1'))
        self.assertTrue(counter.over_cap('abc123'))
        self.assertEqual(counter.tag_bytes('abc123', 1), 20)
        self.assertEqual(counter.tag_bytes('abc123'), cap + 10)
        self.assertFalse(counter.over_cap('other'))
        counter.forget('abc123')
        self.assertFalse(counter.over_cap('abc123'))

    def test_a_capped_job_stops_with_a_clear_message_and_no_more_proxy(self):
        saved = extract.plan, web.CHEAP_LOCAL, dict(web.COUNTERS)
        web.CHEAP_LOCAL = 'http://127.0.0.1:9'
        counter = proxycount.Counter('cheap')
        web.COUNTERS.clear()
        web.COUNTERS['cheap'] = counter

        def plan(url, quality, photos_too, proxy=None, cookies=None, match_filter=None, **_kw):
            if proxy is None:
                raise RuntimeError("ERROR: [youtube] x: Sign in to confirm you\u2019re not a bot")
            counter.add('in', proxycount.JOB_CAP_BYTES + 1, proxy.split('//')[1].split(':')[0])
            raise RuntimeError('Unable to connect to proxy: Tunnel connection failed: 403 PROXY_JOB_CAP')

        extract.plan = plan
        try:
            jid = web.new_job('https://www.youtube.com/watch?v=abcdefghijk\nhttps://www.youtube.com/watch?v=bbbbbbbbbbb',
                              '720', '203.0.113.90')
            job = web.JOBS[jid]
            first, second = job['items']
            web._run_item(job, first, 'other')      # direct: bot check -> queued for the proxy
            web._run_item(job, first, 'other')      # proxy: over the cap
            self.assertEqual(first['state'], 'error')
            self.assertIn('more than 100 MB', first['error'])
            self.assertGreater(first['proxy_bytes'], proxycount.JOB_CAP_BYTES)
            web._run_item(job, second, 'other')     # direct bot check, and the proxy is not offered again
            self.assertEqual(second['state'], 'error')
            self.assertIsNone(second.get('proxy_tier'))
        finally:
            extract.plan, web.CHEAP_LOCAL = saved[0], saved[1]
            web.COUNTERS.clear()
            web.COUNTERS.update(saved[2])


class Ipv6PoolTest(unittest.TestCase):
    def test_reads_the_global_64_from_the_kernel_table(self):
        import tempfile
        rows = ('00000000000000000000000000000001 01 80 10 80       lo\n'
                'fe800000000000009000aafffe9fb9d6 02 40 20 80     eth0\n'
                '2a0104f9c01d16e10000000000000001 02 40 00 80     eth0\n')
        with tempfile.NamedTemporaryFile('w', delete=False) as handle:
            handle.write(rows)
        try:
            net = ipv6pool._from_proc(handle.name)
        finally:
            os.remove(handle.name)
        self.assertEqual(str(net), '2a01:4f9:c01d:16e1::/64')
        picks = {ipv6pool._pick(net) for _ in range(20)}
        self.assertEqual(len(picks), 20)
        for addr in picks:
            self.assertTrue(addr.startswith('2a01:4f9:c01d:16e1:'))
            self.assertNotEqual(addr, '2a01:4f9:c01d:16e1::1')


class FailureFallbackTest(unittest.TestCase):
    """X posts yt-dlp cannot read, Wikimedia pages that answer 429, and clearer Facebook / length messages."""

    TWEET = {'tweet': {'text': 'front or back? https://t.co/abc', 'author': {'screen_name': 'someone'}, 'media': {'all': [
        {'type': 'video', 'url': 'https://video.twimg.com/amplify_video/1/vid/avc1/720x1216/best.mp4?tag=14', 'formats': [
            {'container': 'm3u8', 'url': 'https://video.twimg.com/amplify_video/1/pl/x.m3u8?tag=14'},
            {'container': 'mp4', 'bitrate': 632000, 'url': 'https://video.twimg.com/amplify_video/1/vid/avc1/320x568/small.mp4?tag=14'},
            {'container': 'mp4', 'bitrate': 950000, 'url': 'https://video.twimg.com/amplify_video/1/vid/avc1/480x852/mid.mp4?tag=14'},
            {'container': 'mp4', 'bitrate': 2176000, 'url': 'https://video.twimg.com/amplify_video/1/vid/avc1/720x1216/best.mp4?tag=14'}]},
        {'type': 'video', 'url': 'https://video.twimg.com/amplify_video/2/vid/avc1/848x478/second.mp4?tag=29', 'formats': [
            {'container': 'mp4', 'bitrate': 832000, 'url': 'https://video.twimg.com/amplify_video/2/vid/avc1/848x478/second.mp4?tag=29'}]},
        {'type': 'photo', 'url': 'https://pbs.twimg.com/media/abc.jpg'}]}}}

    def test_x_fallback_picks_each_video_and_respects_the_cap(self):
        got = extract._x_plan('https://x.com/someone/status/123', '720', False, fetch=lambda i: self.TWEET)
        self.assertEqual([a['upstream'].split('/')[-1].split('?')[0] for a in got['assets']], ['best.mp4', 'second.mp4'])
        low = extract._x_plan('https://x.com/someone/status/123', '480', False, fetch=lambda i: self.TWEET)
        self.assertIn('mid.mp4', low['assets'][0]['upstream'])
        self.assertEqual(got['title'], 'front or back?')

    def test_x_fallback_video_index_photos_and_audio(self):
        one = extract._x_plan('https://x.com/someone/status/123/video/2', '720', True, fetch=lambda i: self.TWEET)
        self.assertEqual(len(one['assets']), 1)
        self.assertIn('second.mp4', one['assets'][0]['upstream'])
        both = extract._x_plan('https://x.com/someone/status/123', '720', True, fetch=lambda i: self.TWEET)
        self.assertEqual(len(both['assets']), 3)
        self.assertTrue(both['assets'][2]['upstream'].endswith('abc.jpg?name=orig'))
        self.assertIsNone(extract._x_plan('https://x.com/someone/status/123', 'audio', False, fetch=lambda i: self.TWEET))
        self.assertIsNone(extract._x_plan('https://example.com/a/status/1', '720', False, fetch=lambda i: self.TWEET))

    def test_x_fallback_gone_tweet_stays_an_error(self):
        self.assertIsNone(extract._x_plan('https://x.com/a/status/9', '720', False,
                                          fetch=lambda i: {'code': 404, 'message': 'NOT_FOUND'}))

    def test_wikimedia_api_gives_the_original_file(self):
        seen = []

        def fetch(api):
            seen.append(api)
            return {'query': {'pages': {'1': {'imageinfo': [{'url': 'https://upload.wikimedia.org/wikipedia/commons/a/ab/Kamikaze_WW2_USN.gif'}]}}}}

        got = extract._wikimedia_plan('https://id.wikipedia.org/wiki/Berkas:Kamikaze_WW2_USN.gif', fetch=fetch)
        self.assertEqual(got['assets'][0]['name'], 'Kamikaze_WW2_USN.gif')
        self.assertIn('titles=Berkas%3AKamikaze_WW2_USN.gif', seen[0])
        self.assertTrue(seen[0].startswith('https://id.wikipedia.org/w/api.php?'))
        self.assertIsNone(extract._wikimedia_plan('https://example.org/wiki/File:A.gif', fetch=fetch))
        self.assertIsNone(extract._wikimedia_plan('https://en.wikipedia.org/wiki/Cat', fetch=fetch))

    def test_facebook_profile_saved_list_and_cdn_links_are_not_posts(self):
        for url in ('https://www.facebook.com/brooke.strain.7',
                    'https://www.facebook.com/saved/?list_id=1181407951428871',
                    'https://scontent.faly1-2.fna.fbcdn.net/v/t51/x.jpg?stp=1'):
            self.assertTrue(extract._facebook_not_a_post(url), url)
        for url in ('https://www.facebook.com/reel/123', 'https://www.facebook.com/watch/?v=1',
                    'https://www.facebook.com/100088571423231/posts/1165016673127369/',
                    'https://www.facebook.com/share/v/abc/', 'https://fb.watch/abc/', 'https://example.com/x'):
            self.assertFalse(extract._facebook_not_a_post(url), url)

    def test_long_video_message_does_not_mention_a_plan(self):
        text = web._duration_filter_for(600)({'duration': 700})
        self.assertNotIn('plan', text)
        self.assertIn('longer than 10 minutes', text)
        self.assertEqual(web.meta.fail_reason(text), 'too_long')


class ProxyExhaustedTest(unittest.TestCase):
    """A proxy plan with no data left (407 TRAFFIC_EXHAUSTED) must be visible, not a vague "connection failed"."""

    def test_refusal_is_passed_on_and_recorded(self):
        import socket
        import proxycount
        upstream = socket.socket()
        upstream.bind(('127.0.0.1', 0))
        upstream.listen(2)

        def serve():
            conn, _ = upstream.accept()
            conn.recv(4096)
            conn.sendall(b'HTTP/1.1 407 TRAFFIC_EXHAUSTED\r\n\r\n')
            conn.close()

        threading.Thread(target=serve, daemon=True).start()
        local, counter = proxycount.start(f'http://user:pass@127.0.0.1:{upstream.getsockname()[1]}', 'cheap')
        port = int(local.rsplit(':', 1)[1])
        client = socket.create_connection(('127.0.0.1', port), timeout=10)
        client.sendall(b'CONNECT www.youtube.com:443 HTTP/1.1\r\nHost: www.youtube.com:443\r\n\r\n')
        reply = client.recv(4096)
        client.close()
        upstream.close()
        self.assertTrue(reply.startswith(b'HTTP/1.1 407 TRAFFIC_EXHAUSTED'), reply)
        snap = counter.snapshot()
        self.assertEqual(snap['refusal'], '407 TRAFFIC_EXHAUSTED')
        self.assertIsNotNone(snap['refused_ago'])

    def test_message_and_category(self):
        error = "ERROR: [youtube] abc: Unable to download API page: Tunnel connection failed: 407 TRAFFIC_EXHAUSTED"
        text = engine.friendly(error)
        self.assertIn('paused for a short while', text)
        self.assertEqual(web.meta.fail_reason(text), 'proxy_exhausted')


class MediaFallbackToProtonTest(unittest.TestCase):
    """The lookup worked through a WARP exit but the file download was refused (403): try Proton before any paid proxy."""

    WARP = 'socks5://127.0.0.1:40005'
    PROTON = ['socks5://127.0.0.1:40201', 'socks5://127.0.0.1:40202', 'socks5://127.0.0.1:40203', 'socks5://127.0.0.1:40204']

    def setUp(self):
        self.saved = (engine.download_info, engine._download, extract.plan, web.RES_LOCAL, web.CHEAP_LOCAL,
                      list(proton.EXITS), dict(proton.PLATFORM_EXITS), web._proxy_exhausted)
        proton.EXITS = list(self.PROTON)
        proton.PLATFORM_EXITS = {'youtube': [], 'instagram': []}
        proton._COOLING.clear()
        web.RES_LOCAL = 'http://residential.example:9'
        self.steps = []

    def tearDown(self):
        (engine.download_info, engine._download, extract.plan, web.RES_LOCAL, web.CHEAP_LOCAL,
         proton.EXITS, proton.PLATFORM_EXITS, web._proxy_exhausted) = self.saved
        proton._COOLING.clear()

    def _item(self):
        jid = web.new_job('https://www.youtube.com/watch?v=fffffffffff', '720', '203.0.113.221')
        job = web.JOBS[jid]
        it = job['items'][0]
        it.update(proxy_tier='warp', proxy_extract='warp', warp_exit=self.WARP, info={'id': 'warp-lookup'})
        return job, it

    def _wire(self, good_proton):
        steps = self.steps

        def plan(url, quality, photos_too, proxy=None, cookies=None, match_filter=None, **_kw):
            steps.append(('extract', proxy))
            return {'title': 't', 'delivery': 'server', 'assets': [], 'reason': 'merge', 'info': {'id': proxy}}

        def fetch(item, quality, folder, overrides=None, info=None):
            proxy = (overrides or {}).get('proxy')
            steps.append(('media', proxy))
            if proxy != good_proton:
                raise RuntimeError('ERROR: unable to download video data: HTTP Error 403: Forbidden')
            path = os.path.join(folder, 'clip.mp4')
            with open(path, 'wb') as handle:
                handle.write(b'video-bytes')
            item['files'] = [path]

        extract.plan = plan
        engine.download_info = lambda item, quality, folder, info, overrides=None: fetch(item, quality, folder, overrides, info)
        engine._download = fetch

    def test_refused_file_falls_to_proton_not_the_paid_proxy(self):
        self._wire(self.PROTON[1])      # first Proton exit is refused too, the second works
        web._proxy_exhausted = lambda tier: True
        job, it = self._item()
        sub = tempfile.mkdtemp()
        web._download_on_server(job, it, sub, None)
        self.assertEqual(it.get('proxy_media'), 'proton')
        self.assertEqual(it.get('proxy_extract'), 'proton')
        self.assertTrue(it['files'])
        media = [p for kind, p in self.steps if kind == 'media']
        self.assertIn(self.PROTON[0], media)
        self.assertIn(self.PROTON[1], media)
        self.assertNotIn('http://residential.example:9', media)
        self.assertNotIn(('extract', 'http://residential.example:9'), self.steps)

    def test_paid_proxy_is_skipped_when_exhausted_even_after_proton_fails(self):
        self._wire('socks5://nothing')   # no exit works
        web._proxy_exhausted = lambda tier: True
        job, it = self._item()
        with self.assertRaises(Exception):
            web._download_on_server(job, it, tempfile.mkdtemp(), None)
        media = [p for kind, p in self.steps if kind == 'media']
        self.assertNotIn('http://residential.example:9', media)
        self.assertEqual(len({p for p in media if p in self.PROTON}), web.MEDIA_FREE_HOPS)

    def test_paid_proxy_still_used_last_when_it_has_data(self):
        self._wire('http://residential.example:9')
        web._proxy_exhausted = lambda tier: False
        job, it = self._item()
        web._download_on_server(job, it, tempfile.mkdtemp(), None)
        self.assertEqual(it.get('proxy_media'), 'residential')


class FreeFallbackForOtherSitesTest(_CleanWeb, unittest.TestCase):
    """Sites without a pool of their own (vimeo, imgur, any other site): this server, then WARP, then Proton,
    then a random IPv6 address, and only then the paid proxy (skipped while it answers 407)."""
    WARP = ['socks5://127.0.0.1:40001', 'socks5://127.0.0.1:40002', 'socks5://127.0.0.1:40003']
    PROTON = ['socks5://127.0.0.1:40201', 'socks5://127.0.0.1:40202', 'socks5://127.0.0.1:40203']
    PAID = 'http://cheap.example:9'

    def setUp(self):
        super().setUp()
        self.dir = tempfile.mkdtemp()
        self._saved = (warp.PROXY_URL, warp.STATE_DIR, dict(warp.EXTRA), set(warp.PLATFORMS), web.ipv6pool.pick,
                       web.ipv6pool.network, list(proton.EXITS), dict(proton.PLATFORM_EXITS), set(proton.PLATFORMS),
                       web.PROXY_FIRST_PLATFORMS)
        warp.PROXY_URL, warp.STATE_DIR = '', self.dir
        warp.EXTRA = {'youtube': list(self.WARP), 'instagram': []}
        warp.PLATFORMS = {'youtube'}
        proton.EXITS, proton.PLATFORMS = list(self.PROTON), {'youtube', 'instagram'}
        proton.PLATFORM_EXITS = {'youtube': [], 'instagram': []}
        web.ipv6pool.network = lambda: object()
        web.ipv6pool.pick = lambda: '2001:db8::1234'
        warp.clear()
        proton.clear()

    def tearDown(self):
        (warp.PROXY_URL, warp.STATE_DIR, warp.EXTRA, warp.PLATFORMS, web.ipv6pool.pick, web.ipv6pool.network,
         proton.EXITS, proton.PLATFORM_EXITS, proton.PLATFORMS, web.PROXY_FIRST_PLATFORMS) = self._saved
        warp.clear()
        proton.clear()
        shutil.rmtree(self.dir, ignore_errors=True)
        super().tearDown()

    def exhausted_cheap(self):
        counter = web.proxycount.Counter('cheap')
        counter.refused('HTTP/1.1 407 TRAFFIC_EXHAUSTED')
        web.COUNTERS['cheap'] = counter

    def one_job(self, url='https://vimeo.com/123456789'):
        jid = web.new_job(url, '720', '203.0.113.230')
        job = web.JOBS[jid]
        return job, job['items'][0]

    def steps(self, it, job):
        out = [it.get('proxy_tier')]
        while web._advance_proxy(it, job):
            out.append(it['proxy_tier'])
        return out

    def test_order_is_direct_warp_proton_ipv6_paid(self):
        web.CHEAP_LOCAL = self.PAID
        for url in ('https://vimeo.com/123456789', 'https://example.org/clip.mp4'):
            job, it = self.one_job(url)
            web._assign_initial_proxy(it, job)
            self.assertIsNone(it.get('proxy_tier'), 'the first try is this server\'s own address')
            self.assertEqual(self.steps(it, job),
                             [None, 'warp', 'warp', 'proton', 'proton', 'ipv6', 'cheap'])
            self.assertEqual(len(it['warp_tried']), web.SHARED_WARP_HOPS)
            self.assertTrue(set(it['warp_tried']) <= set(self.WARP))
            self.assertEqual(it['proton_tried'], self.PROTON[:web.SHARED_PROTON_HOPS])

    def test_an_exhausted_paid_proxy_is_never_the_next_step(self):
        web.CHEAP_LOCAL = self.PAID
        self.exhausted_cheap()
        job, it = self.one_job()
        self.assertEqual(self.steps(it, job), [None, 'warp', 'warp', 'proton', 'proton', 'ipv6'])

    def test_no_ipv6_step_when_the_server_has_no_prefix(self):
        web.ipv6pool.network = lambda: None
        web.CHEAP_LOCAL = self.PAID
        job, it = self.one_job()
        self.assertEqual(self.steps(it, job), [None, 'warp', 'warp', 'proton', 'proton', 'cheap'])

    def test_youtube_and_instagram_are_unchanged(self):
        web.CHEAP_LOCAL = self.PAID
        job, it = self.one_job('https://www.youtube.com/watch?v=aaaaaaaaaaa')
        # every route the server has: WARP, Proton, a rotated IPv6 address, then the paid proxy last
        self.assertEqual(self.steps(it, job), [None, 'warp', 'warp', 'warp', 'proton', 'proton', 'proton', 'ipv6', 'cheap'])
        job, it = self.one_job('https://www.instagram.com/p/BQ0eAlwhDrw/')
        self.assertEqual(self.steps(it, job)[-1], 'cheap')

    def test_ipv6_hop_uses_a_source_address_and_no_proxy(self):
        job, it = self.one_job()
        it['proxy_tier'] = 'proton'
        it['proton_tried'] = list(self.PROTON)
        self.assertTrue(web._advance_proxy(it, job))
        self.assertEqual(it['proxy_tier'], 'ipv6')
        self.assertIsNone(web._item_proxy(job, it, 'ipv6'))
        seen = {}

        def plan(url, quality, photos_too, proxy=None, cookies=None, match_filter=None, source_address=None, notes=None):
            seen.update(proxy=proxy, source=source_address)
            return {'title': 't', 'delivery': 'tunnel', 'reason': '',
                    'assets': [{'name': 'a.mp4', 'upstream': 'https://cdn.example/a', 'delivery': 'tunnel'}]}
        extract.plan = plan
        web._run_item(job, it, 'other')
        self.assertEqual(it['state'], 'done')
        self.assertEqual(seen, {'proxy': None, 'source': '2001:db8::1234'})

    def test_blocked_site_walks_the_free_chain_then_succeeds_on_proton(self):
        web.CHEAP_LOCAL = self.PAID
        self.exhausted_cheap()
        seen = []

        def plan(url, quality, photos_too, proxy=None, cookies=None, match_filter=None, source_address=None, notes=None):
            seen.append((proxy, source_address))
            if proxy != self.PROTON[0]:
                raise RuntimeError('ERROR: Unable to download webpage: HTTP Error 403: Forbidden')
            return {'title': 't', 'delivery': 'tunnel', 'reason': '',
                    'assets': [{'name': 'a.mp4', 'upstream': 'https://cdn.example/a', 'delivery': 'tunnel'}]}
        extract.plan = plan
        job, it = self.one_job()
        for _ in range(6):
            web._run_item(job, it, 'other')
            if it['state'] != 'queued':
                break
        self.assertEqual(it['state'], 'done')
        self.assertEqual(len(seen), 4)
        self.assertIsNone(seen[0][0])
        self.assertTrue(seen[1][0] in self.WARP and seen[2][0] in self.WARP and seen[1][0] != seen[2][0])
        self.assertEqual(seen[3][0], self.PROTON[0])
        self.assertNotIn(self.PAID, [p for p, _s in seen])

    def test_all_free_hops_refused_ends_in_a_clear_error_not_the_exhausted_proxy(self):
        web.CHEAP_LOCAL = self.PAID
        self.exhausted_cheap()
        seen = []

        def plan(url, quality, photos_too, proxy=None, cookies=None, match_filter=None, source_address=None, notes=None):
            seen.append((proxy, source_address))
            raise RuntimeError('ERROR: Unable to download webpage: HTTP Error 403: Forbidden')
        extract.plan = plan
        job, it = self.one_job()
        for _ in range(10):
            web._run_item(job, it, 'other')
            if it['state'] != 'queued':
                break
        self.assertEqual(it['state'], 'error')
        self.assertEqual(len(seen), 6)
        self.assertEqual(seen[0], (None, None))
        self.assertTrue(all(p in self.WARP and src is None for p, src in seen[1:3]))
        self.assertEqual(seen[3:], [(self.PROTON[0], None), (self.PROTON[1], None), (None, '2001:db8::1234')])

    def test_a_site_without_ipv6_moves_on_to_the_paid_proxy_after_the_ipv6_hop(self):
        web.CHEAP_LOCAL = self.PAID
        seen = []

        def plan(url, quality, photos_too, proxy=None, cookies=None, match_filter=None, source_address=None, notes=None):
            seen.append((proxy, source_address))
            if source_address:
                raise RuntimeError("ERROR: Unable to download JSON metadata: Failed to resolve 'api.example.com' "
                                   "([Errno -9] Address family for hostname not supported)")
            if proxy == self.PAID:
                return {'title': 't', 'delivery': 'tunnel', 'reason': '',
                        'assets': [{'name': 'a.mp4', 'upstream': 'https://cdn.example/a', 'delivery': 'tunnel'}]}
            raise RuntimeError('ERROR: Unable to download webpage: HTTP Error 403: Forbidden')
        extract.plan = plan
        job, it = self.one_job()
        for _ in range(10):
            web._run_item(job, it, 'other')
            if it['state'] != 'queued':
                break
        self.assertEqual(it['state'], 'done')
        self.assertEqual(seen[-2][1], '2001:db8::1234')
        self.assertIsNotNone(seen[-1][0])
        self.assertEqual(it['proxy_tier'], 'cheap')

    def test_a_site_refusal_does_not_set_a_youtube_exit_aside(self):
        def plan(url, quality, photos_too, proxy=None, cookies=None, match_filter=None, source_address=None, notes=None):
            raise RuntimeError('ERROR: Unable to download webpage: HTTP Error 403: Forbidden')
        extract.plan = plan
        job, it = self.one_job()
        for _ in range(10):
            web._run_item(job, it, 'other')
            if it['state'] != 'queued':
                break
        self.assertIn(warp.pick('youtube'), self.WARP)
        self.assertEqual(proton.pick('youtube'), self.PROTON[0])
        self.assertFalse(warp._COOLING)
        self.assertFalse(proton._COOLING)

    def test_settings_can_turn_the_fallback_off(self):
        saved = (warp.FALLBACK_OTHERS, proton.FALLBACK_OTHERS, web.SHARED_IPV6)
        warp.FALLBACK_OTHERS = proton.FALLBACK_OTHERS = web.SHARED_IPV6 = False
        try:
            web.CHEAP_LOCAL = self.PAID
            job, it = self.one_job()
            self.assertEqual(self.steps(it, job), [None, 'cheap'])
        finally:
            warp.FALLBACK_OTHERS, proton.FALLBACK_OTHERS, web.SHARED_IPV6 = saved


if __name__ == '__main__':
    try:
        unittest.main()
    finally:
        shutil.rmtree(ROOT, ignore_errors=True)


class WarpTierTest(_CleanWeb, unittest.TestCase):
    """YouTube: direct, then the free WARP exits one by one (a bot-checked exit is put aside and renewed), then the paid proxy."""
    OFFICIAL = 'socks5://127.0.0.1:40000'
    EXTRA = ['socks5://127.0.0.1:40001', 'socks5://127.0.0.1:40002']

    def setUp(self):
        super().setUp()
        self.dir = tempfile.mkdtemp()
        self._saved = (warp.PROXY_URL, warp.STATE_DIR, dict(warp.EXTRA), set(warp.PLATFORMS), web.ipv6pool.pick,
                       web.CHEAP_LOCAL, web.PROXY_FIRST_PLATFORMS)
        warp.PROXY_URL, warp.STATE_DIR = self.OFFICIAL, self.dir
        warp.EXTRA = {'youtube': list(self.EXTRA), 'instagram': []}
        web.ipv6pool.pick = lambda: None
        warp.clear()

    def tearDown(self):
        (warp.PROXY_URL, warp.STATE_DIR, warp.EXTRA, warp.PLATFORMS, web.ipv6pool.pick,
         web.CHEAP_LOCAL, web.PROXY_FIRST_PLATFORMS) = self._saved
        warp.clear()
        shutil.rmtree(self.dir, ignore_errors=True)
        super().tearDown()

    def state(self, url, **kw):
        base = {'gen': 1, 'busy': False, 'result': 'ok', 'pause_until': 0}
        base.update(kw)
        name = warp._name(url)
        with open(os.path.join(self.dir, f'state-{name}.json' if name else 'state.json'), 'w') as fh:
            json.dump(base, fh)

    def plan_for(self, steps, ok_on):
        def plan(url, quality, photos_too, proxy=None, cookies=None, match_filter=None, source_address=None, notes=None):
            steps.append(proxy)
            if proxy not in ok_on:
                raise RuntimeError("ERROR: [youtube] x: Sign in to confirm you\u2019re not a bot")
            return {'title': 't', 'delivery': 'tunnel', 'reason': '',
                    'assets': [{'name': 'a.mp4', 'upstream': 'https://rr1.googlevideo.com/a', 'delivery': 'tunnel'}]}
        return plan

    def one_job(self):
        jid = web.new_job('https://www.youtube.com/watch?v=aaaaaaaaaaa', '720', '203.0.113.210')
        job = web.JOBS[jid]
        return job, job['items'][0]

    def run_until_done(self, job, it, limit=8):
        for _ in range(limit):
            web._run_item(job, it, 'other')
            if it['state'] in ('done', 'error'):
                break

    def test_a_bot_check_goes_to_a_warp_exit_which_is_free_and_untagged(self):
        steps = []
        extract.plan = self.plan_for(steps, {self.OFFICIAL})
        job, it = self.one_job()
        web._run_item(job, it, 'other')
        self.assertEqual((it['state'], it['proxy_tier']), ('queued', 'warp'))
        web._run_item(job, it, 'other')
        self.assertEqual(it['state'], 'done')
        self.assertEqual(steps, [None, self.OFFICIAL])
        self.assertEqual(it.get('proxy_bytes', 0), 0)

    def test_a_bot_checked_exit_is_put_aside_renewed_and_the_next_exit_tried(self):
        steps = []
        extract.plan = self.plan_for(steps, {self.EXTRA[1]})
        job, it = self.one_job()
        self.run_until_done(job, it)
        self.assertEqual(it['state'], 'done')
        self.assertEqual(steps, [None, self.OFFICIAL, self.EXTRA[0], self.EXTRA[1]])
        # the two refused exits asked the host for a renewal, without waiting for it
        self.assertTrue(os.path.exists(os.path.join(self.dir, 'request')))
        self.assertTrue(os.path.exists(os.path.join(self.dir, 'request.40001')))
        self.assertFalse(os.path.exists(os.path.join(self.dir, 'request.40002')))

    def test_every_exit_is_tried_once_then_the_paid_proxy(self):
        web.CHEAP_LOCAL = 'http://cheap.example:9'
        steps = []
        extract.plan = self.plan_for(steps, {web.proxycount.tagged('http://cheap.example:9', 'x')})
        job, it = self.one_job()
        self.run_until_done(job, it)
        self.assertEqual(it['proxy_tier'], 'cheap')
        self.assertEqual(steps[:4], [None, self.OFFICIAL, self.EXTRA[0], self.EXTRA[1]])
        self.assertEqual(len(steps), 5)

    def test_without_a_paid_proxy_it_ends_in_an_error_and_never_loops(self):
        steps = []
        extract.plan = self.plan_for(steps, set())
        job, it = self.one_job()
        self.run_until_done(job, it)
        self.assertEqual(it['state'], 'error')
        self.assertEqual(steps, [None, self.OFFICIAL, self.EXTRA[0], self.EXTRA[1]])

    def test_a_socks_port_that_refuses_moves_to_the_next_exit_without_a_renewal(self):
        steps = []

        def plan(url, quality, photos_too, proxy=None, cookies=None, match_filter=None, source_address=None, notes=None):
            steps.append(proxy)
            if proxy is None:
                raise RuntimeError("ERROR: [youtube] x: Sign in to confirm you\u2019re not a bot")
            if proxy == self.OFFICIAL:
                raise RuntimeError("Unable to download API page: SocksHTTPSConnection(host='www.youtube.com', port=443): "
                                   "Failed to establish a new connection: [Errno 111] Connection refused")
            return {'title': 't', 'delivery': 'tunnel', 'reason': '',
                    'assets': [{'name': 'a.mp4', 'upstream': 'https://rr1.googlevideo.com/a', 'delivery': 'tunnel'}]}
        extract.plan = plan
        job, it = self.one_job()
        self.run_until_done(job, it)
        self.assertEqual(it['state'], 'done')
        self.assertEqual(steps, [None, self.OFFICIAL, self.EXTRA[0]])
        self.assertFalse(os.path.exists(os.path.join(self.dir, 'request')))

    def test_when_every_exit_is_set_aside_the_oldest_is_tried_not_refused(self):
        for url in (self.OFFICIAL, *self.EXTRA):
            warp.bad(url)
            time.sleep(0.01)
        self.assertEqual(warp.pick('youtube'), self.OFFICIAL)
        self.assertEqual(warp.pick('youtube', (self.OFFICIAL,)), self.EXTRA[0])
        self.assertTrue(warp.usable('youtube'))

    def test_a_link_never_tries_more_than_the_limit(self):
        old = warp.MAX_TRIES
        warp.MAX_TRIES = 2
        self.addCleanup(setattr, warp, 'MAX_TRIES', old)
        self.assertIsNone(warp.pick('youtube', (self.OFFICIAL, self.EXTRA[0])))
        self.assertFalse(warp.usable('youtube', (self.OFFICIAL, self.EXTRA[0])))

    def test_a_set_aside_exit_is_skipped_until_it_is_renewed(self):
        warp.bad(self.OFFICIAL)
        self.assertNotIn(self.OFFICIAL, [warp.pick('youtube') for _ in range(4)])
        self.state(self.OFFICIAL, gen=2, result='ok')       # the host renewed it
        picks = {warp.pick('youtube') for _ in range(6)}
        self.assertIn(self.OFFICIAL, picks)

    def test_an_exit_being_renewed_or_paused_is_skipped(self):
        self.state(self.OFFICIAL, busy=True)
        self.state(self.EXTRA[0], pause_until=int(time.time()) + 600)
        self.assertEqual({warp.pick('youtube') for _ in range(4)}, {self.EXTRA[1]})

    def test_links_spread_over_the_exits_round_robin(self):
        first = [warp.pick('youtube') for _ in range(3)]
        self.assertEqual(set(first), {self.OFFICIAL, *self.EXTRA})

    def test_without_the_setting_nothing_changes(self):
        warp.PROXY_URL, warp.EXTRA = '', {'youtube': [], 'instagram': []}
        self.assertFalse(warp.enabled())
        self.assertFalse(warp.usable('youtube'))
        job, it = self.one_job()
        self.assertFalse(web._advance_proxy(it, job))

    def test_every_exit_paused_is_skipped(self):
        for url in (self.OFFICIAL, *self.EXTRA):
            self.state(url, pause_until=int(time.time()) + 600)
        job, it = self.one_job()
        self.assertFalse(web._advance_proxy(it, job))

    def test_other_platforms_do_not_use_warp_when_the_fallback_is_off(self):
        saved = warp.FALLBACK_OTHERS
        warp.FALLBACK_OTHERS = False
        try:
            jid = web.new_job('https://vimeo.com/123456789', '720', '203.0.113.211')
            it = web.JOBS[jid]['items'][0]
            self.assertFalse(web._advance_proxy(it, web.JOBS[jid]))
        finally:
            warp.FALLBACK_OTHERS = saved

    def test_instagram_has_no_pool_unless_one_is_configured(self):
        self.assertFalse(warp.uses('instagram'))
        warp.PLATFORMS.add('instagram')
        self.assertFalse(warp.uses('instagram'))
        warp.EXTRA['instagram'] = ['socks5://127.0.0.1:40101']
        self.assertTrue(warp.uses('instagram'))
        self.assertEqual(warp.exits('instagram'), ['socks5://127.0.0.1:40101'])

    def test_a_configured_instagram_pool_is_tried_before_the_paid_proxy(self):
        warp.PLATFORMS.add('instagram')
        warp.EXTRA['instagram'] = ['socks5://127.0.0.1:40101']
        web.PROXY_FIRST_PLATFORMS = {'instagram'}
        web.CHEAP_LOCAL = 'http://cheap.example:9'
        jid = web.new_job('https://www.instagram.com/p/BQ0eAlwhDrw/', '720', '203.0.113.212')
        it = web.JOBS[jid]['items'][0]
        web._assign_initial_proxy(it, web.JOBS[jid])
        self.assertEqual((it['proxy_tier'], it['warp_exit']), ('warp', 'socks5://127.0.0.1:40101'))

    def test_pick_prefers_an_exit_whose_address_is_not_flagged(self):
        self.state(self.OFFICIAL, ip='104.28.222.16')
        self.state(self.EXTRA[0], ip='104.28.222.16')
        self.state(self.EXTRA[1], ip='104.28.222.18')
        warp.flag_ip('104.28.222.16')
        self.assertEqual({warp.pick('youtube') for _ in range(6)}, {self.EXTRA[1]})

    def test_a_bot_check_sets_aside_every_exit_on_the_same_address(self):
        self.state(self.OFFICIAL, ip='104.28.222.16')
        self.state(self.EXTRA[0], ip='104.28.222.16')
        self.state(self.EXTRA[1], ip='104.28.222.18')
        warp.bad(self.OFFICIAL)
        self.assertTrue(os.path.exists(os.path.join(self.dir, 'request')))
        self.assertFalse(os.path.exists(os.path.join(self.dir, 'request.40001')))  # siblings renew later, one at a time
        self.assertTrue(warp.ip_flagged('104.28.222.16'))
        self.assertEqual({warp.pick('youtube') for _ in range(6)}, {self.EXTRA[1]})
        # after the set-aside time, a clean address is still preferred over the flagged ones
        warp._COOLING[self.OFFICIAL] = (time.time() - 1, 1)
        warp._COOLING[self.EXTRA[0]] = (time.time() - 1, 1)
        self.assertEqual({warp.pick('youtube') for _ in range(6)}, {self.EXTRA[1]})

    def test_when_every_exit_is_on_a_flagged_address_one_is_still_tried(self):
        for url in (self.OFFICIAL, *self.EXTRA):
            self.state(url, ip='104.28.222.16')
        warp.flag_ip('104.28.222.16')
        self.assertIsNotNone(warp.pick('youtube'))
        self.assertTrue(warp.usable('youtube'))

    def test_youtube_through_a_socks_exit_is_asked_over_ipv4_only(self):
        item = {'platform': 'youtube', 'url': 'u', 'title': '', 'error': '', 'percent': 0, 'files': []}
        log = engine._Log(item)
        opts = engine._options('720', '/tmp', item, [], log, {'proxy': self.OFFICIAL})
        self.assertEqual(opts['source_address'], '0.0.0.0')
        opts = engine._options('720', '/tmp', item, [], log, {'proxy': 'http://cheap.example:9'})
        self.assertNotIn('source_address', opts)
        item['platform'] = 'vimeo'
        opts = engine._options('720', '/tmp', item, [], log, {'proxy': self.OFFICIAL})
        self.assertNotIn('source_address', opts)


class AllRoutesTest(unittest.TestCase):
    def test_retryable_and_final_failures(self):
        r = web._retryable
        self.assertTrue(r("ERROR: [youtube] x: Unable to download API page: [Errno 111] Connection refused", ''))
        self.assertTrue(r('HTTP Error 429: Too Many Requests', ''))
        self.assertTrue(r('HTTP Error 403: Forbidden', ''))
        self.assertTrue(r('The site refused to send this file to our server.', ''))
        self.assertTrue(r('This video is not available in your country', ''))
        self.assertTrue(r("No remote IPv6 addresses available for connect. Can't use \"2001:db8::1\" as source address", ''))
        self.assertFalse(r('ERROR: [twitter] 1: No video could be found in this tweet', ''))
        self.assertFalse(r('ERROR: Unsupported URL: https://diskwala.com/app/1', ''))
        self.assertFalse(r('Private video. Sign in if you have been granted access', ''))
        self.assertFalse(r('', 'This video is longer than 60 minutes. The limit on this website is 60 minutes.'))
        self.assertFalse(r('', "Collections aren't supported. Paste each video link separately."))
        self.assertFalse(r('This video has been removed by the uploader', ''))

    def test_mobile_facebook_becomes_desktop(self):
        self.assertEqual(engine.desktop_link('https://m.facebook.com/story.php?id=1'), 'https://www.facebook.com/story.php?id=1')
        self.assertEqual(engine.desktop_link('https://mbasic.facebook.com/reel/1'), 'https://www.facebook.com/reel/1')
        self.assertEqual(engine.desktop_link('https://mobile.twitter.com/a/status/1'), 'https://x.com/a/status/1')
        self.assertEqual(engine.desktop_link('https://vimeo.com/1'), 'https://vimeo.com/1')
        self.assertTrue(engine.clean_link('https://m.facebook.com/watch/?v=1').startswith('https://www.facebook.com/'))

    def test_dead_local_exit_is_skipped(self):
        import socket as _s
        warp.HEALTH_CHECK = True
        self.addCleanup(setattr, warp, 'HEALTH_CHECK', False)
        sock = _s.socket(); sock.bind(('127.0.0.1', 0)); sock.listen(1)
        self.addCleanup(sock.close)
        live = f'socks5://127.0.0.1:{sock.getsockname()[1]}'
        probe = _s.socket(); probe.bind(('127.0.0.1', 0)); dead_port = probe.getsockname()[1]; probe.close()
        dead = f'socks5://127.0.0.1:{dead_port}'
        warp._ALIVE.clear()
        self.assertTrue(warp.alive(live))
        self.assertFalse(warp.alive(dead))
        self.assertTrue(warp.alive('http://gw.example.com:823'))
        warp.mark_dead(live)
        self.assertFalse(warp.alive(live))
        warp._ALIVE.clear()

    def test_route_time_limit(self):
        it = {'route_started': time.time() - web.LINK_ROUTE_SECONDS - 5}
        self.assertFalse(web._route_time_left(it))
        self.assertTrue(web._route_time_left({}))


class ProtonTierTest(_CleanWeb, unittest.TestCase):
    """WARP exits first, then the Proton exits, then the paid proxy (skipped while it answers 407)."""
    WARP = ['socks5://127.0.0.1:40001', 'socks5://127.0.0.1:40002']
    PROTON = ['socks5://127.0.0.1:40201', 'socks5://127.0.0.1:40202']

    def setUp(self):
        super().setUp()
        self.dir = tempfile.mkdtemp()
        self._saved = (warp.PROXY_URL, warp.STATE_DIR, dict(warp.EXTRA), set(warp.PLATFORMS), web.ipv6pool.pick,
                       list(proton.EXITS), dict(proton.PLATFORM_EXITS), set(proton.PLATFORMS), web.PROXY_FIRST_PLATFORMS)
        warp.PROXY_URL, warp.STATE_DIR = '', self.dir
        warp.EXTRA = {'youtube': list(self.WARP), 'instagram': list(self.WARP)}
        warp.PLATFORMS = {'youtube', 'instagram'}
        proton.EXITS, proton.PLATFORMS = list(self.PROTON), {'youtube', 'instagram'}
        proton.PLATFORM_EXITS = {'youtube': [], 'instagram': []}
        web.ipv6pool.pick = lambda: None
        warp.clear()
        proton.clear()

    def tearDown(self):
        (warp.PROXY_URL, warp.STATE_DIR, warp.EXTRA, warp.PLATFORMS, web.ipv6pool.pick,
         proton.EXITS, proton.PLATFORM_EXITS, proton.PLATFORMS, web.PROXY_FIRST_PLATFORMS) = self._saved
        warp.clear()
        proton.clear()
        shutil.rmtree(self.dir, ignore_errors=True)
        super().tearDown()

    def plan_for(self, steps, ok_on):
        def plan(url, quality, photos_too, proxy=None, cookies=None, match_filter=None, source_address=None, notes=None):
            steps.append(proxy)
            if proxy not in ok_on:
                raise RuntimeError("ERROR: [youtube] x: Sign in to confirm you\u2019re not a bot")
            return {'title': 't', 'delivery': 'tunnel', 'reason': '',
                    'assets': [{'name': 'a.mp4', 'upstream': 'https://rr1.googlevideo.com/a', 'delivery': 'tunnel'}]}
        return plan

    def one_job(self, url='https://www.youtube.com/watch?v=aaaaaaaaaaa'):
        jid = web.new_job(url, '720', '203.0.113.220')
        job = web.JOBS[jid]
        return job, job['items'][0]

    def run_until_done(self, job, it, limit=12):
        for _ in range(limit):
            web._run_item(job, it, 'other')
            if it['state'] in ('done', 'error'):
                break

    def exhausted_cheap(self, ago=0):
        counter = web.proxycount.Counter('cheap')
        counter.refused('HTTP/1.1 407 TRAFFIC_EXHAUSTED')
        counter.refused_at = time.time() - ago
        web.COUNTERS['cheap'] = counter

    def test_proton_comes_after_every_warp_exit_and_is_untagged(self):
        steps = []
        extract.plan = self.plan_for(steps, {self.PROTON[0]})
        job, it = self.one_job()
        self.run_until_done(job, it)
        self.assertEqual(it['state'], 'done')
        self.assertEqual(steps, [None, *self.WARP, self.PROTON[0]])
        self.assertEqual(it['proxy_tier'], 'proton')
        self.assertEqual(it.get('proxy_bytes', 0), 0)

    def test_a_refused_proton_exit_is_set_aside_and_the_next_one_tried(self):
        steps = []
        extract.plan = self.plan_for(steps, {self.PROTON[1]})
        job, it = self.one_job()
        self.run_until_done(job, it)
        self.assertEqual(it['state'], 'done')
        self.assertEqual(steps[-2:], [self.PROTON[0], self.PROTON[1]])
        self.assertNotEqual(proton.pick('youtube'), self.PROTON[0])

    def test_every_hop_is_tried_once_then_the_paid_proxy(self):
        web.CHEAP_LOCAL = 'http://cheap.example:9'
        steps = []
        extract.plan = self.plan_for(steps, {web.proxycount.tagged('http://cheap.example:9', 'x')})
        job, it = self.one_job()
        self.run_until_done(job, it)
        self.assertEqual(it['proxy_tier'], 'cheap')
        self.assertEqual(steps[:5], [None, *self.WARP, *self.PROTON][:5])
        self.assertEqual(len(steps), 6)

    def test_a_paid_proxy_that_answered_407_is_skipped(self):
        web.CHEAP_LOCAL = 'http://cheap.example:9'
        self.exhausted_cheap()
        steps = []
        extract.plan = self.plan_for(steps, set())
        job, it = self.one_job()
        self.run_until_done(job, it)
        self.assertEqual(it['state'], 'error')
        self.assertEqual(steps, [None, *self.WARP, *self.PROTON])

    def test_an_old_407_is_tried_again(self):
        web.CHEAP_LOCAL = 'http://cheap.example:9'
        self.exhausted_cheap(ago=web.PROXY_EXHAUSTED_SKIP_SECONDS + 5)
        job, it = self.one_job()
        self.assertFalse(web._proxy_exhausted('cheap'))
        self.assertTrue(web._paid_ready('cheap'))

    def test_instagram_goes_warp_then_proton_then_the_paid_proxy(self):
        web.PROXY_FIRST_PLATFORMS = {'instagram'}
        web.CHEAP_LOCAL = 'http://cheap.example:9'
        job, it = self.one_job('https://www.instagram.com/p/BQ0eAlwhDrw/')
        web._assign_initial_proxy(it, job)
        self.assertEqual(it['proxy_tier'], 'warp')
        for _ in self.WARP[1:]:
            self.assertTrue(web._advance_proxy(it, job))
            self.assertEqual(it['proxy_tier'], 'warp')
        self.assertTrue(web._advance_proxy(it, job))
        self.assertEqual((it['proxy_tier'], it['proton_exit']), ('proton', self.PROTON[0]))
        self.assertTrue(web._advance_proxy(it, job))
        self.assertEqual(it['proton_exit'], self.PROTON[1])
        self.assertTrue(web._advance_proxy(it, job))
        self.assertEqual(it['proxy_tier'], 'direct')   # it started on WARP, so the server's own address is still untried
        self.assertTrue(web._advance_proxy(it, job))
        self.assertEqual(it['proxy_tier'], 'cheap')

    def test_instagram_skips_an_exhausted_paid_proxy_at_the_start(self):
        web.PROXY_FIRST_PLATFORMS = {'instagram'}
        warp.EXTRA['instagram'] = []
        proton.EXITS = []
        web.CHEAP_LOCAL = 'http://cheap.example:9'
        self.exhausted_cheap()
        job, it = self.one_job('https://www.instagram.com/p/BQ0eAlwhDrw/')
        web._assign_initial_proxy(it, job)
        self.assertIsNone(it.get('proxy_tier'))

    def test_without_the_setting_nothing_changes(self):
        proton.EXITS = []
        warp.EXTRA = {'youtube': [], 'instagram': []}
        self.assertFalse(proton.enabled())
        job, it = self.one_job()
        self.assertFalse(web._advance_proxy(it, job))

    def test_other_platforms_do_not_use_proton_when_the_fallback_is_off(self):
        saved = proton.FALLBACK_OTHERS
        proton.FALLBACK_OTHERS = False
        try:
            self.assertEqual(proton.exits('vimeo'), [])
            self.assertIsNone(proton.pick('vimeo'))
        finally:
            proton.FALLBACK_OTHERS = saved

    def test_more_configs_are_just_more_ports(self):
        proton.EXITS.append('socks5://127.0.0.1:40203')
        first = proton.pick('youtube')
        self.assertEqual(first, proton.EXITS[0])
        self.assertEqual(proton.pick('youtube', (first,)), proton.EXITS[1])
        self.assertIsNone(proton.pick('youtube', tuple(proton.EXITS)))

    def test_youtube_can_prefer_a_working_exit_first(self):
        milan = 'socks5://127.0.0.1:40202'
        proton.PLATFORM_EXITS['youtube'] = [milan, self.PROTON[0]]
        self.assertEqual(proton.exits('youtube'), [milan, self.PROTON[0]])
        self.assertEqual(proton.pick('youtube'), milan)
        self.assertEqual(proton.exits('instagram'), self.PROTON)
        self.assertEqual(proton.pick('instagram'), self.PROTON[0])
