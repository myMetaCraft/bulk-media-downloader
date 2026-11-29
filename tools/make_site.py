"""Writes the website into site/ (run: python tools/make_site.py). Static pages, no tracking, no cookies."""
import os, json, html, datetime

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = os.path.join(ROOT, 'site')
DOMAIN = 'https://bulkmediadownloader.com'
DOWNLOAD = 'https://github.com/myMetaCraft/bulk-media-downloader/releases/latest/download/BulkMediaDownloader-Setup.exe'
VERSION = open(os.path.join(ROOT, 'VERSION')).read().strip()
TODAY = datetime.date.today().isoformat()
NAME = 'Bulk Media Downloader'

CSS = """
:root{--paper:#eef1f6;--card:#fff;--ink:#0e1b2e;--muted:#55657c;--line:#d5dce7;--cobalt:#2346d9;--cobalt-dark:#1a36ad;--marker:#f6d743}
*{box-sizing:border-box}
html{-webkit-text-size-adjust:100%}
body{margin:0;background:var(--paper);color:var(--ink);font:17px/1.65 "Segoe UI Variable Text","Segoe UI",system-ui,-apple-system,"Helvetica Neue",Arial,sans-serif}
a{color:var(--cobalt);text-underline-offset:3px}
:focus-visible{outline:3px solid var(--cobalt);outline-offset:2px}
.wrap{max-width:1080px;margin:0 auto;padding:0 24px}
.top{display:flex;align-items:center;gap:12px;padding:18px 0}
.top a.brand{display:flex;align-items:center;gap:10px;color:var(--ink);text-decoration:none;font-weight:650}
.top img{width:32px;height:32px;border-radius:8px}
.top nav{margin-left:auto;display:flex;gap:18px;font-size:15px;flex-wrap:wrap}
.top nav a{color:var(--muted);text-decoration:none}
.top nav a:hover{color:var(--ink)}
@media(max-width:700px){.top{flex-wrap:wrap}.top nav{margin-left:0;width:100%;overflow-x:auto;flex-wrap:nowrap;gap:16px;font-size:14px;white-space:nowrap;padding-bottom:4px}}
h1,h2,h3{font-family:"Segoe UI Variable Display","Segoe UI",system-ui,-apple-system,sans-serif;line-height:1.15;letter-spacing:-.015em}
h1{font-size:clamp(36px,6vw,64px);margin:24px 0 16px;font-weight:750;max-width:14em}
h1 .m{background:linear-gradient(transparent 60%,var(--marker) 60% 92%,transparent 92%)}
.sub h1{font-size:clamp(32px,5vw,50px)}
h2{font-size:clamp(26px,3.4vw,34px);margin:64px 0 14px;font-weight:700}
h3{font-size:19px;margin:0 0 6px;font-weight:650}
p.lead{font-size:20px;color:var(--muted);max-width:36em;margin:0 0 26px}
.cta{display:flex;gap:16px;align-items:center;flex-wrap:wrap}
.btn{display:inline-block;background:var(--cobalt);color:#fff;text-decoration:none;font-weight:650;padding:15px 26px;border-radius:12px;font-size:18px}
.btn:hover{background:var(--cobalt-dark)}
.small{font-size:14px;color:var(--muted)}
.hero{display:grid;grid-template-columns:minmax(0,.85fr) minmax(0,1.15fr);gap:40px;align-items:center;padding:10px 0 20px}
.hero h1{font-size:clamp(36px,5.2vw,60px)}
@media(max-width:880px){.hero{grid-template-columns:1fr}}
.demo{background:var(--card);border:1px solid var(--line);border-radius:18px;padding:18px;display:grid;grid-template-columns:1fr auto 1fr;gap:12px;align-items:center;font:13px/1.9 Consolas,"Cascadia Mono",ui-monospace,monospace}
.demo .col{background:#f6f8fb;border-radius:10px;padding:10px 12px;overflow:hidden}
.demo .col div{white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.demo .arrow{font:700 26px system-ui;color:var(--cobalt)}
.demo .files div::before{content:"";display:inline-block;width:8px;height:8px;border-radius:2px;background:var(--cobalt);margin-right:8px}
.demo .files div.ph::before{background:var(--marker)}
.cap{grid-column:1/-1;font:13px/1.4 system-ui;color:var(--muted);margin:2px 2px 0}
ol.steps{list-style:none;padding:0;margin:0;display:grid;grid-template-columns:repeat(3,1fr);gap:16px;counter-reset:s}
@media(max-width:780px){ol.steps{grid-template-columns:1fr}}
ol.steps li{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:18px 20px;counter-increment:s}
ol.steps li::before{content:counter(s);display:inline-grid;place-items:center;width:30px;height:30px;border-radius:50%;background:var(--ink);color:#fff;font-weight:700;margin-bottom:10px}
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(185px,1fr));gap:14px}
.card{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:18px 20px}
.card a.more{font-size:15px}
.why{display:grid;grid-template-columns:repeat(auto-fit,minmax(280px,1fr));gap:10px 34px}
.why p{margin:4px 0 14px;color:var(--muted)}
.why h3{margin-top:8px}
details{background:var(--card);border:1px solid var(--line);border-radius:12px;padding:14px 18px;margin-bottom:10px}
summary{cursor:pointer;font-weight:600}
details p{margin:10px 0 2px;color:var(--muted)}
.note{border-left:4px solid var(--marker);background:#fff;padding:14px 18px;border-radius:0 12px 12px 0;margin:28px 0}
.prose{max-width:46em}
.prose p,.prose li{color:#24344b}
.crumbs{font-size:14px;color:var(--muted);margin-top:10px}
.crumbs a{color:var(--muted)}
.end{background:var(--ink);color:#fff;border-radius:20px;padding:34px;margin:70px 0 30px;display:flex;gap:20px;align-items:center;flex-wrap:wrap}
.end h2{margin:0;color:#fff;font-size:28px}
.end .btn{background:var(--marker);color:var(--ink);margin-left:auto}
footer{border-top:1px solid var(--line);padding:24px 0 40px;font-size:14px;color:var(--muted)}
footer nav{display:flex;gap:16px;flex-wrap:wrap;margin-bottom:10px}
footer a{color:var(--muted)}
.ad-slot{margin:18px 0;min-height:90px;display:flex;align-items:center;justify-content:center;background:#f3f5f8;border:1px dashed #c5ceda;border-radius:12px;color:#7b8798;font-size:12px;letter-spacing:.08em;text-transform:uppercase}
.platforms{display:grid;grid-template-columns:repeat(auto-fill,minmax(200px,1fr));gap:12px}
.plat{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:16px 16px 14px}
.plat h3{margin:0 0 8px}
.badges{display:flex;gap:6px;flex-wrap:wrap}
.badge{font-size:12px;font-weight:700;letter-spacing:.02em;padding:3px 8px;border-radius:999px}
.badge.v{background:#e7eefe;color:#2346d9}
.badge.p{background:#fff4c8;color:#6a4e00}
.plat p{margin:8px 0 0;color:var(--muted);font-size:14px}
.ad-slot .ad-placeholder{padding:28px 12px}
.social-bar{position:sticky;bottom:0;z-index:30;margin:18px 0 0;min-height:52px}
.plans{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:16px;margin:20px 0 28px}
.plan{background:var(--card);border:1px solid var(--line);border-radius:16px;padding:22px}
.plan h2{margin:0 0 8px;font-size:28px}
.plan.featured{border-color:var(--cobalt);box-shadow:0 0 0 1px var(--cobalt)}
.plan .price{font:750 36px/1 "Segoe UI Variable Display","Segoe UI",system-ui,sans-serif;margin:8px 0}
.plan button[disabled]{background:#9aa7bd;color:#fff;border:0;border-radius:12px;padding:12px 18px;font:650 16px/1 system-ui,sans-serif}
html.no-ads .ad-slot,html.no-ads .social-bar,html.no-ads .ad-interstitial{display:none !important}
.ad-interstitial{position:fixed;inset:0;background:rgba(14,27,46,.55);display:grid;place-items:center;z-index:50;padding:18px}
.ad-interstitial[hidden]{display:none}
.ad-card{background:#fff;border-radius:16px;padding:18px;max-width:420px;width:100%;box-shadow:0 20px 50px rgba(0,0,0,.2)}
.ad-card h3{margin:0 0 8px}
.ad-card button{width:100%;margin-top:12px;border:0;border-radius:12px;padding:14px;background:var(--cobalt);color:#fff;font:650 16px/1 system-ui,sans-serif;cursor:pointer}
.ad-card button:hover{background:var(--cobalt-dark)}
"""

API = 'https://bulk-media-downloader-production.up.railway.app'
API_FALLBACK = 'https://api.bulkmediadownloader.com'

STRINGS = {
    'en': {
        'nav_home': 'Home', 'nav_reels': 'Instagram Reels', 'nav_photos': 'Instagram photos',
        'nav_tiktok': 'TikTok', 'nav_shorts': 'YouTube Shorts', 'nav_videos': 'YouTube videos',
        'nav_privacy': 'Privacy', 'nav_terms': 'Terms',
        'end_h_tool': 'Need 100 links at once, or 4K?', 'end_h_plain': 'Paste the links. Get the files.',
        'end_btn': 'Get the free Windows app',
        'footer_note': 'Download only what you created or have permission to use. Bulk Media Downloader is not affiliated with Instagram, Meta, TikTok, YouTube, X, Facebook, Pinterest or Reddit; their names are used only to say which links the site reads.',
        'ad_label': 'Advertisement', 'ad_title': 'Advertisement', 'continue_zip': 'Continue to ZIP',
        'links_label': 'Videos and photos from YouTube, Instagram, TikTok, Facebook, X, Pinterest, Reddit, Vimeo, Dailymotion and more',
        'links_ph': 'https://www.youtube.com/watch?v=...\nhttps://www.instagram.com/p/...\nhttps://www.pinterest.com/pin/...',
        'fmt_label': 'Format', 'q_label': 'Quality', 'fmt_auto': 'Auto (video or photos)', 'fmt_mp4': 'Video (MP4)', 'fmt_mp3': 'Audio (MP3)',
        'q720': 'Up to 720p', 'q480': 'Up to 480p', 'q360': 'Up to 360p',
        'hint': 'Up to 33 links at once. Auto saves the video, the photos, or both. When a site allows it, the file downloads in your browser; otherwise the server streams or prepares it. Files the server holds are deleted after one hour.',
        'path_direct': 'your browser', 'path_tunnel': 'streamed', 'path_server': 'server', 'path_mixed': 'browser + server',
        'building': 'Building the ZIP in your browser…', 'zip_fail': 'The ZIP could not be built in the browser. Try again.',
        'kinds_empty': 'links. Paste them below.', 'download': 'Download',
        'one_link': 'link', 'few_links': 'links', 'many_links': 'links',
        'over_max': 'Up to {n} at once here.',
        'name_instagram': 'Instagram', 'name_tiktok': 'TikTok', 'name_youtube': 'YouTube',
        'name_x': 'X', 'name_facebook': 'Facebook', 'name_vimeo': 'Vimeo', 'name_other': 'Link',
        'state_queued': 'queued', 'state_extracting': 'checking', 'state_downloading': 'downloading', 'state_done': 'done', 'state_error': 'error',
        'of': 'of', 'done_word': 'done', 'keep_open': 'Keep this page open.', 'packing': 'Preparing the ZIP…',
        'downloaded_hour': 'downloaded. Available for one hour.',
        'nothing': 'Nothing could be downloaded from these links.',
        'zip_btn': 'Download all (ZIP)',
        'server_down': 'The server did not answer. Please try again.',
        'turnstile_wait': 'Confirm the check above, then press Download.',
        'name_pinterest': 'Pinterest', 'name_reddit': 'Reddit', 'name_dailymotion': 'Dailymotion',
        'name_imgur': 'Imgur', 'name_flickr': 'Flickr', 'name_wikimedia': 'Wikimedia',
    },
}

TOOL_CSS = """
.tool{background:var(--card);border:1px solid var(--line);border-radius:20px;padding:20px;box-shadow:0 1px 0 var(--line)}
.tool .cnt{display:flex;align-items:baseline;gap:10px;min-height:40px;margin-bottom:8px}
.tool .cnt b{font:750 34px/1 "Segoe UI Variable Display","Segoe UI",system-ui,sans-serif;font-variant-numeric:tabular-nums;background:linear-gradient(transparent 58%,var(--marker) 58% 92%,transparent 92%);padding:0 4px}
.tool .cnt span{color:var(--muted);font-size:15px}
.tool textarea{width:100%;min-height:170px;resize:vertical;border:1px solid var(--line);border-radius:12px;padding:12px 14px;background:#f8fafc;font:14px/1.6 Consolas,"Cascadia Mono",ui-monospace,monospace;color:var(--ink)}
.tool .row{display:flex;gap:10px;margin-top:12px;flex-wrap:wrap}
.tool select{border:1px solid var(--line);border-radius:10px;padding:12px;background:#fff;font:inherit;font-size:16px;color:var(--ink)}
.tool button.go{flex:1;min-width:180px;border:0;border-radius:12px;padding:14px;background:var(--cobalt);color:#fff;font:650 17px/1 system-ui,sans-serif;cursor:pointer}
.tool button.go:hover{background:var(--cobalt-dark)}
.tool button.go:disabled{background:#9aa7bd;cursor:not-allowed}
.tool .err{color:#c23b3b;font-size:14px;margin-top:8px;min-height:1em}
.tool .hint{font-size:13.5px;color:var(--muted);margin-top:8px}
.res{margin-top:14px;border-top:1px solid var(--line);padding-top:12px}
.res .it>div{min-width:0}
.res .it{display:grid;grid-template-columns:74px minmax(0,1fr) auto;gap:10px;align-items:center;padding:7px 0;border-bottom:1px solid #edf0f5;font-size:14px}
.res .it:last-child{border-bottom:0}
.res .src{font-size:12px;color:var(--muted)}
.res .t{white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.res .e{color:#c23b3b;font-size:13px}
.res .st{font-size:13px;white-space:nowrap;color:var(--muted)}
.res .st.done{color:#148a5b}
.res .bar{height:5px;background:#e7ebf2;border-radius:3px;overflow:hidden;margin-top:4px}
.res .bar i{display:block;height:100%;background:var(--cobalt);transition:width .4s}
.res .files a{display:block;font-size:13px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.zip{display:flex;gap:12px;align-items:center;flex-wrap:wrap;background:#f6f8fb;border-radius:12px;padding:12px 14px;margin-bottom:10px}
.zip a{background:var(--ink);color:#fff;text-decoration:none;font-weight:650;padding:11px 18px;border-radius:10px}
.zip span{font-size:13.5px;color:var(--muted)}
.zip button{background:var(--ink);color:#fff;border:0;font-weight:650;padding:11px 18px;border-radius:10px;cursor:pointer;font-size:16px}
.zip button:hover{background:#000}
@media(max-width:600px){.tool button.go,.tool select{width:100%}.res .it{grid-template-columns:minmax(0,1fr) auto}}
@media(prefers-reduced-motion:reduce){.res .bar i{transition:none}}
"""

TOOL = """<div class="tool" id="tool">
  <div class="cnt" aria-live="polite"><b id="n">0</b><span id="kinds">links. Paste them below.</span></div>
  <label for="links" class="small" data-i18n="links_label" style="display:block;margin-bottom:6px">Links from YouTube, Instagram, TikTok, X, Facebook and more</label>
  <textarea id="links" spellcheck="false" data-i18n-placeholder="links_ph" placeholder="https://www.youtube.com/watch?v=...&#10;https://www.instagram.com/reel/...&#10;https://www.tiktok.com/@name/video/..."></textarea>
  <div class="row">
    <select id="format" data-i18n-label="fmt_label" aria-label="Format"><option value="auto" data-i18n="fmt_auto">Auto (video or photos)</option><option value="mp4" data-i18n="fmt_mp4">Video (MP4)</option><option value="mp3" data-i18n="fmt_mp3">Audio (MP3)</option></select>
    <select id="quality" data-i18n-label="q_label" aria-label="Quality"><option value="720" data-i18n="q720">Up to 720p</option><option value="480" data-i18n="q480">Up to 480p</option><option value="360" data-i18n="q360">Up to 360p</option></select>
    <button class="go" id="go" type="button" disabled data-i18n="download">Download</button>
  </div>
  <div id="turnstile" hidden></div>
  <div class="err" id="err" role="alert"></div>
  <div class="hint" data-i18n="hint">Up to 33 links at once. Auto saves the video, the photos, or both. When a site allows it, the file downloads in your browser; otherwise the server streams or prepares it.</div>
  <div class="res" id="res" hidden></div>
</div>
<div id="gate" class="ad-interstitial" hidden>
  <div class="ad-card" role="dialog" aria-modal="true" aria-labelledby="gate-title">
    <h3 id="gate-title" data-i18n="ad_title">Advertisement</h3>
    <div class="ad-slot" data-ad="interstitial">
<!-- AD:interstitial
     Paste an Adsterra or PropellerAds tag inside this element, in place of the placeholder.
     Google AdSense usually disallows sites that download YouTube videos, so do not use it here.
     This slot is the only one shown before the ZIP. There is no ad per link.
-->
      <div class="ad-placeholder" data-i18n="ad_label">Advertisement</div>
    </div>
    <button type="button" id="gate-go" data-i18n="continue_zip">Continue to ZIP</button>
  </div>
</div>"""

TOOL_JS = r"""<script>
(function () {
  var DEFAULT_API = '__API__', FALLBACK = '__API2__';
  var params = new URLSearchParams(location.search);
  var explicit = params.get('api') || window.BMD_API || '';
  var base = String(explicit || DEFAULT_API).replace(/\/$/, '');
  var canFallback = !explicit;
  var MAX = 33, turnstileKey = null, pendingZip = null;
  var $ = function (id) { return document.getElementById(id); };
  var job = null, timer = null;
  function t(k) { return (window.bmdT && window.bmdT(k)) || k; }
  function plural(n) { return n === 1 ? t('one_link') : t('many_links'); }
  function pname(p) { return t('name_' + p) || t('name_other'); }
  function once(url, path, opt) {
    return fetch(url + path, opt).then(function (r) {
      return r.json().catch(function () { return {}; }).then(function (j) {
        if (!r.ok) throw new Error(j.error || t('server_down'));
        return j;
      });
    });
  }
  function call(path, opt) {
    opt = opt || {};
    var headers = opt.headers || {};
    try { var key = localStorage.getItem('bmd-license'); if (key) headers.Authorization = 'Bearer ' + key; } catch (e) {}
    opt.headers = headers;
    return once(base, path, opt).catch(function (e) {
      if (canFallback && base !== FALLBACK && e instanceof TypeError) {
        base = FALLBACK; canFallback = false;
        return once(base, path, opt);
      }
      throw e;
    });
  }
  function platformOf(u) {
    var h = u.toLowerCase().replace(/^https?:\/\//, '').split('/')[0].split(':')[0];
    if (/(^|\.)instagram\.com$/.test(h) || h === 'instagr.am') return 'instagram';
    if (/(^|\.)tiktok\.com$/.test(h)) return 'tiktok';
    if (/(^|\.)(youtube\.com|youtu\.be|youtube-nocookie\.com)$/.test(h)) return 'youtube';
    if (/(^|\.)(twitter\.com|x\.com)$/.test(h)) return 'x';
    if (/(^|\.)(facebook\.com|fb\.watch|fb\.com)$/.test(h)) return 'facebook';
    if (/(^|\.)vimeo\.com$/.test(h)) return 'vimeo';
    if (/(^|\.)(dailymotion\.com|dai\.ly)$/.test(h)) return 'dailymotion';
    if (/(^|\.)pinterest\.[a-z.]+$/.test(h) || h === 'pin.it') return 'pinterest';
    if (/(^|\.)reddit\.com$/.test(h) || h === 'redd.it' || /(^|\.)redd\.it$/.test(h)) return 'reddit';
    if (/(^|\.)wikimedia\.org$/.test(h) || /(^|\.)wikipedia\.org$/.test(h)) return 'wikimedia';
    if (/(^|\.)imgur\.com$/.test(h)) return 'imgur';
    if (/(^|\.)flickr\.com$/.test(h) || h === 'flic.kr') return 'flickr';
    return 'other';
  }
  function normState(s) {
    if (s === 'waiting') return 'queued';
    if (s === 'working') return 'downloading';
    if (s === 'failed') return 'error';
    return s;
  }
  function links() {
    var seen = {}, out = [], m, re = /https?:\/\/[^\s<>"'`]+/gi, text = $('links').value;
    while ((m = re.exec(text))) { var u = m[0].replace(/[.,;:!?)\]}>]+$/, ''); var k = u.split('#')[0]; if (!seen[k]) { seen[k] = 1; out.push(u); } }
    return out;
  }
  function syncFormat() { $('quality').disabled = $('format').value === 'mp3'; }
  function count() {
    var ls = links(), c = {};
    $('n').textContent = ls.length;
    ls.forEach(function (u) { var p = platformOf(u); c[p] = (c[p] || 0) + 1; });
    var parts = Object.keys(c).map(function (p) { return c[p] + ' ' + pname(p); });
    $('kinds').textContent = ls.length ? (ls.length + ' ' + plural(ls.length) + ': ' + parts.join(', ') + (ls.length > MAX ? '. ' + t('over_max').replace('{n}', MAX) : '')) : t('kinds_empty');
    $('go').disabled = !ls.length || ls.length > MAX || (job && !job.done);
    $('go').textContent = ls.length ? (t('download') + ' ' + ls.length + ' ' + plural(ls.length)) : t('download');
  }
  function el(tag, cls, text) { var e = document.createElement(tag); if (cls) e.className = cls; if (text !== undefined) e.textContent = text; return e; }
  function size(b) { return b > 1e9 ? (b / 1e9).toFixed(1) + ' GB' : b > 1e6 ? Math.round(b / 1e6) + ' MB' : Math.max(1, Math.round(b / 1e3)) + ' KB'; }
  function full(u) { return u.charAt(0) === '/' ? base + u : u; }
  var CRC = (function () {
    var table = new Uint32Array(256), n, k, c;
    for (n = 0; n < 256; n++) { c = n; for (k = 0; k < 8; k++) c = (c & 1) ? (0xedb88320 ^ (c >>> 1)) : (c >>> 1); table[n] = c >>> 0; }
    return table;
  })();
  function crc32(data) {
    var c = 0xffffffff, i;
    for (i = 0; i < data.length; i++) c = CRC[(c ^ data[i]) & 255] ^ (c >>> 8);
    return (c ^ 0xffffffff) >>> 0;
  }
  function le(n, bytes) {
    var out = new Uint8Array(bytes), i;
    for (i = 0; i < bytes; i++) { out[i] = n & 255; n = Math.floor(n / 256); }
    return out;
  }
  function zipStore(files) {
    var parts = [], central = [], offset = 0, enc = new TextEncoder();
    files.forEach(function (file) {
      var name = enc.encode(file.name), crc = crc32(file.data), local = [
        le(0x04034b50, 4), le(20, 2), le(0, 2), le(0, 2), le(0, 2), le(0, 2),
        le(crc, 4), le(file.data.length, 4), le(file.data.length, 4), le(name.length, 2), le(0, 2), name
      ];
      var localSize = local.reduce(function (sum, part) { return sum + part.length; }, 0);
      parts.push.apply(parts, local); parts.push(file.data);
      central.push(le(0x02014b50, 4), le(20, 2), le(20, 2), le(0, 2), le(0, 2), le(0, 2), le(0, 2),
        le(crc, 4), le(file.data.length, 4), le(file.data.length, 4), le(name.length, 2), le(0, 2), le(0, 2),
        le(0, 2), le(0, 2), le(0, 4), le(offset, 4), name);
      offset += localSize + file.data.length;
    });
    var cdSize = central.reduce(function (sum, part) { return sum + part.length; }, 0);
    parts.push.apply(parts, central);
    parts.push(le(0x06054b50, 4), le(0, 2), le(0, 2), le(files.length, 2), le(files.length, 2), le(cdSize, 4), le(offset, 4), le(0, 2));
    return new Blob(parts, {type: 'application/zip'});
  }
  function uniqueName(name, used) {
    var next = name, k = 2;
    while (used[next]) { var dot = name.lastIndexOf('.'); next = (dot > 0 ? name.slice(0, dot) + ' (' + k + ')' + name.slice(dot) : name + ' (' + k + ')'); k++; }
    used[next] = 1;
    return next;
  }
  function pathText(kind) { return t('path_' + kind) || ''; }
  function fetchBytes(link) {
    return fetch(full(link.url), {mode: 'cors'}).then(function (r) {
      if (!r.ok) throw new Error('http ' + r.status);
      return r.arrayBuffer();
    }).then(function (buf) { return new Uint8Array(buf); });
  }
  function buildClientZip() {
    $('err').textContent = t('building');
    var used = {}, files = [], failures = [], chain = Promise.resolve();
    job.items.forEach(function (item) {
      if (!item.links || !item.links.length) {
        if (item.error) failures.push(item.url + '\n  ' + item.error);
        return;
      }
      item.links.forEach(function (link, index) {
        chain = chain.then(function () {
          return fetchBytes(link).catch(function () {
            if ((link.delivery || item.delivery) !== 'direct') throw new Error(t('zip_fail'));
            return call('/api/jobs/' + job.id + '/fallback', {method: 'POST', headers: {'Content-Type': 'application/json'}, body: JSON.stringify({n: item.n, i: index})})
              .then(function (updated) {
                job = updated;
                var again = job.items[item.n].links[index];
                item.delivery = job.items[item.n].delivery;
                return fetchBytes(again);
              });
          }).then(function (data) { files.push({name: uniqueName(link.name || 'file', used), data: data}); });
        });
      });
    });
    chain.then(function () {
      if (!files.length) { $('err').textContent = t('nothing'); return; }
      if (failures.length) files.push({name: 'failures.txt', data: new TextEncoder().encode('Bulk Media Downloader\nThese links could not be downloaded.\n\n' + failures.join('\n\n') + '\n')});
      var blob = zipStore(files), a = document.createElement('a');
      a.href = URL.createObjectURL(blob);
      a.download = 'Bulk Media Downloader.zip';
      document.body.appendChild(a); a.click(); a.remove();
      $('err').textContent = '';
      renderJob();
    }).catch(function (e) { $('err').textContent = e.message || t('zip_fail'); });
  }
  function renderJob() {
    var box = $('res'); box.hidden = false; box.replaceChildren();
    var ok = job.items.filter(function (i) { return normState(i.state) === 'done' && i.links && i.links.length; }).length;
    if (job.done && (job.client_zip || job.zip)) {
      var z = el('div', 'zip'), b = el('button', '', t('zip_btn'));
      b.type = 'button';
      b.onclick = function () {
        pendingZip = 'client';
        var ads = window.BMD_ADS || {}, slot = (ads.slots || {}).interstitial || {};
        if (slot.html && window.bmdAdCapOk && !window.bmdAdCapOk()) { buildClientZip(); return; }
        var box = document.querySelector('[data-ad="interstitial"]');
        if (slot.html && box && window.bmdMountAd) window.bmdMountAd(box, slot.html);
        if (slot.html && window.bmdAdMark) window.bmdAdMark();
        $('gate').hidden = false; $('gate-go').focus();
      };
      z.append(b);
      z.append(el('span', '', ok + ' ' + t('of') + ' ' + job.items.length + ' ' + t('downloaded_hour')));
      box.append(z);
    } else if (job.done) {
      box.append(el('div', 'e', job.zip_error || t('nothing')));
    } else {
      var msg = (job.phase === 'packing' ? t('packing') : t('keep_open'));
      box.append(el('div', 'small', ok + ' ' + t('of') + ' ' + job.items.length + ' ' + t('done_word') + '. ' + msg));
    }
    job.items.forEach(function (i) {
      var st = normState(i.state);
      var row = el('div', 'it'), what = el('div');
      row.append(el('span', 'src', pname(i.platform)));
      what.append(el('div', 't', i.title || i.url));
      if (st === 'downloading' || st === 'extracting') { var bar = el('div', 'bar'), fill = el('i'); fill.style.width = Math.max(4, i.percent || 8) + '%'; bar.append(fill); what.append(bar); }
      if (i.error) what.append(el('div', 'e', i.error));
      row.append(what);
      var label = st === 'downloading' && i.percent ? (i.percent + '%') : (t('state_' + st) || st);
      if (st === 'done' && i.delivery) label += ' · ' + pathText(i.delivery);
      row.append(el('span', 'st ' + st, label));
      box.append(row);
    });
  }
  function poll() {
    call('/api/jobs/' + job.id).then(function (j) { job = j; renderJob(); count(); if (!j.done) timer = setTimeout(poll, 1500); })
      .catch(function (e) { $('err').textContent = e.message; timer = setTimeout(poll, 4000); });
  }
  function token() {
    if (!turnstileKey || !window.turnstile) return '';
    try { return turnstile.getResponse() || ''; } catch (e) { return ''; }
  }
  $('links').addEventListener('input', count);
  $('format').addEventListener('change', syncFormat);
  $('gate-go').onclick = function () { $('gate').hidden = true; if (pendingZip === 'client') buildClientZip(); else if (pendingZip) location.href = pendingZip; };
  $('go').onclick = function () {
    $('err').textContent = ''; clearTimeout(timer);
    if (turnstileKey && !token()) { $('err').textContent = t('turnstile_wait'); return; }
    if (window.bmdFireAd) { window.bmdFireAd('onclick'); window.bmdFireAd('popunder'); }
    $('go').disabled = true;
    var body = {text: $('links').value, format: $('format').value, quality: $('quality').value, turnstile: token()};
    call('/api/jobs', {method: 'POST', headers: {'Content-Type': 'application/json'}, body: JSON.stringify(body)})
      .then(function (j) {
        job = {id: j.id, done: false, phase: 'running', items: links().slice(0, MAX).map(function (u, n) { return {n: n, url: u, platform: platformOf(u), state: 'queued', percent: 0, title: '', error: '', links: []}; })};
        if (window.turnstile && turnstileKey) { try { turnstile.reset(); } catch (e) {} }
        renderJob(); poll();
      })
      .catch(function (e) { $('err').textContent = e.message; job = null; count(); });
  };
  call('/api/config').then(function (cfg) {
    if (cfg.max_links) MAX = cfg.max_links;
    if (cfg.qualities && cfg.qualities.length && $('quality')) {
      var sel = $('quality'), cur = sel.value;
      sel.replaceChildren();
      cfg.qualities.slice().sort(function (a, b) { return Number(b) - Number(a); }).forEach(function (h) {
        var o = document.createElement('option');
        o.value = String(h); o.setAttribute('data-i18n', 'q' + h); o.textContent = t('q' + h) || h;
        sel.appendChild(o);
      });
      var values = [].map.call(sel.options, function (o) { return o.value; });
      sel.value = values.indexOf(cur) >= 0 ? cur : values[0];
    }
    if (cfg.turnstile_site_key) {
      turnstileKey = cfg.turnstile_site_key;
      var s = document.createElement('script');
      s.src = 'https://challenges.cloudflare.com/turnstile/v0/api.js';
      s.async = true; s.defer = true;
      document.head.appendChild(s);
      var w = document.createElement('div');
      w.className = 'cf-turnstile';
      w.setAttribute('data-sitekey', turnstileKey);
      w.setAttribute('data-action', 'download');
      $('turnstile').hidden = false;
      $('turnstile').appendChild(w);
    }
    if (cfg.ads === false) document.documentElement.classList.add('no-ads');
    if (cfg.max_duration_seconds) window.BMD_MAX_DURATION = cfg.max_duration_seconds;
    count();
  }).catch(function () {});
  syncFormat();
  count();
})();
</script>""".replace('__API__', API).replace('__API2__', API_FALLBACK)

PAGES = {}


def page(slug, title, description, h1, body, faq=None, crumb=None, tool=False, howto=None, canonical=None):
    PAGES[slug] = dict(title=title, description=description, h1=h1, body=body, faq=faq or [], crumb=crumb, tool=tool,
                       howto=howto, canonical=canonical)


def esc(s):
    return html.escape(s, quote=True)


NAV = [('/instagram-reels-downloader/', 'nav_reels', 'Instagram Reels'),
       ('/instagram-photo-downloader/', 'nav_photos', 'Instagram photos'),
       ('/tiktok-downloader/', 'nav_tiktok', 'TikTok'),
       ('/youtube-shorts-downloader/', 'nav_shorts', 'YouTube Shorts'),
       ('/youtube-video-downloader/', 'nav_videos', 'YouTube videos')]


def cta(text='Download for Windows'):
    return (f'<div class="cta"><a class="btn" href="{DOWNLOAD}" id="download">{text}</a>'
            f'<span class="small">Free. Windows 10 and 11. No account.<br>Version {VERSION}</span></div>')


def ad_slot(name):
    """Empty banner. Drop an Adsterra or PropellerAds script inside the comment's element later."""
    return f'''<div class="ad-slot" data-ad="{name}">
<!-- AD:{name}
     Paste an Adsterra or PropellerAds script tag inside this element, in place of the placeholder.
     Google AdSense usually disallows sites that download YouTube videos, so do not use it here.
-->
<div class="ad-placeholder" data-i18n="ad_label">Advertisement</div>
</div>'''


def faq_html(faq, heading='Questions', anchor='faq'):
    if not faq:
        return ''
    items = ''.join(f'<details><summary>{esc(q)}</summary><p>{a}</p></details>' for q, a in faq)
    return f'<h2 id="{anchor}">{esc(heading)}</h2>{items}'


def i18n_script():
    blob = json.dumps(STRINGS['en'], ensure_ascii=False, separators=(',', ':'))
    return f'''<script>
(function () {{
  var STR = {blob};
  window.bmdT = function (k) {{ return STR[k] || ''; }};
  function apply() {{
    document.documentElement.lang = 'en';
    document.querySelectorAll('[data-i18n]').forEach(function (el) {{
      var v = window.bmdT(el.getAttribute('data-i18n'));
      if (v) el.textContent = v;
    }});
    document.querySelectorAll('[data-i18n-placeholder]').forEach(function (el) {{
      var v = window.bmdT(el.getAttribute('data-i18n-placeholder'));
      if (v) el.setAttribute('placeholder', v);
    }});
    document.querySelectorAll('[data-i18n-label]').forEach(function (el) {{
      var v = window.bmdT(el.getAttribute('data-i18n-label'));
      if (v) el.setAttribute('aria-label', v);
    }});
  }}
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', apply);
  else apply();
}})();
</script>'''


def render(slug, p):
    url = DOMAIN + slug
    ld = [{'@context': 'https://schema.org', '@type': 'SoftwareApplication', 'name': NAME, 'operatingSystem': 'Windows 10, Windows 11',
           'applicationCategory': 'MultimediaApplication', 'softwareVersion': VERSION, 'url': DOMAIN + '/', 'downloadUrl': DOWNLOAD,
           'offers': {'@type': 'Offer', 'price': '0', 'priceCurrency': 'USD'},
           'description': 'Download videos and photos from many Instagram, TikTok and YouTube links at once.'}]
    if p['faq']:
        import re
        ld.append({'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': [
            {'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': re.sub('<[^>]+>', '', a)}} for q, a in p['faq']]})
    if p.get('tool'):
        steps = p.get('howto') or [
            ('Copy the links', 'On the site the video is on, use Share and Copy link.'),
            ('Paste up to 33 links', 'Paste one link per line, or a whole message.'),
            ('Download one ZIP', 'Choose Auto, MP4, or MP3. Your browser saves the ZIP.'),
        ]
        ld.append({'@context': 'https://schema.org', '@type': 'HowTo', 'name': p['h1'] or p['title'],
                   'step': [{'@type': 'HowToStep', 'position': i, 'name': name, 'text': text} for i, (name, text) in enumerate(steps, 1)]})
        ld.append({'@context': 'https://schema.org', '@type': 'WebApplication', 'name': NAME, 'url': DOMAIN + '/',
                   'applicationCategory': 'MultimediaApplication', 'browserRequirements': 'Requires JavaScript',
                   'offers': {'@type': 'Offer', 'price': '0', 'priceCurrency': 'USD'},
                   'description': p['description']})
    if p['crumb']:
        ld.append({'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': [
            {'@type': 'ListItem', 'position': 1, 'name': NAME, 'item': DOMAIN + '/'},
            {'@type': 'ListItem', 'position': 2, 'name': p['crumb'], 'item': url}]})
    nav = ''.join(f'<a href="{s}" data-i18n="{k}">{esc(t)}</a>' for s, k, t in NAV)
    crumbs = f'<div class="crumbs"><a href="/">{NAME}</a> / {esc(p["crumb"])}</div>' if p['crumb'] else ''
    faq_en = faq_html(p['faq']) if p['faq'] else ''
    top = ad_slot('banner-top') if p.get('tool') else ''
    mid = ad_slot('banner-mid') if slug == '/' else ''
    bottom = ad_slot('banner-bottom') if p.get('tool') else ''
    end_key = 'end_h_tool' if p.get('tool') else 'end_h_plain'
    end_fallback = 'Need 100 links at once, or 4K?' if p.get('tool') else 'Paste the links. Get the files.'
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(p['title'])}</title>
<meta name="description" content="{esc(p['description'])}">
<link rel="canonical" href="{p.get('canonical') or url}">
<meta name="robots" content="index, follow, max-image-preview:large">
<meta property="og:type" content="website">
<meta property="og:site_name" content="{NAME}">
<meta property="og:title" content="{esc(p['title'])}">
<meta property="og:description" content="{esc(p['description'])}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{DOMAIN}/og-image.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#2346d9">
<link rel="icon" type="image/png" sizes="32x32" href="/favicon-32.png">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<style>{CSS}{TOOL_CSS if p.get('tool') else ''}</style>
<script type="application/ld+json">{json.dumps(ld, separators=(',', ':'))}</script>
</head>
<body class="{'sub' if p['crumb'] else 'home'}">
<div class="wrap">
<header class="top"><a class="brand" href="/"><img src="/icon-512.png" alt="" width="32" height="32">{NAME}</a><nav aria-label="Downloaders">{nav}<a href="/pricing/">Pricing</a></nav></header>
{crumbs}
<main>
{top}
{p['body']}
{mid}
{faq_en}
{bottom}
<div class="ad-slot social-bar" data-ad="social-bar"><div class="ad-placeholder" data-i18n="ad_label">Social bar</div></div>
<section class="end"><h2 data-i18n="{end_key}">{end_fallback}</h2><a class="btn" data-i18n="end_btn" href="{DOWNLOAD}">Get the free Windows app</a></section>
</main>
<footer>
<nav><a href="/" data-i18n="nav_home">Home</a>{nav}<a href="/pricing/">Pricing</a><a href="/instagram-downloader/">Instagram</a><a href="/tiktok-downloader/">TikTok</a><a href="/youtube-downloader/">YouTube</a><a href="/twitter-downloader/">X</a><a href="/pinterest-downloader/">Pinterest</a><a href="/privacy/" data-i18n="nav_privacy">Privacy</a><a href="/terms/" data-i18n="nav_terms">Terms</a></nav>
<p data-i18n="footer_note">Download only what you created or have permission to use. {NAME} is not affiliated with Instagram, Meta, TikTok, YouTube, X or Facebook; their names are used only to say which links the site reads.</p>
</footer>
</div>
<script src="/config.js"></script>
<script src="/ads.js"></script>
<script>
(function () {{
  function spec(name) {{
    var ads = window.BMD_ADS || {{}};
    return (ads.slots || {{}})[name] || {{enabled: true, html: ''}};
  }}
  function mount(el, html) {{
    el.innerHTML = html;
    el.querySelectorAll('script').forEach(function (old) {{
      var s = document.createElement('script');
      Array.prototype.forEach.call(old.attributes, function (a) {{ s.setAttribute(a.name, a.value); }});
      s.text = old.text;
      old.replaceWith(s);
    }});
  }}
  window.bmdAdCapOk = function () {{
    var hours = Number((window.BMD_ADS || {{}}).frequencyCapHours || 0);
    if (!hours) return true;
    try {{
      var last = Number(localStorage.getItem('bmd-ad-cap') || 0);
      return !last || (Date.now() - last) > hours * 3600000;
    }} catch (e) {{ return true; }}
  }};
  window.bmdAdMark = function () {{ try {{ localStorage.setItem('bmd-ad-cap', String(Date.now())); }} catch (e) {{}} }};
  window.bmdMountAd = mount;
  window.bmdFireAd = function (name) {{
    if (document.documentElement.classList.contains('no-ads')) return;
    var slot = spec(name);
    if (!slot.enabled || !slot.html || !window.bmdAdCapOk()) return;
    window.bmdAdMark();
    var box = document.createElement('div');
    box.hidden = true;
    document.body.appendChild(box);
    mount(box, slot.html);
  }};
  document.querySelectorAll('[data-ad]').forEach(function (el) {{
    var slot = spec(el.getAttribute('data-ad'));
    if (slot.enabled && slot.html) mount(el, slot.html);
    if (slot.enabled === false) el.hidden = true;
  }});
}})();
</script>
{i18n_script()}
{TOOL_JS if p.get('tool') else ''}
</body>
</html>
"""


# ------------------------------------------------------------------ home
def plat(name, blurb, kinds, href=None):
    badges = ''.join(f'<span class="badge {"v" if k == "Video" else "p"}">{k}</span>' for k in kinds)
    more = f'<p><a class="more" href="{href}">Open</a></p>' if href else ''
    return f'<div class="plat"><h3>{name}</h3><div class="badges">{badges}</div><p>{blurb}</p>{more}</div>'


page('/', 'Bulk Video Downloader: Download Multiple Videos at Once',
     'Download multiple videos at once. Paste up to 33 YouTube, Instagram, TikTok, X, or Pinterest links and save one ZIP. Free YouTube to MP4, up to 720p.',
     'Bulk video downloader', f"""
<section class="hero">
  <div>
    <h1>Bulk video downloader. <span class="m">Many links, one ZIP.</span></h1>
    <p class="lead">Download multiple videos at once from YouTube, Instagram, TikTok, X, and Pinterest. Paste up to 33 public links and save MP4, MP3, or photos on your device.</p>
    <p class="small">Free, no account. On the website, video is up to 720p and about 10 minutes. Need 100 links or 4K? Get the <a href="{DOWNLOAD}">free Windows app</a>.</p>
  </div>
  {TOOL}
</section>

<h2>How it works</h2>
<ol class="steps">
  <li><h3>Copy the links</h3>On YouTube, Instagram, TikTok, Facebook, X, Pinterest or Reddit, tap Share and Copy link.</li>
  <li><h3>Paste them all at once</h3>One link per line, or a whole message. The page finds every link and counts them, up to 33.</li>
  <li><h3>Press Download</h3>Auto saves the video, the photos, or both. Or pick MP4 or MP3. Then press Download all (ZIP).</li>
</ol>
<h2 id="platforms">Supported platforms</h2>
<p class="lead">A badge is shown only where this server actually downloads that kind of file. Video uses yt-dlp. Photos use gallery-dl, plus the picture extractors already built for Instagram and TikTok.</p>
<div class="platforms">
{plat('YouTube', 'Videos and Shorts as MP4, up to 720p, or MP3.', ['Video'], '/youtube-downloader/')}
{plat('Instagram', 'Reels, video posts, single photos and carousel slides.', ['Video', 'Photo'], '/instagram-downloader/')}
{plat('TikTok', 'Videos, usually without the watermark, and photo slideshows.', ['Video', 'Photo'], '/tiktok-downloader/')}
{plat('Facebook', 'Public videos and photo posts.', ['Video', 'Photo'], '/facebook-downloader/')}
{plat('X', 'Videos and images on public posts.', ['Video', 'Photo'], '/twitter-downloader/')}
{plat('Pinterest', 'Pins with a picture, a carousel, or a video.', ['Video', 'Photo'], '/pinterest-downloader/')}
{plat('Reddit', 'Videos, images and galleries.', ['Video', 'Photo'], '/reddit-downloader/')}
{plat('Vimeo', 'Public videos.', ['Video'], '/vimeo-downloader/')}
{plat('Dailymotion', 'Public videos.', ['Video'], '/dailymotion-downloader/')}
{plat('Other sites', 'Imgur, Flickr, Tumblr and other links yt-dlp or gallery-dl can read.', ['Video', 'Photo'])}
</div>
<h2>Why Bulk Media Downloader</h2>
<div class="why">
  <div><h3>Many links, one ZIP</h3><p>Paste up to 33 links and download the successful files as one ZIP.</p></div>
  <div><h3>A failed link does not stop the rest</h3><p>The ZIP holds what worked, plus a short report of what failed.</p></div>
  <div><h3>No account</h3><p>Nothing to sign up for. Paste, download, done.</p></div>
  <div><h3>Photos and carousels too</h3><p>Instagram photo posts and every slide of a carousel come out as full-size pictures.</p></div>
  <div><h3>Gone after an hour</h3><p>Files are deleted from the server about one hour after the ZIP is ready.</p></div>
  <div><h3>A Windows app for big batches</h3><p>The free app takes up to 100 links at once, saves in up to 4K, and downloads from your own connection.</p></div>
</div>
<p class="note">Download only videos and photos you made yourself, or that are freely licensed for you to save. You are responsible for having the rights. Private posts and posts that need a login cannot be downloaded. See the <a href="/terms/">terms</a>.</p>
""", tool=True, faq=[
    ('Is Bulk Media Downloader free?', 'Yes. The website and the Windows app are free and need no account. On the website you can paste up to 33 links at once and about 120 links per hour. Video there is up to 720p and about 10 minutes. Photos are saved as pictures. The app takes up to 100 links and higher quality.'),
    ('Do I need to install anything?', 'No. Paste the links on this page and download one ZIP in your browser, on a computer or a phone. The Windows app is optional, for big batches and 4K.'),
    ('How long are my files kept?', 'About one hour after the ZIP is ready. Then they are deleted from the server, so download them right away.'),
    ('Which sites does it support?', 'YouTube (video), Instagram (video and photos, including carousels), TikTok (videos and photo slideshows), Facebook and X (video and images), Pinterest and Reddit (video and photos), Vimeo and Dailymotion (video), plus other sites yt-dlp or gallery-dl can read. A site that blocks the server is marked on that line; the other links still finish.'),
    ('Does it work on Mac or phones?', 'The website works in a browser, including iPhone and Android. The app is for Windows 10 and 11.'),
    ('Why does a link fail?', 'The post may be private, deleted, too long for the free limit, or the site may be blocking downloads from a server. The error is written next to that link and, if anything else succeeded, inside the ZIP as failures.txt.'),
    ('Can I download private posts?', 'No. Bulk Media Downloader never logs in to your accounts, so it only downloads posts anyone can see without logging in.'),
    ('Is it legal to download videos?', 'Only if you have the rights. Download your own content, or content that is freely licensed for you to save. Re-uploading other people\'s videos without permission is not allowed. You are responsible for what you download.'),
])

# ------------------------------------------------------------------ platform pages
def platform_page(slug, crumb, title, desc, h1, lead, copy_steps, details_html, faq):
    body = f"""
<h1>{h1}</h1>
<p class="lead">{lead}</p>
{TOOL}
<p class="small" style="margin-top:12px">On this website, up to 33 links. Video is up to 720p and about 10 minutes. Auto also saves photos where the site has them. For up to 100 links and 4K, get the <a href="{DOWNLOAD}">free Windows app</a>.</p>
<h2>How to download {crumb} in bulk</h2>
<ol class="steps">
  <li><h3>Copy the links</h3>{copy_steps}</li>
  <li><h3>Paste them above</h3>Paste all the links into the box at once. One per line, or a whole message: every link is found, up to 33.</li>
  <li><h3>Download</h3>Leave Auto to save the video, the photos, or both. Or pick MP4 or MP3. Then press Download all (ZIP).</li>
</ol>
<div class="prose">{details_html}</div>
<p class="note">Download only what you made or have the right to save. Posts that are private or need a login cannot be downloaded.</p>
"""
    page(slug, title, desc, h1, body, faq=faq, crumb=crumb, tool=True)


platform_page('/instagram-reels-downloader/', 'Instagram Reels',
              'Instagram Reels Downloader: Download Many Reels at Once',
              'Download public Instagram Reels in bulk: paste up to 33 reel links on the website, or 100 in the Windows app, and get every video as MP4 in one ZIP.',
              'Instagram Reels downloader for <span class="m">many reels at once</span>',
              'Save public Instagram Reels by the dozen. Paste the reel links, press Download, and get every reel as an MP4 in one ZIP (up to 720p on the website).',
              'In Instagram, open a reel, tap the paper plane or the three dots, then Copy link. Do it for every reel you want.',
              """<h2>What you get</h2>
<p>Each reel is saved as an MP4 file named after the account and the caption, so you can tell them apart at a glance. Reels download one after another with a short pause between them, because Instagram limits how fast visitors who are not logged in can open posts. A batch of 33 reels usually takes a few minutes.</p>
<p>Links to normal posts work too: a video post is saved as a video, a photo post as pictures, and a carousel slide by slide. For photo posts, see the <a href="/instagram-photo-downloader/">Instagram photo downloader</a>.</p>
<h2>Good to know</h2>
<ul><li>Only public reels can be downloaded. The app never asks for your Instagram login.</li>
<li>If Instagram shows a reel only to logged-in users, the app marks it with the reason, and the rest of the batch goes on.</li>
<li>If Instagram starts limiting downloads, wait a few minutes and press Retry on the reels that failed.</li></ul>""",
              [('How many reels can I download at once?', 'Up to 33 on the website, and up to 100 in the Windows app.'),
               ('Are the reels saved in full quality?', 'On the website, up to 720p as MP4. The Windows app saves the best version Instagram offers.'),
               ('Do I need an Instagram account?', 'No. Only public reels are downloaded, without logging in.'),
               ('Can I save only the sound of a reel?', 'Yes. Choose Audio (MP3) as the format.')])

platform_page('/instagram-photo-downloader/', 'Instagram photos',
              'Instagram Photo Downloader: Save Posts and Carousels in Bulk',
              'Download public Instagram photos and every slide of a carousel in full size. Paste many post links at once and get the pictures in one folder. Free for Windows.',
              'Instagram photo downloader, <span class="m">carousels included</span>',
              'Save the photos of public Instagram posts in full size: single pictures and every slide of a carousel, from many posts at once.',
              'In Instagram, open a post, tap the paper plane or the three dots, then Copy link.',
              """<h2>What you get</h2>
<p>Every photo is saved in the largest size Instagram offers. A carousel with several slides gives you one file per slide, numbered in order, and video slides inside a carousel are saved as MP4 next to the pictures.</p>
<h2>Good to know</h2>
<ul><li>Only public posts can be downloaded; the app never logs in to Instagram.</li>
<li>Choosing Audio (MP3) skips photos, so keep Video (MP4) selected for photo posts.</li>
<li>For reels, see the <a href="/instagram-reels-downloader/">Instagram Reels downloader</a>.</li></ul>""",
              [('Does it download every slide of a carousel?', 'Yes. Each slide is saved as its own file, numbered in order.'),
               ('In what size are the photos saved?', 'In the largest size Instagram makes available for the post.'),
               ('Can I download photos from a private account?', 'No. Only posts anyone can see without logging in.')])

platform_page('/tiktok-downloader/', 'TikTok',
              'TikTok Downloader Without Watermark: Many Videos at Once',
              'Download TikTok videos without the watermark when TikTok serves that file. Paste up to 33 links and save MP4 or a photo slideshow in one ZIP.',
              'TikTok downloader <span class="m">without a watermark</span>',
              'Paste TikTok links and save each public video as MP4. The extractor asks TikTok for the player file, which is usually the copy without the watermark.',
              'In TikTok, tap Share on a video, then Copy link. Short links like vm.tiktok.com work too.',
              """<h2>What you get</h2>
<p>Each TikTok is saved as an MP4 file named after the creator and the caption, up to 720p on the website. Choose Audio (MP3) if you only need the sound. A link that fails is listed in the ZIP and the rest of the batch goes on.</p>
<p>Photo posts (slideshows) are saved as pictures when TikTok shows them without a login.</p>
<h2>Good to know</h2>
<ul><li>Only public videos can be downloaded; the app never logs in to TikTok.</li>
<li>A video that was deleted or made private is marked with the reason, and the rest of the batch goes on.</li></ul>""",
              [('Can I paste short TikTok links?', 'Yes. Links like vm.tiktok.com/… and full links both work.'),
               ('How many TikTok videos can I download at once?', 'Up to 100 links per batch.'),
               ('Can I download just the sound?', 'Yes. Choose Audio (MP3) as the format.')])

platform_page('/youtube-shorts-downloader/', 'YouTube Shorts',
              'YouTube Shorts Downloader: Download Shorts in Bulk',
              'Download many YouTube Shorts at once as vertical MP4 files, or their sound as MP3. Paste the links and press Download. Free Windows app, no account, no ads.',
              'YouTube Shorts downloader for <span class="m">whole lists of Shorts</span>',
              'Collect the Shorts you need, paste all their links, and get every Short as a vertical MP4 file in one folder.',
              'In YouTube, tap Share on a Short, then Copy link. Links like youtube.com/shorts/… work.',
              """<h2>What you get</h2>
<p>On the website each Short is an MP4 up to 720p, or just the sound as MP3. The Windows app can save a higher quality.</p>
<p>For long videos, see the <a href="/youtube-video-downloader/">YouTube video downloader</a>.</p>
<h2>Good to know</h2>
<ul><li>Age-restricted Shorts need a login and cannot be downloaded.</li>
<li>If YouTube asks to confirm you are not a bot, wait a while and press Retry.</li></ul>""",
              [('Are Shorts saved vertically?', 'Yes, in the same 9:16 shape as on YouTube.'),
               ('Can I download Shorts as MP3?', 'Yes. Choose Audio (MP3) as the format.'),
               ('How many Shorts at once?', 'Up to 100 links per batch.')])

platform_page('/youtube-video-downloader/', 'YouTube videos',
              'YouTube Video Downloader: Bulk Download in HD or MP3',
              'Download many YouTube videos at once as MP4 (up to 720p on the website) or MP3, in one ZIP. The Windows app goes higher, including 4K.',
              'YouTube video downloader: <span class="m">many videos, one ZIP</span>',
              'Paste a list of YouTube links and download every video as MP4 up to 720p, or as MP3. The Windows app can save up to 4K.',
              'In YouTube, tap Share under a video, then Copy link. Links like youtu.be/… and youtube.com/watch?v=… both work.',
              """<h2>What you get</h2>
<p>YouTube keeps the picture and the sound apart; the server joins them into one MP4. On the website the tallest picture is 720p. Videos longer than about 10 minutes are refused here.</p>
<p>A link to a video inside a playlist downloads only that video.</p>
<h2>Good to know</h2>
<ul><li>Age-restricted and members-only videos need a login and cannot be downloaded.</li>
<li>Long videos in 4K are large; check you have enough free space.</li>
<li>For Shorts, see the <a href="/youtube-shorts-downloader/">YouTube Shorts downloader</a>.</li></ul>""",
              [('Can I download YouTube videos in 4K?', 'Not on the website: video there stops at 720p. The Windows app can save 4K when the video has it.'),
               ('Can I download YouTube as MP3?', 'Yes. Choose Audio (MP3) as the format.'),
               ('Does a playlist link download the whole playlist?', 'A link to one video in a playlist downloads that video only.')])

# ------------------------------------------------------------------ keyword landings
def landing(slug, crumb, title, description, h1, lead, body_html, faq, howto):
    page(slug, title, description, h1, f"""
<h1>{h1}</h1>
<p class="lead">{lead}</p>
{TOOL}
<div class="prose">{body_html}</div>
<p class="note">Download only what you made or have the right to save. Private posts and posts that need a login cannot be downloaded. See the <a href="/terms/">terms</a>.</p>
""", faq=faq, crumb=crumb, tool=True, howto=howto)


landing('/instagram-downloader/', 'Instagram downloader',
        'Instagram Downloader: Reels, Videos and Photo Carousels',
        'Instagram downloader for public Reels, video posts and photo carousels. Paste up to 33 links and save one ZIP. No login.',
        'Instagram downloader for <span class="m">Reels and carousels</span>',
        'Save public Instagram Reels, video posts and every slide of a photo carousel. Paste the links once, then download one ZIP.',
        """<h2>What you can save</h2>
<p>A Reel or video post is saved as MP4, up to 720p on the free site. A photo post or carousel is saved as pictures, one file per slide. Choose Audio (MP3) if you only want the sound of a Reel.</p>
<p>Instagram often hides posts from servers that are not logged in. When that happens the row shows the reason and the rest of the batch continues. This page never asks for your Instagram password.</p>
<h2>How to copy a link</h2>
<p>Open the Reel or post, tap the paper plane or the three dots, then Copy link. Short links and full instagram.com links both work.</p>""",
        [('Does it download Instagram photos?', 'Yes. Public photo posts and carousel slides are saved as pictures.'),
         ('Do I need to log in?', 'No. Only posts that anyone can open without an account can be saved.'),
         ('How many links at once?', 'Up to 33 on the free site.')],
        [('Copy the Instagram link', 'Use Share or the three dots, then Copy link.'),
         ('Paste up to 33 links', 'Paste them into the box on this page.'),
         ('Download the ZIP', 'Leave Auto selected so videos and photos both save.')])

landing('/youtube-downloader/', 'YouTube downloader',
        'YouTube to MP4: Download Videos and Shorts in Bulk',
        'YouTube to MP4 for many videos at once. Paste up to 33 links and save MP4 up to 720p, or MP3. One ZIP in your browser.',
        'YouTube to MP4, <span class="m">many videos at once</span>',
        'Turn a list of YouTube links into MP4 files, or keep only the audio as MP3. Shorts and normal videos use the same box.',
        """<h2>What you can save</h2>
<p>On the free site each video is capped at 720p and about 10 minutes. YouTube keeps picture and sound apart on many videos, so those are joined into one MP4 before you download them. A link that points at one video inside a playlist saves that video only.</p>
<p>YouTube often asks a server to prove it is not a bot. When that happens the row shows the error and the other links still finish. Age-restricted videos need a login and are skipped.</p>
<h2>Shorts</h2>
<p>Shorts stay vertical. For a page that talks only about Shorts, see the <a href="/youtube-shorts-downloader/">YouTube Shorts downloader</a>.</p>""",
        [('Can I download YouTube as MP4?', 'Yes. Choose Video (MP4) or leave Auto selected. Free downloads are up to 720p.'),
         ('Can I download YouTube as MP3?', 'Yes. Choose Audio (MP3).'),
         ('Why do some videos fail?', 'YouTube may block the server, or the video may be private, age-restricted, or longer than the free limit.')],
        [('Copy the YouTube link', 'Use Share, then Copy link. youtu.be links work.'),
         ('Paste the list', 'One link per line, up to 33.'),
         ('Save MP4 or MP3', 'Pick the format and download one ZIP.')])

landing('/twitter-downloader/', 'Twitter video downloader',
        'Twitter Video Downloader and X Image Saver',
        'Twitter video downloader for public posts on X. Save the video as MP4 or the images from a post. Paste up to 33 links.',
        'Twitter video downloader for <span class="m">public posts on X</span>',
        'Paste a link from X, formerly Twitter. A public video is saved as MP4. Images on the post are saved as pictures.',
        """<h2>What you can save</h2>
<p>Video posts become MP4 files, up to 720p on the free site. Image posts and pictures attached to a post are saved one file each. Protected accounts and posts that only show to logged-in people cannot be saved, because this site never logs in.</p>
<p>Copy the link from Share on the post. Both x.com and twitter.com links are accepted.</p>""",
        [('Does it work on X and Twitter links?', 'Yes. x.com and twitter.com links to a public post are the same kind of link here.'),
         ('Can I save images from a post?', 'Yes. Auto mode saves pictures as well as video when the post has them.'),
         ('What if the post has no video?', 'An image post still saves the pictures. A text-only post has nothing to download.')],
        [('Copy the post link', 'Tap Share on the X post, then Copy link.'),
         ('Paste it with your other links', 'Up to 33 links in one batch.'),
         ('Download', 'Auto keeps the video, the images, or both.')])

landing('/pinterest-downloader/', 'Pinterest downloader',
        'Pinterest Downloader: Save Pins, Images and Videos',
        'Pinterest downloader for public pins. Save the picture, a carousel, or the video as MP4. Paste up to 33 pin links.',
        'Pinterest downloader for <span class="m">pins and videos</span>',
        'Paste pin links and save the image, each slide of a carousel, or the video on the pin.',
        """<h2>What you can save</h2>
<p>An image pin is saved as a picture. A carousel pin is saved as one picture per slide. A video pin is saved as MP4, up to 720p on the free site. Idea pins that Pinterest only shows to logged-in visitors cannot be saved.</p>
<p>Open the pin, tap Share, and copy the link. Short pin.it links work too.</p>""",
        [('Can I download a Pinterest video?', 'Yes, when the pin has a public video.'),
         ('Are carousel pins supported?', 'Yes. Each slide is saved as its own picture.'),
         ('Do I need a Pinterest account?', 'No. Only pins that open without a login can be saved.')],
        [('Copy the pin link', 'Use Share on the pin. pin.it links are fine.'),
         ('Paste up to 33 pins', 'One link per line.'),
         ('Download the ZIP', 'Auto saves pictures and video together.')])

landing('/facebook-downloader/', 'Facebook downloader',
        'Facebook Video Downloader for Public Posts',
        'Facebook video downloader for public videos and photo posts. Paste up to 33 links and save one ZIP. No Facebook login.',
        'Facebook downloader for <span class="m">public videos and photos</span>',
        'Save a public Facebook video as MP4, or the photos on a public post. This site does not log in to Facebook.',
        """<h2>What you can save</h2>
<p>Public videos are saved as MP4, up to 720p and about 10 minutes on the free site. Public photo posts are saved as pictures. Posts that Facebook shows only after you log in, and private groups, cannot be saved.</p>
<p>Facebook often blocks server addresses. When a link fails, the reason is written on that row and the other links continue.</p>""",
        [('Can I download Facebook videos?', 'Yes, when the video is public and Facebook does not block the server.'),
         ('Are Facebook photos supported?', 'Yes. Public photo posts are saved as pictures in Auto mode.'),
         ('Why was my link blocked?', 'Facebook often refuses visitors that are not logged in, especially from a data-center address.')],
        [('Copy the Facebook link', 'Use Share on the post, then Copy link.'),
         ('Paste the links', 'Up to 33 at once.'),
         ('Download', 'Choose Auto so videos and photos are both kept.')])

landing('/reddit-downloader/', 'Reddit downloader',
        'Reddit Video and Image Downloader',
        'Reddit downloader for public videos, images and galleries. Paste up to 33 post links and save one ZIP.',
        'Reddit downloader for <span class="m">videos and galleries</span>',
        'Paste Reddit post links. A hosted video is saved as MP4. An image or gallery is saved as pictures.',
        """<h2>What you can save</h2>
<p>v.redd.it videos and other public videos become MP4 files. Image posts and galleries become one picture per image. Posts on private subreddits, and posts Reddit hides from logged-out visitors, cannot be saved.</p>
<p>Reddit sometimes blocks data-center addresses outright. The row then shows the error and the rest of the batch goes on.</p>""",
        [('Can I download Reddit videos?', 'Yes, when the post has a public video and Reddit does not block the server.'),
         ('Do galleries work?', 'Yes. Each image in a public gallery is saved.'),
         ('Do I need a Reddit account?', 'No. Only posts that open without a login can be saved.')],
        [('Copy the post link', 'Use Share on the Reddit post.'),
         ('Paste up to 33 links', 'One per line is easiest.'),
         ('Download the ZIP', 'Auto keeps videos and images.')])

landing('/vimeo-downloader/', 'Vimeo downloader',
        'Vimeo Video Downloader: Public Videos to MP4',
        'Vimeo downloader for public videos. Paste up to 33 links and save MP4 up to 720p, or MP3, in one ZIP.',
        'Vimeo downloader for <span class="m">public videos</span>',
        'Paste Vimeo links and save each public video as MP4 or as MP3. Private and password-protected videos are skipped.',
        """<h2>What you can save</h2>
<p>Public Vimeo videos are saved as MP4, up to 720p and about 10 minutes on the free site, or as MP3 if you only want the sound. Videos that require a Vimeo login or a password cannot be saved. This page does not download still images from Vimeo.</p>""",
        [('Can I download a private Vimeo video?', 'No. Only videos anyone can play without logging in.'),
         ('Is there an MP3 option?', 'Yes. Choose Audio (MP3).'),
         ('How many at once?', 'Up to 33 links on the free site.')],
        [('Copy the Vimeo link', 'Use Share on the video, then Copy link.'),
         ('Paste the list', 'Up to 33 links.'),
         ('Choose MP4 or MP3', 'Then download one ZIP.')])

landing('/dailymotion-downloader/', 'Dailymotion downloader',
        'Dailymotion Video Downloader to MP4',
        'Dailymotion downloader for public videos. Paste up to 33 links and save MP4 up to 720p or MP3 in one ZIP.',
        'Dailymotion downloader, <span class="m">MP4 or MP3</span>',
        'Paste Dailymotion links and save each public video. Picture and sound are joined into one MP4 when Dailymotion splits them.',
        """<h2>What you can save</h2>
<p>Public videos are saved as MP4, up to 720p and about 10 minutes on the free site, or as MP3. Private videos and videos limited to certain countries may fail, and the reason is shown on that row. This page saves video, not a still image from the player.</p>""",
        [('Can I save Dailymotion as MP4?', 'Yes. Leave Auto selected or choose Video (MP4).'),
         ('What about age-restricted videos?', 'If Dailymotion requires a login, the video cannot be saved.'),
         ('How many links?', 'Up to 33 on the free site.')],
        [('Copy the video link', 'Use Share on Dailymotion, then Copy link.'),
         ('Paste up to 33 links', 'One per line.'),
         ('Download', 'Pick MP4 or MP3 and save one ZIP.')])

page('/pricing/', 'Pricing: Free or Premium Bulk Video Downloader',
     'Free bulk video downloader, or Premium for $4.99 a month. Free is 33 links, 720p and 10 minutes. Premium is 100 links, 1080p, longer videos and no ads. Not on sale yet.',
     'Pricing', f"""
<h1>Pricing</h1>
<p class="lead">The downloader is free. Premium is $4.99 a month. It raises the limits and hides the ad slots. Payment is not open yet.</p>
<div class="plans">
  <div class="plan">
    <h2>Free</h2>
    <p class="price">$0</p>
    <ul>
      <li>33 links at once</li>
      <li>Video up to 720p</li>
      <li>Videos up to 10 minutes</li>
      <li>Photos and carousels in Auto mode</li>
      <li>Ad slots on the page</li>
    </ul>
    <p><a class="btn" href="/">Use the free downloader</a></p>
  </div>
  <div class="plan featured">
    <h2>Premium</h2>
    <p class="price">$4.99<span class="small"> / month</span></p>
    <ul>
      <li>100 links at once</li>
      <li>Video up to 1080p</li>
      <li>Videos up to 60 minutes</li>
      <li>No ad slots</li>
      <li>Your jobs run before free jobs</li>
    </ul>
    <p><button type="button" disabled>Coming soon</button></p>
  </div>
</div>
<div class="prose">
<h2>Already have a license key?</h2>
<p>Payment is not connected yet. When it is, a key from Lemon Squeezy, Paddle or Stripe will unlock Premium in the browser. You can store a test key on this device now. It is sent only to our download server as a bearer token.</p>
<p><label for="license">License key</label><br><input id="license" type="text" autocomplete="off" style="width:min(100%,420px);padding:10px;border:1px solid var(--line);border-radius:10px;font:inherit" placeholder="Paste a key if you have one"></p>
<p><button type="button" id="save-license">Save key on this device</button></p>
<p id="license-note" class="small"></p>
</div>
<script>
(function () {{
  var input = document.getElementById('license');
  var note = document.getElementById('license-note');
  try {{ input.value = localStorage.getItem('bmd-license') || ''; }} catch (e) {{}}
  document.getElementById('save-license').onclick = function () {{
    try {{
      var value = input.value.trim();
      if (value) localStorage.setItem('bmd-license', value);
      else localStorage.removeItem('bmd-license');
      note.textContent = value ? 'Saved on this device. The next download sends it to the server.' : 'Cleared.';
    }} catch (e) {{ note.textContent = 'This browser blocked local storage.'; }}
  }};
}})();
</script>
""", crumb='Pricing', faq=[
    ('Is Premium for sale?', 'Not yet. The button says Coming soon. The free downloader works without paying.'),
    ('What does Premium change?', '100 links at once, video up to 1080p, videos up to 60 minutes, no ad slots, and your batch is queued ahead of free batches.'),
    ('Which payment service will you use?', 'Not chosen. The server already checks a license token so Lemon Squeezy, Paddle or Stripe can be connected later.'),
])

# ------------------------------------------------------------------ legal
page('/privacy/', 'Privacy | Bulk Media Downloader', 'What Bulk Media Downloader stores: links for the download, an in-memory rate limit, and files for about an hour.',
     'Privacy', f"""<h1>Privacy</h1><div class="prose">
<p>Updated {TODAY}.</p>
<h2>The Windows app</h2>
<p>The app runs on your computer. The links you paste and the files you download stay on your computer: it downloads straight from the sites you link to, using your own internet connection. It does not send those links to us.</p>
<p>The app connects to the internet only to download the links you give it, to check for a newer version of its download engine (from PyPI), and to check whether a newer version of the app is out (from GitHub). These requests carry no information about you or your downloads.</p>
<p>Settings and a small log file are kept in your user folder (%LOCALAPPDATA%\\Bulk Media Downloader). Uninstalling the app removes the program; you can delete that folder too.</p>
<h2>Downloading on this website</h2>
<p>When you press Download, the links you pasted are sent to our download server (hosted by Railway). The server fetches the public posts and prepares one ZIP. The files and the ZIP are deleted about one hour after the ZIP is ready. Your IP address is kept only in memory, to limit how many links one visitor can send per hour. It is not written to a database. We do not keep an account of what you downloaded, and the job disappears when the server restarts or the hour is up.</p>
<p>If a human-check is turned on (Cloudflare Turnstile), the page loads Cloudflare's script and the server asks Cloudflare whether the check succeeded. That is off unless the operator sets it up. Turnstile uses its own cookies according to Cloudflare's policy.</p>
<h2>This website</h2>
<p>The pages are hosted on GitHub Pages. They set no analytics cookies. Marked advertisement slots are empty placeholders: no ad network is loaded today. If an ad script is added later (for example Adsterra or PropellerAds), that network can set its own cookies; the slots are labelled Advertisement. GitHub and Railway may log technical data such as IP addresses to run and protect their services. The Windows app download is served by GitHub.</p>
</div>""", crumb='Privacy')

page('/terms/', 'Terms of use | Bulk Media Downloader', 'Terms of use: download only content you have the rights to. Bulk Media Downloader is provided as it is.',
     'Terms of use', f"""<h1>Terms of use</h1><div class="prose">
<p>Updated {TODAY}.</p>
<p>{NAME} (the website and the Windows app) is free and provided as it is, without any warranty. We are not liable for any damage from using it, as far as the law allows.</p>
<p>You may download only content you created, or content that is freely licensed so that you have the right to save it. You must follow the terms of the sites you download from. You are responsible for what you download and what you do with it. Do not use {NAME} to infringe anyone's copyright or other rights.</p>
<p>The website is a convenience for small batches of public links: up to 33 at once, video up to 720p, and a limit on length and size. Auto also saves photos from posts and carousels when the site provides them. A link that fails does not cancel the others. Files are deleted from the server about one hour after the ZIP is ready. We can refuse or slow a visitor who sends too many links.</p>
<p>{NAME} is not affiliated with, endorsed by or sponsored by Instagram, Meta, TikTok, ByteDance, YouTube, Google, X, Pinterest or Reddit. Their names are trademarks of their owners and are used only to say which links the site can read.</p>
<p>The software includes open-source components (yt-dlp, gallery-dl, FFmpeg, Deno, Python and others) under their own licenses; see NOTICE.txt.</p>
</div>""", crumb='Terms')


def write():
    for slug, p in PAGES.items():
        folder = os.path.join(SITE, slug.strip('/'))
        os.makedirs(folder, exist_ok=True)
        with open(os.path.join(folder, 'index.html'), 'w', encoding='utf-8') as f:
            f.write(render(slug, p))
    urls = ''.join(f'<url><loc>{DOMAIN}{s}</loc><lastmod>{TODAY}</lastmod></url>' for s in PAGES)
    with open(os.path.join(SITE, 'sitemap.xml'), 'w') as f:
        f.write(f'<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>\n')
    with open(os.path.join(SITE, 'robots.txt'), 'w') as f:
        f.write(f'User-agent: *\nAllow: /\nSitemap: {DOMAIN}/sitemap.xml\n')
    with open(os.path.join(SITE, 'CNAME'), 'w') as f:
        f.write('bulkmediadownloader.com\n')
    with open(os.path.join(SITE, '404.html'), 'w', encoding='utf-8') as f:
        f.write(render('/404.html', dict(title='Page not found | Bulk Media Downloader', description='This page does not exist.', h1='',
                                         body='<h1>This page does not exist.</h1><p class="lead">Go to the <a href="/">home page</a>.</p>',
                                         faq=[], crumb=None)).replace('<meta name="robots" content="index, follow, max-image-preview:large">',
                                                                      '<meta name="robots" content="noindex">'))
    print('wrote', len(PAGES), 'pages')


if __name__ == '__main__':
    write()
