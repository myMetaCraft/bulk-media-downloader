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
.langs{display:flex;gap:4px;margin-left:12px;flex:none}
.langs button{border:1px solid var(--line);background:#fff;border-radius:8px;padding:5px 9px;font:650 12px/1 system-ui,sans-serif;cursor:pointer;color:var(--muted)}
.langs button[aria-pressed="true"]{background:var(--ink);color:#fff;border-color:var(--ink)}
.lang-sk{display:none}
html.lang-sk{display:block}
html.lang-sk .lang-en{display:none}
html.lang-sk .lang-sk{display:block}
.ad-slot{margin:18px 0;min-height:90px;display:flex;align-items:center;justify-content:center;background:#f3f5f8;border:1px dashed #c5ceda;border-radius:12px;color:#7b8798;font-size:12px;letter-spacing:.08em;text-transform:uppercase}
.ad-slot .ad-placeholder{padding:28px 12px}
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
        'nav_privacy': 'Privacy', 'nav_terms': 'Terms', 'lang_label': 'Language',
        'end_h_tool': 'Need 100 links at once, or 4K?', 'end_h_plain': 'Paste the links. Get the files.',
        'end_btn': 'Get the free Windows app',
        'footer_note': 'Download only what you created or have permission to use. Bulk Media Downloader is not affiliated with Instagram, Meta, TikTok, YouTube, X or Facebook; their names are used only to say which links the site reads.',
        'ad_label': 'Advertisement', 'ad_title': 'Advertisement', 'continue_zip': 'Continue to ZIP',
        'links_label': 'Links from YouTube, Instagram, TikTok, X, Facebook and more',
        'links_ph': 'https://www.youtube.com/watch?v=...\nhttps://www.instagram.com/reel/...\nhttps://www.tiktok.com/@name/video/...',
        'fmt_label': 'Format', 'q_label': 'Quality', 'fmt_mp4': 'Video (MP4)', 'fmt_mp3': 'Audio (MP3)',
        'q720': 'Up to 720p', 'q480': 'Up to 480p', 'q360': 'Up to 360p',
        'hint': 'Up to 30 links at once. Public posts you have the right to save. Files are deleted after one hour.',
        'kinds_empty': 'links. Paste them below.', 'download': 'Download',
        'one_link': 'link', 'few_links': 'links', 'many_links': 'links',
        'over_max': 'Up to {n} at once here.',
        'name_instagram': 'Instagram', 'name_tiktok': 'TikTok', 'name_youtube': 'YouTube',
        'name_x': 'X', 'name_facebook': 'Facebook', 'name_vimeo': 'Vimeo', 'name_other': 'Link',
        'state_queued': 'queued', 'state_downloading': 'downloading', 'state_done': 'done', 'state_error': 'error',
        'of': 'of', 'done_word': 'done', 'keep_open': 'Keep this page open.', 'packing': 'Preparing the ZIP…',
        'downloaded_hour': 'downloaded. Available for one hour.',
        'nothing': 'Nothing could be downloaded from these links.',
        'zip_btn': 'Download all (ZIP)',
        'server_down': 'The server did not answer. Please try again.',
        'turnstile_wait': 'Confirm the check above, then press Download.',
    },
    'sk': {
        'nav_home': 'Domov', 'nav_reels': 'Instagram Reels', 'nav_photos': 'Instagram fotky',
        'nav_tiktok': 'TikTok', 'nav_shorts': 'YouTube Shorts', 'nav_videos': 'YouTube videá',
        'nav_privacy': 'Súkromie', 'nav_terms': 'Podmienky', 'lang_label': 'Jazyk',
        'end_h_tool': 'Potrebujete 100 odkazov naraz, alebo 4K?', 'end_h_plain': 'Vložte odkazy. Stiahnite súbory.',
        'end_btn': 'Bezplatná aplikácia pre Windows',
        'footer_note': 'Sťahujte len to, čo ste vytvorili alebo na čo máte práva. Bulk Media Downloader nie je spojený s Instagramom, Meta, TikTokom, YouTube, X ani Facebookom; ich názvy slúžia len na to, aby bolo jasné, ktoré odkazy stránka číta.',
        'ad_label': 'Reklama', 'ad_title': 'Reklama', 'continue_zip': 'Pokračovať k ZIP',
        'links_label': 'Odkazy z YouTube, Instagramu, TikToku, X, Facebooku a ďalších',
        'links_ph': 'https://www.youtube.com/watch?v=...\nhttps://www.instagram.com/reel/...\nhttps://www.tiktok.com/@name/video/...',
        'fmt_label': 'Formát', 'q_label': 'Kvalita', 'fmt_mp4': 'Video (MP4)', 'fmt_mp3': 'Zvuk (MP3)',
        'q720': 'Najviac 720p', 'q480': 'Najviac 480p', 'q360': 'Najviac 360p',
        'hint': 'Najviac 30 odkazov naraz. Len verejný obsah, na ktorý máte právo. Súbory mažeme po hodine.',
        'kinds_empty': 'odkazov. Vložte ich nižšie.', 'download': 'Stiahnuť',
        'one_link': 'odkaz', 'few_links': 'odkazy', 'many_links': 'odkazov',
        'over_max': 'Najviac {n} naraz.',
        'name_instagram': 'Instagram', 'name_tiktok': 'TikTok', 'name_youtube': 'YouTube',
        'name_x': 'X', 'name_facebook': 'Facebook', 'name_vimeo': 'Vimeo', 'name_other': 'Odkaz',
        'state_queued': 'vo fronte', 'state_downloading': 'sťahuje sa', 'state_done': 'hotovo', 'state_error': 'chyba',
        'of': 'z', 'done_word': 'hotovo', 'keep_open': 'Nechajte túto stránku otvorenú.', 'packing': 'Pripravujem ZIP…',
        'downloaded_hour': 'stiahnutých. K dispozícii jednu hodinu.',
        'nothing': 'Z týchto odkazov sa nepodarilo nič stiahnuť.',
        'zip_btn': 'Stiahnuť všetko (ZIP)',
        'server_down': 'Server neodpovedal. Skúste to znova.',
        'turnstile_wait': 'Najprv potvrďte kontrolu vyššie a potom stlačte Stiahnuť.',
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
    <select id="format" data-i18n-label="fmt_label" aria-label="Format"><option value="mp4" data-i18n="fmt_mp4">Video (MP4)</option><option value="mp3" data-i18n="fmt_mp3">Audio (MP3)</option></select>
    <select id="quality" data-i18n-label="q_label" aria-label="Quality"><option value="720" data-i18n="q720">Up to 720p</option><option value="480" data-i18n="q480">Up to 480p</option><option value="360" data-i18n="q360">Up to 360p</option></select>
    <button class="go" id="go" type="button" disabled data-i18n="download">Download</button>
  </div>
  <div id="turnstile" hidden></div>
  <div class="err" id="err" role="alert"></div>
  <div class="hint" data-i18n="hint">Up to 30 links at once. Public posts you have the right to save. Files are deleted after one hour.</div>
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
  var MAX = 30, turnstileKey = null, pendingZip = null;
  var $ = function (id) { return document.getElementById(id); };
  var job = null, timer = null;
  function t(k) { return (window.bmdT && window.bmdT(k)) || k; }
  function lang() { return (window.bmdLang && window.bmdLang()) || 'en'; }
  function plural(n) {
    if (lang() === 'sk') return n === 1 ? t('one_link') : (n >= 2 && n <= 4 ? t('few_links') : t('many_links'));
    return n === 1 ? t('one_link') : t('many_links');
  }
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
  function renderJob() {
    var box = $('res'); box.hidden = false; box.replaceChildren();
    var ok = job.items.filter(function (i) { return normState(i.state) === 'done'; }).length;
    if (job.done && job.zip) {
      var z = el('div', 'zip'), b = el('button', '', t('zip_btn') + ' (' + size(job.zip.size) + ')');
      b.type = 'button';
      b.onclick = function () { pendingZip = full(job.zip.url); $('gate').hidden = false; $('gate-go').focus(); };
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
      if (st === 'downloading') { var bar = el('div', 'bar'), fill = el('i'); fill.style.width = Math.max(4, i.percent || 0) + '%'; bar.append(fill); what.append(bar); }
      if (i.error) what.append(el('div', 'e', i.error));
      if (i.links && i.links.length) { var fl = el('div', 'files'); i.links.forEach(function (l) { var a = el('a', '', l.name + ' (' + size(l.size) + ')'); a.href = full(l.url); a.rel = 'nofollow'; fl.append(a); }); what.append(fl); }
      row.append(what);
      var label = st === 'downloading' && i.percent ? (i.percent + '%') : (t('state_' + st) || st);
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
  $('gate-go').onclick = function () { $('gate').hidden = true; if (pendingZip) location.href = pendingZip; };
  $('go').onclick = function () {
    $('err').textContent = ''; clearTimeout(timer);
    if (turnstileKey && !token()) { $('err').textContent = t('turnstile_wait'); return; }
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
  document.addEventListener('bmd-lang', function () { count(); if (job) renderJob(); });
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
    count();
  }).catch(function () {});
  syncFormat();
  count();
})();
</script>""".replace('__API__', API).replace('__API2__', API_FALLBACK)

PAGES = {}


def page(slug, title, description, h1, body, faq=None, crumb=None, tool=False, faq_sk=None):
    PAGES[slug] = dict(title=title, description=description, h1=h1, body=body, faq=faq or [], faq_sk=faq_sk or [], crumb=crumb, tool=tool)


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
    blob = json.dumps(STRINGS, ensure_ascii=False, separators=(',', ':'))
    return f'''<script>
(function () {{
  var STR = {blob};
  function lang() {{
    try {{
      if (document.documentElement.classList.contains('lang-sk')) return 'sk';
      return localStorage.getItem('bmd-lang') === 'sk' ? 'sk' : 'en';
    }} catch (e) {{ return 'en'; }}
  }}
  window.bmdLang = lang;
  window.bmdT = function (k) {{
    var l = lang();
    return (STR[l] && STR[l][k]) || (STR.en && STR.en[k]) || '';
  }};
  function apply() {{
    var sk = lang() === 'sk';
    document.documentElement.lang = sk ? 'sk' : 'en';
    document.documentElement.classList.toggle('lang-sk', sk);
    document.querySelectorAll('[data-i18n]').forEach(function (el) {{
      var v = window.bmdT(el.getAttribute('data-i18n'));
      if (v) el.textContent = v;
    }});
    document.querySelectorAll('[data-i18n-html]').forEach(function (el) {{
      var v = window.bmdT(el.getAttribute('data-i18n-html'));
      if (v) el.innerHTML = v;
    }});
    document.querySelectorAll('[data-i18n-placeholder]').forEach(function (el) {{
      var v = window.bmdT(el.getAttribute('data-i18n-placeholder'));
      if (v) el.setAttribute('placeholder', v);
    }});
    document.querySelectorAll('[data-i18n-label]').forEach(function (el) {{
      var v = window.bmdT(el.getAttribute('data-i18n-label'));
      if (v) el.setAttribute('aria-label', v);
    }});
    document.querySelectorAll('.langs button').forEach(function (b) {{
      b.setAttribute('aria-pressed', b.getAttribute('data-lang') === (sk ? 'sk' : 'en') ? 'true' : 'false');
    }});
    var group = document.querySelector('.langs');
    if (group) group.setAttribute('aria-label', window.bmdT('lang_label') || 'Language');
    document.dispatchEvent(new Event('bmd-lang'));
  }}
  window.bmdSetLang = function (l) {{
    try {{ localStorage.setItem('bmd-lang', l === 'sk' ? 'sk' : 'en'); }} catch (e) {{}}
    document.documentElement.classList.toggle('lang-sk', l === 'sk');
    apply();
  }};
  document.addEventListener('click', function (e) {{
    var b = e.target.closest && e.target.closest('.langs [data-lang]');
    if (!b) return;
    window.bmdSetLang(b.getAttribute('data-lang'));
  }});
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
    if p['crumb']:
        ld.append({'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': [
            {'@type': 'ListItem', 'position': 1, 'name': NAME, 'item': DOMAIN + '/'},
            {'@type': 'ListItem', 'position': 2, 'name': p['crumb'], 'item': url}]})
    nav = ''.join(f'<a href="{s}" data-i18n="{k}">{esc(t)}</a>' for s, k, t in NAV)
    crumbs = f'<div class="crumbs"><a href="/">{NAME}</a> / {esc(p["crumb"])}</div>' if p['crumb'] else ''
    faq_en = f'<div class="lang-en">{faq_html(p["faq"])}</div>' if p['faq'] else ''
    faq_sk = f'<div class="lang-sk">{faq_html(p["faq_sk"], "Otázky", "faq-sk")}</div>' if p.get('faq_sk') else ''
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
<script>try{{if(localStorage.getItem('bmd-lang')==='sk')document.documentElement.classList.add('lang-sk')}}catch(e){{}}</script>
<title>{esc(p['title'])}</title>
<meta name="description" content="{esc(p['description'])}">
<link rel="canonical" href="{url}">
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
<header class="top"><a class="brand" href="/"><img src="/icon-512.png" alt="" width="32" height="32">{NAME}</a><nav aria-label="Downloaders">{nav}</nav><div class="langs" role="group" aria-label="Language"><button type="button" data-lang="en">EN</button><button type="button" data-lang="sk">SK</button></div></header>
{crumbs}
<main>
{top}
{p['body']}
{mid}
{faq_en}
{faq_sk}
{bottom}
<section class="end"><h2 data-i18n="{end_key}">{end_fallback}</h2><a class="btn" data-i18n="end_btn" href="{DOWNLOAD}">Get the free Windows app</a></section>
</main>
<footer>
<nav><a href="/" data-i18n="nav_home">Home</a>{nav}<a href="/privacy/" data-i18n="nav_privacy">Privacy</a><a href="/terms/" data-i18n="nav_terms">Terms</a></nav>
<p data-i18n="footer_note">Download only what you created or have permission to use. {NAME} is not affiliated with Instagram, Meta, TikTok, YouTube, X or Facebook; their names are used only to say which links the site reads.</p>
</footer>
</div>
<script src="/config.js"></script>
{i18n_script()}
{TOOL_JS if p.get('tool') else ''}
</body>
</html>
"""


# ------------------------------------------------------------------ home
page('/', 'Bulk Media Downloader: Free Bulk Video & Photo Downloader',
     'Paste up to 30 links from YouTube, Instagram, TikTok, X or Facebook and download them as one ZIP. Free in the browser, no account.',
     'Paste 30 links. Get one ZIP.', f"""
<section class="hero">
  <div class="lang-en">
    <h1>Paste 30 links. <span class="m">Get one ZIP.</span></h1>
    <p class="lead">Download public videos from YouTube, Instagram, TikTok, X, Facebook and many other sites, many at once, in your browser. You get one ZIP on your device.</p>
    <p class="small">Free, no account. On the website, video is up to 720p and about 10 minutes. Need 100 links or 4K? Get the <a href="{DOWNLOAD}">free Windows app</a>.</p>
  </div>
  <div class="lang-sk">
    <h1>Vložte 30 odkazov. <span class="m">Dostanete jeden ZIP.</span></h1>
    <p class="lead">Stiahnite verejné videá z YouTube, Instagramu, TikToku, X, Facebooku a mnohých ďalších stránok, veľa naraz, priamo v prehliadači. Na zariadenie príde jeden ZIP.</p>
    <p class="small">Zadarmo, bez účtu. Na webe je video najviac 720p a približne 10 minút. Potrebujete 100 odkazov alebo 4K? Stiahnite <a href="{DOWNLOAD}">bezplatnú aplikáciu pre Windows</a>.</p>
  </div>
  {TOOL}
</section>

<div class="lang-en">
<h2>How it works</h2>
<ol class="steps">
  <li><h3>Copy the links</h3>In YouTube, Instagram, TikTok, X or Facebook, tap Share and Copy link. Collect as many as you want.</li>
  <li><h3>Paste them all at once</h3>One link per line, or a whole message. The page finds every link and counts them, up to 30.</li>
  <li><h3>Press Download</h3>Pick video (MP4) or audio (MP3), and a quality up to 720p. When it finishes, press Download all (ZIP).</li>
</ol>
<h2>What it downloads</h2>
<div class="grid">
  <div class="card"><h3>YouTube</h3><p>Videos and Shorts as MP4 up to 720p, or MP3. Longer than about 10 minutes is left for the Windows app.</p><a class="more" href="/youtube-video-downloader/">YouTube video downloader</a></div>
  <div class="card"><h3>Instagram</h3><p>Public Reels, video posts and photos. Carousels come out slide by slide.</p><a class="more" href="/instagram-reels-downloader/">Instagram Reels downloader</a></div>
  <div class="card"><h3>TikTok</h3><p>Public TikTok videos as MP4, many at once.</p><a class="more" href="/tiktok-downloader/">TikTok downloader</a></div>
  <div class="card"><h3>X and Facebook</h3><p>Public posts with a video. A link that the site blocks is reported, and the rest of the batch continues.</p><a class="more" href="/youtube-shorts-downloader/">YouTube Shorts downloader</a></div>
</div>
<h2>Why Bulk Media Downloader</h2>
<div class="why">
  <div><h3>Many links, one ZIP</h3><p>Paste up to 30 links and download the successful files as one ZIP.</p></div>
  <div><h3>A failed link does not stop the rest</h3><p>The ZIP holds what worked, plus a short report of what failed.</p></div>
  <div><h3>No account</h3><p>Nothing to sign up for. Paste, download, done.</p></div>
  <div><h3>Photos and carousels too</h3><p>Instagram photo posts and every slide of a carousel come out as full-size pictures.</p></div>
  <div><h3>Gone after an hour</h3><p>Files are deleted from the server about one hour after the ZIP is ready.</p></div>
  <div><h3>A Windows app for big batches</h3><p>The free app takes up to 100 links at once, saves in up to 4K, and downloads from your own connection.</p></div>
</div>
<p class="note">Download only videos and photos you made yourself, or that are freely licensed for you to save. You are responsible for having the rights. Private posts and posts that need a login cannot be downloaded. See the <a href="/terms/">terms</a>.</p>
</div>
<div class="lang-sk">
<h2>Ako to funguje</h2>
<ol class="steps">
  <li><h3>Skopírujte odkazy</h3>Na YouTube, Instagrame, TikToku, X alebo Facebooku klepnite na Zdieľať a Kopírovať odkaz.</li>
  <li><h3>Vložte ich naraz</h3>Jeden odkaz na riadok, alebo celú správu. Stránka nájde každý odkaz a spočíta ich, najviac 30.</li>
  <li><h3>Stlačte Stiahnuť</h3>Vyberte video (MP4) alebo zvuk (MP3) a kvalitu do 720p. Keď to skončí, stlačte Stiahnuť všetko (ZIP).</li>
</ol>
<h2>Čo stiahne</h2>
<div class="grid">
  <div class="card"><h3>YouTube</h3><p>Videá a Shorts ako MP4 do 720p, alebo MP3. Dlhšie ako približne 10 minút nechajte na aplikáciu pre Windows.</p><a class="more" href="/youtube-video-downloader/">Sťahovanie videí z YouTube</a></div>
  <div class="card"><h3>Instagram</h3><p>Verejné Reels, videopríspevky a fotky. Karusel ide snímka po snímke.</p><a class="more" href="/instagram-reels-downloader/">Sťahovanie Instagram Reels</a></div>
  <div class="card"><h3>TikTok</h3><p>Verejné videá z TikToku ako MP4, veľa naraz.</p><a class="more" href="/tiktok-downloader/">Sťahovanie z TikToku</a></div>
  <div class="card"><h3>X a Facebook</h3><p>Verejné príspevky s videom. Odkaz, ktorý stránka zablokuje, sa zapíše do hlásenia a zvyšok dávky pokračuje.</p><a class="more" href="/youtube-shorts-downloader/">Sťahovanie YouTube Shorts</a></div>
</div>
<h2>Prečo Bulk Media Downloader</h2>
<div class="why">
  <div><h3>Veľa odkazov, jeden ZIP</h3><p>Vložte až 30 odkazov a úspešné súbory stiahnite ako jeden ZIP.</p></div>
  <div><h3>Zlyhaný odkaz nezastaví ostatné</h3><p>V ZIPe je to, čo sa podarilo, a krátke hlásenie o tom, čo zlyhalo.</p></div>
  <div><h3>Bez účtu</h3><p>Nie je sa kam registrovať. Vložiť, stiahnuť, hotovo.</p></div>
  <div><h3>Aj fotky a karusely</h3><p>Fotky z Instagramu a každá snímka karuselu sa uložia v plnej veľkosti.</p></div>
  <div><h3>Po hodine preč</h3><p>Súbory zmažeme zo servera približne hodinu po tom, čo je ZIP hotový.</p></div>
  <div><h3>Aplikácia pre veľké dávky</h3><p>Bezplatná aplikácia vezme až 100 odkazov naraz, ukladá až do 4K a sťahuje cez vaše pripojenie.</p></div>
</div>
<p class="note">Sťahujte len videá a fotky, ktoré ste vytvorili vy, alebo ktoré máte voľne licencované. Za práva zodpovedáte vy. Súkromné príspevky a príspevky, ktoré vyžadujú prihlásenie, stiahnuť nejde. Pozrite <a href="/terms/">podmienky</a>.</p>
</div>
""", tool=True, faq=[
    ('Is Bulk Media Downloader free?', 'Yes. The website and the Windows app are free and need no account. On the website you can paste up to 30 links at once and about 120 links per hour. Video there is up to 720p and about 10 minutes. The app takes up to 100 links and higher quality.'),
    ('Do I need to install anything?', 'No. Paste the links on this page and download one ZIP in your browser, on a computer or a phone. The Windows app is optional, for big batches and 4K.'),
    ('How long are my files kept?', 'About one hour after the ZIP is ready. Then they are deleted from the server, so download them right away.'),
    ('Which sites does it support?', 'YouTube (videos and Shorts), Instagram (Reels, videos, photos and carousels), TikTok, X, Facebook and many other public video links. It is built on yt-dlp. A site that blocks the server is marked on that line; the other links still finish.'),
    ('Does it work on Mac or phones?', 'The website works in a browser, including iPhone and Android. The app is for Windows 10 and 11.'),
    ('Why does a link fail?', 'The post may be private, deleted, too long for the free limit, or the site may be blocking downloads from a server. The error is written next to that link and, if anything else succeeded, inside the ZIP as failures.txt.'),
    ('Can I download private posts?', 'No. Bulk Media Downloader never logs in to your accounts, so it only downloads posts anyone can see without logging in.'),
    ('Is it legal to download videos?', 'Only if you have the rights. Download your own content, or content that is freely licensed for you to save. Re-uploading other people\'s videos without permission is not allowed. You are responsible for what you download.'),
], faq_sk=[
    ('Je Bulk Media Downloader zadarmo?', 'Áno. Web aj aplikácia pre Windows sú zadarmo a bez účtu. Na webe vložíte najviac 30 odkazov naraz a približne 120 odkazov za hodinu. Video je najviac 720p a približne 10 minút. Aplikácia zvládne až 100 odkazov a vyššiu kvalitu.'),
    ('Musím niečo inštalovať?', 'Nie. Odkazy vložíte na tejto stránke a ZIP stiahnete v prehliadači, na počítači aj v telefóne. Aplikácia pre Windows je voliteľná, na veľké dávky a 4K.'),
    ('Ako dlho súbory držíte?', 'Približne hodinu po tom, čo je ZIP hotový. Potom ich zo servera zmažeme, takže si ich stiahnite hneď.'),
    ('Ktoré stránky podporuje?', 'YouTube (videá a Shorts), Instagram (Reels, videá, fotky a karusely), TikTok, X, Facebook a mnoho ďalších verejných video odkazov. Beží na yt-dlp. Keď stránka server zablokuje, chyba sa ukáže pri tom odkaze a ostatné odkazy dobehnú.'),
    ('Funguje to na Macu a v telefóne?', 'Web funguje v prehliadači, aj na iPhone a Androide. Aplikácia je pre Windows 10 a 11.'),
    ('Prečo odkaz zlyhá?', 'Príspevok môže byť súkromný, zmazaný, dlhší ako bezplatný limit, alebo stránka sťahovanie zo servera blokuje. Chyba je pri tom odkaze a, ak sa niečo iné podarilo, aj v súbore failures.txt vo vnútri ZIP.'),
    ('Dajú sa stiahnuť súkromné príspevky?', 'Nie. Bulk Media Downloader sa nikdy neprihlasuje do vašich účtov, takže stiahne len to, čo vidí ktokoľvek bez prihlásenia.'),
    ('Je sťahovanie videí legálne?', 'Len ak na to máte práva. Sťahujte vlastný obsah alebo obsah, ktorý máte voľne licencovaný. Znovu nahrávať cudzie videá bez dovolenia sa nesmie. Za to, čo stiahnete, zodpovedáte vy.'),
])

# ------------------------------------------------------------------ platform pages
def platform_page(slug, crumb, title, desc, h1, lead, copy_steps, details_html, faq):
    sk = SK_PLATFORM.get(slug, {})
    sk_head = f'<div class="lang-sk"><h1>{sk["h1"]}</h1><p class="lead">{sk["lead"]}</p></div>' if sk else ''
    sk_rest = f'<div class="lang-sk">{sk["rest"]}</div>' if sk else ''
    body = f"""
<div class="lang-en"><h1>{h1}</h1>
<p class="lead">{lead}</p></div>
{sk_head}
{TOOL}
<div class="lang-en">
<p class="small" style="margin-top:12px">On this website, video is up to 720p and about 10 minutes. For up to 100 links and 4K, get the <a href="{DOWNLOAD}">free Windows app</a>.</p>
<h2>How to download {crumb} in bulk</h2>
<ol class="steps">
  <li><h3>Copy the links</h3>{copy_steps}</li>
  <li><h3>Paste them above</h3>Paste all the links into the box at once. One per line, or a whole message: every link is found.</li>
  <li><h3>Download</h3>Choose MP4 or MP3, and a quality up to 720p. Then press Download all (ZIP).</li>
</ol>
<div class="prose">{details_html}</div>
<p class="note">Download only what you made or have the right to save. Posts that are private or need a login cannot be downloaded.</p>
</div>
{sk_rest}
"""
    page(slug, title, desc, h1, body, faq=faq, faq_sk=sk.get('faq'), crumb=crumb, tool=True)


_APP = f'<p class="small" style="margin-top:12px">Na tomto webe je video najviac 720p a približne 10 minút. Na 100 odkazov a 4K je <a href="{DOWNLOAD}">bezplatná aplikácia pre Windows</a>.</p>'
_NOTE = '<p class="note">Sťahujte len to, čo ste vytvorili alebo na čo máte právo. Súkromné príspevky a príspevky, ktoré vyžadujú prihlásenie, stiahnuť nejde.</p>'

SK_PLATFORM = {
    '/instagram-reels-downloader/': {
        'h1': 'Sťahovanie Instagram Reels <span class="m">pre veľa reelov naraz</span>',
        'lead': 'Verejné Instagram Reels vložíte po desiatkach. Stlačíte Stiahnuť a každý reel príde ako MP4 v jednom ZIPe.',
        'rest': _APP + '''<h2>Ako stiahnuť veľa Reels</h2>
<ol class="steps"><li><h3>Skopírujte odkazy</h3>V Instagrame otvorte reel, klepnite na lietadielko alebo tri bodky a potom Kopírovať odkaz.</li>
<li><h3>Vložte ich hore</h3>Všetky naraz, jeden na riadok, alebo celú správu.</li>
<li><h3>Stiahnite</h3>Vyberte MP4 alebo MP3 a kvalitu do 720p. Potom Stiahnuť všetko (ZIP).</li></ol>
<div class="prose"><p>Každý reel je MP4 pomenovaný podľa účtu a textu. Reels idú jeden po druhom s krátkou pauzou, lebo Instagram obmedzuje neprihlásených návštevníkov. Odkaz, ktorý Instagram neukáže, sa označí a zvyšok dávky pokračuje.</p></div>''' + _NOTE,
        'faq': [('Koľko reelov naraz?', 'Na webe najviac 30, v aplikácii pre Windows až 100.'),
                ('Potrebujem účet na Instagrame?', 'Nie. Sťahujú sa len verejné reels, bez prihlásenia.'),
                ('Dá sa uložiť len zvuk?', 'Áno. Ako formát vyberte Zvuk (MP3).')],
    },
    '/instagram-photo-downloader/': {
        'h1': 'Sťahovanie fotiek z Instagramu, <span class="m">aj karusely</span>',
        'lead': 'Verejné fotky a každá snímka karuselu v plnej veľkosti, z viacerých príspevkov naraz.',
        'rest': _APP + '''<h2>Ako stiahnuť fotky</h2>
<ol class="steps"><li><h3>Skopírujte odkaz</h3>Otvorte príspevok, klepnite na lietadielko alebo tri bodky a Kopírovať odkaz.</li>
<li><h3>Vložte ich hore</h3>Všetky odkazy naraz.</li>
<li><h3>Stiahnite</h3>Nechajte formát Video (MP4), aby sa fotky nepreskočili. Zvuk (MP3) fotky vynechá.</li></ol>
<div class="prose"><p>Každá fotka sa uloží v najväčšej veľkosti, ktorú Instagram ponúka. Karusel dá jeden súbor na snímku. Video snímky v karuseli sú MP4 vedľa obrázkov.</p></div>''' + _NOTE,
        'faq': [('Stiahne každú snímku karuselu?', 'Áno. Každá snímka je vlastný súbor, v poradí.'),
                ('V akej veľkosti?', 'V najväčšej, ktorú Instagram pre príspevok dáva.'),
                ('Dajú sa fotky zo súkromného účtu?', 'Nie. Len príspevky, ktoré vidno bez prihlásenia.')],
    },
    '/tiktok-downloader/': {
        'h1': 'Sťahovanie z TikToku <span class="m">pre veľa videí naraz</span>',
        'lead': 'Vložte zoznam odkazov na TikTok a každé verejné video príde ako MP4 v jednom ZIPe.',
        'rest': _APP + '''<h2>Ako stiahnuť videá z TikToku</h2>
<ol class="steps"><li><h3>Skopírujte odkaz</h3>Na videu klepnite na Zdieľať a Kopírovať odkaz. Fungujú aj krátke odkazy vm.tiktok.com.</li>
<li><h3>Vložte ich hore</h3>Všetky naraz.</li>
<li><h3>Stiahnite</h3>MP4 do 720p, alebo len zvuk ako MP3. Potom jeden ZIP.</li></ol>
<div class="prose"><p>Súbor je pomenovaný podľa autora a textu. Zmazané alebo súkromné video sa označí dôvodom a zvyšok dávky pokračuje. Fotopríspevky sa uložia ako obrázky, keď ich TikTok ukáže bez prihlásenia.</p></div>''' + _NOTE,
        'faq': [('Fungujú krátke odkazy?', 'Áno, vm.tiktok.com aj plné odkazy.'),
                ('Koľko videí naraz?', 'Na webe najviac 30, v aplikácii až 100.'),
                ('Dá sa len zvuk?', 'Áno. Vyberte Zvuk (MP3).')],
    },
    '/youtube-shorts-downloader/': {
        'h1': 'Sťahovanie YouTube Shorts <span class="m">pre celé zoznamy</span>',
        'lead': 'Pozbierajte Shorts, vložte odkazy a každý Short príde ako zvislé MP4 v jednom ZIPe.',
        'rest': _APP + '''<h2>Ako stiahnuť Shorts</h2>
<ol class="steps"><li><h3>Skopírujte odkaz</h3>Na Shorts klepnite na Zdieľať a Kopírovať odkaz. Fungujú odkazy youtube.com/shorts/…</li>
<li><h3>Vložte ich hore</h3>Všetky naraz.</li>
<li><h3>Stiahnite</h3>MP4 do 720p, alebo zvuk ako MP3. Potom Stiahnuť všetko (ZIP).</li></ol>
<div class="prose"><p>Short ostane zvislý, v tvare 9:16. Shorts s vekovým obmedzením vyžadujú prihlásenie a stiahnuť ich nejde. Keď YouTube požiada o potvrdenie, že nie ste robot, odkaz sa označí a ostatné pokračujú.</p></div>''' + _NOTE,
        'faq': [('Uložia sa Shorts zvislo?', 'Áno, v rovnakom tvare 9:16 ako na YouTube.'),
                ('Dajú sa Shorts ako MP3?', 'Áno. Vyberte Zvuk (MP3).'),
                ('Koľko Shorts naraz?', 'Na webe najviac 30, v aplikácii až 100.')],
    },
    '/youtube-video-downloader/': {
        'h1': 'Sťahovanie videí z YouTube: <span class="m">veľa videí, jedno kliknutie</span>',
        'lead': 'Vložte zoznam odkazov na YouTube. Na webe je video do 720p alebo zvuk ako MP3, všetko v jednom ZIPe.',
        'rest': _APP + '''<h2>Ako stiahnuť videá z YouTube</h2>
<ol class="steps"><li><h3>Skopírujte odkaz</h3>Pod videom klepnite na Zdieľať a Kopírovať odkaz. Funguje youtu.be aj youtube.com/watch.</li>
<li><h3>Vložte ich hore</h3>Všetky naraz.</li>
<li><h3>Stiahnite</h3>Na webe najviac 720p, alebo Zvuk (MP3). Potom jeden ZIP.</li></ol>
<div class="prose"><p>YouTube drží obraz a zvuk osobitne; server ich spojí do jedného MP4. Odkaz na video v playliste stiahne len to video. Videá dlhšie ako približne 10 minút web odmietne. 4K je v aplikácii pre Windows, nie na bezplatnom webe.</p></div>''' + _NOTE,
        'faq': [('Dá sa YouTube v 4K?', 'Na webe nie, limit je 720p. 4K je v bezplatnej aplikácii pre Windows, keď video 4K má.'),
                ('Dá sa YouTube ako MP3?', 'Áno. Vyberte Zvuk (MP3).'),
                ('Stiahne odkaz na playlist celý playlist?', 'Odkaz na jedno video v playliste stiahne len to video.')],
    },
}


platform_page('/instagram-reels-downloader/', 'Instagram Reels',
              'Instagram Reels Downloader: Download Many Reels at Once',
              'Download public Instagram Reels in bulk: paste 20, 30 or 100 reel links and get every video as MP4 in one folder or ZIP. Free Windows app.',
              'Instagram Reels downloader for <span class="m">many reels at once</span>',
              'Save public Instagram Reels by the dozen. Paste the reel links, press Download, and get every reel as an MP4 in one ZIP (up to 720p on the website).',
              'In Instagram, open a reel, tap the paper plane or the three dots, then Copy link. Do it for every reel you want.',
              """<h2>What you get</h2>
<p>Each reel is saved as an MP4 file named after the account and the caption, so you can tell them apart at a glance. Reels download one after another with a short pause between them, because Instagram limits how fast visitors who are not logged in can open posts. A batch of 30 reels usually takes a few minutes.</p>
<p>Links to normal posts work too: a video post is saved as a video, a photo post as pictures, and a carousel slide by slide. For photo posts, see the <a href="/instagram-photo-downloader/">Instagram photo downloader</a>.</p>
<h2>Good to know</h2>
<ul><li>Only public reels can be downloaded. The app never asks for your Instagram login.</li>
<li>If Instagram shows a reel only to logged-in users, the app marks it with the reason, and the rest of the batch goes on.</li>
<li>If Instagram starts limiting downloads, wait a few minutes and press Retry on the reels that failed.</li></ul>""",
              [('How many reels can I download at once?', 'Up to 30 on the website, and up to 100 in the Windows app.'),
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
              'TikTok Downloader: Bulk Download TikTok Videos for Free',
              'Download many public TikTok videos at once. Paste the links, press Download and get every TikTok as MP4 in one folder or ZIP. Free Windows app, no account.',
              'TikTok downloader for <span class="m">many videos at once</span>',
              'Paste a list of TikTok links and get every video as an MP4 file. No account and no ads, and no pasting links one by one into a website.',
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

# ------------------------------------------------------------------ legal
page('/privacy/', 'Privacy | Bulk Media Downloader', 'What Bulk Media Downloader stores: links for the download, an in-memory rate limit, and files for about an hour.',
     'Privacy', f"""<div class="lang-en"><h1>Privacy</h1><div class="prose">
<p>Updated {TODAY}.</p>
<h2>The Windows app</h2>
<p>The app runs on your computer. The links you paste and the files you download stay on your computer: it downloads straight from the sites you link to, using your own internet connection. It does not send those links to us.</p>
<p>The app connects to the internet only to download the links you give it, to check for a newer version of its download engine (from PyPI), and to check whether a newer version of the app is out (from GitHub). These requests carry no information about you or your downloads.</p>
<p>Settings and a small log file are kept in your user folder (%LOCALAPPDATA%\\Bulk Media Downloader). Uninstalling the app removes the program; you can delete that folder too.</p>
<h2>Downloading on this website</h2>
<p>When you press Download, the links you pasted are sent to our download server (hosted by Railway). The server fetches the public posts and prepares one ZIP. The files and the ZIP are deleted about one hour after the ZIP is ready. Your IP address is kept only in memory, to limit how many links one visitor can send per hour. It is not written to a database. We do not keep an account of what you downloaded, and the job disappears when the server restarts or the hour is up.</p>
<p>If a human-check is turned on (Cloudflare Turnstile), the page loads Cloudflare's script and the server asks Cloudflare whether the check succeeded. That is off unless the operator sets it up. Turnstile uses its own cookies according to Cloudflare's policy.</p>
<h2>This website</h2>
<p>The pages are hosted on GitHub Pages. They set no analytics cookies. The language choice (English or Slovak) is saved in your browser's local storage on this site. Marked advertisement slots are empty placeholders: no ad network is loaded today. If an ad script is added later (for example Adsterra or PropellerAds), that network can set its own cookies; the slots are labelled Advertisement. GitHub and Railway may log technical data such as IP addresses to run and protect their services. The Windows app download is served by GitHub.</p>
</div></div>
<div class="lang-sk"><h1>Súkromie</h1><div class="prose">
<p>Aktualizované {TODAY}.</p>
<h2>Aplikácia pre Windows</h2>
<p>Aplikácia beží na vašom počítači. Odkazy aj súbory ostávajú u vás: sťahuje priamo zo stránok, na ktoré odkazujete, cez vaše internetové pripojenie. Tieto odkazy nám neposiela.</p>
<p>Do internetu sa pripája len aby stiahla odkazy, ktoré jej dáte, aby skontrolovala novšiu verziu sťahovacieho nástroja (PyPI) a či nevyšla novšia verzia aplikácie (GitHub). Tieto požiadavky nenesú údaje o vás ani o vašich súboroch.</p>
<p>Nastavenia a malý denník sú v priečinku používateľa (%LOCALAPPDATA%\\Bulk Media Downloader). Odinštalovanie zmaže program; ten priečinok môžete zmazať tiež.</p>
<h2>Sťahovanie na tomto webe</h2>
<p>Keď stlačíte Stiahnuť, vložené odkazy idú na náš server (Railway). Server stiahne verejné príspevky a pripraví jeden ZIP. Súbory aj ZIP zmažeme približne hodinu po tom, čo je ZIP hotový. IP adresa ostáva len v pamäti, aby sme obmedzili, koľko odkazov môže jeden návštevník poslať za hodinu. Nezapisujeme ju do databázy. Nevedieme účet toho, čo ste stiahli, a úloha zmizne pri reštarte servera alebo po uplynutí hodiny.</p>
<p>Ak je zapnutá kontrola človeka (Cloudflare Turnstile), stránka načíta skript Cloudflare a server sa Cloudflare opýta, či kontrola prešla. Štandardne je to vypnuté. Turnstile používa vlastné cookies podľa pravidiel Cloudflare.</p>
<h2>Tento web</h2>
<p>Stránky sú na GitHub Pages. Nenastavujú analytické cookies. Voľba jazyka (slovenčina alebo angličtina) sa ukladá do local storage vo vašom prehliadači. Označené reklamné plochy sú prázdne: dnes sa nenačítava žiadna reklamná sieť. Ak sa neskôr doplní reklamný skript (napríklad Adsterra alebo PropellerAds), tá sieť si môže nastaviť vlastné cookies; plochy sú označené ako Reklama. GitHub a Railway môžu kvôli prevádzke zaznamenávať technické údaje, napríklad IP adresy. Inštalátor aplikácie pre Windows sťahujete z GitHubu.</p>
</div></div>""", crumb='Privacy')

page('/terms/', 'Terms of use | Bulk Media Downloader', 'Terms of use: download only content you have the rights to. Bulk Media Downloader is provided as it is.',
     'Terms of use', f"""<div class="lang-en"><h1>Terms of use</h1><div class="prose">
<p>Updated {TODAY}.</p>
<p>{NAME} (the website and the Windows app) is free and provided as it is, without any warranty. We are not liable for any damage from using it, as far as the law allows.</p>
<p>You may download only content you created, or content that is freely licensed so that you have the right to save it. You must follow the terms of the sites you download from. You are responsible for what you download and what you do with it. Do not use {NAME} to infringe anyone's copyright or other rights.</p>
<p>The website is a convenience for small batches of public links: up to 30 at once, video up to 720p, and a limit on length and size. A link that fails does not cancel the others. Files are deleted from the server about one hour after the ZIP is ready. We can refuse or slow a visitor who sends too many links.</p>
<p>{NAME} is not affiliated with, endorsed by or sponsored by Instagram, Meta, TikTok, ByteDance, YouTube, Google, X or Facebook. Their names are trademarks of their owners and are used only to say which links the site can read.</p>
<p>The software includes open-source components (yt-dlp, FFmpeg, Deno, Python and others) under their own licenses; see NOTICE.txt.</p>
</div></div>
<div class="lang-sk"><h1>Podmienky používania</h1><div class="prose">
<p>Aktualizované {TODAY}.</p>
<p>{NAME} (web aj aplikácia pre Windows) je zadarmo a poskytuje sa tak, ako je, bez záruky. Za škodu z používania nezodpovedáme, v rozsahu, v akom to zákon dovoľuje.</p>
<p>Sťahovať smiete len obsah, ktorý ste vytvorili, alebo obsah s voľnou licenciou, takže máte právo si ho uložiť. Musíte dodržať podmienky stránok, z ktorých sťahujete. Za to, čo stiahnete a čo s tým urobíte, zodpovedáte vy. Nepoužívajte {NAME} na porušovanie autorských ani iných práv.</p>
<p>Web je pomôcka na malé dávky verejných odkazov: najviac 30 naraz, video do 720p a limit dĺžky aj veľkosti. Odkaz, ktorý zlyhá, nezruší ostatné. Súbory zo servera zmažeme približne hodinu po tom, čo je ZIP hotový. Návštevníka, ktorý posiela príliš veľa odkazov, môžeme odmietnuť alebo spomaliť.</p>
<p>{NAME} nie je spojený s Instagramom, Meta, TikTokom, ByteDance, YouTube, Googlom, X ani Facebookom a nie je nimi podporovaný. Ich názvy sú ochranné známky vlastníkov a používame ich len aby bolo jasné, ktoré odkazy stránka číta.</p>
<p>Softvér obsahuje open-source časti (yt-dlp, FFmpeg, Deno, Python a ďalšie) s vlastnými licenciami; pozrite NOTICE.txt.</p>
</div></div>""", crumb='Terms')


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
                                         body='<div class="lang-en"><h1>This page does not exist.</h1><p class="lead">Go to the <a href="/">home page</a>.</p></div><div class="lang-sk"><h1>Táto stránka neexistuje.</h1><p class="lead">Prejdite na <a href="/">domovskú stránku</a>.</p></div>',
                                         faq=[], crumb=None)).replace('<meta name="robots" content="index, follow, max-image-preview:large">',
                                                                      '<meta name="robots" content="noindex">'))
    print('wrote', len(PAGES), 'pages')


if __name__ == '__main__':
    write()
