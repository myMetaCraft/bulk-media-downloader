"""Writes the website into site/ (run: python tools/make_site.py)."""
import os, json, html, datetime, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = os.path.join(ROOT, 'site')
DOMAIN = 'https://bulkmediadownloader.com'
# New filename so platforms that cached /og-image.png cannot reuse the old card art.
OG_IMAGE = f'{DOMAIN}/og-share.png'
TODAY = datetime.date.today().isoformat()
# Bump only when the privacy or terms text itself changes (not on every rebuild).
LEGAL_UPDATED = '2026-12-04'
NAME = 'Bulk Media Downloader'
# Change this one constant to point Google Analytics 4 at another property.
GA_MEASUREMENT_ID = 'G-F0VVLE71P2'
# Set True and re-run this script to show Adsterra banners again. Leave False to keep ads off.
ADS_ENABLED = False
# Hide the SoundCloud marketing page from Google and from internal links
# until AdSense is approved (copyright risk during review). The API still
# accepts SoundCloud URLs. To restore the page: set this to False, rerun
# python tools/make_site.py, and publish the updated site/ output.
HIDE_SOUNDCLOUD_UNTIL_ADSENSE = True
SOUNDCLOUD_LANDING_SLUG = '/soundcloud-downloader/'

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
.langs{display:flex;flex-wrap:wrap;gap:4px 2px;margin:0;padding:0 0 10px;list-style:none;font-size:13px;align-items:center}
.langs span{color:var(--muted);margin-right:6px}
.langs a{color:var(--muted);text-decoration:none;padding:4px 7px;border-radius:8px}
.langs a:hover{color:var(--ink)}
.langs a[aria-current="true"]{color:var(--ink);font-weight:650;background:#fff;border:1px solid var(--line)}
html[dir="rtl"] .top nav{margin-left:0;margin-right:auto}
html[dir="rtl"] .langs{flex-direction:row;direction:rtl}
html[dir="rtl"] .langs span{margin-right:0;margin-left:6px}
html[dir="rtl"]{text-align:right}
html[dir="rtl"] table.limits th,html[dir="rtl"] table.limits td{text-align:right}
html[dir="rtl"] ol.steps,html[dir="rtl"] .prose,html[dir="rtl"] .lead,html[dir="rtl"] .hero,html[dir="rtl"] .crumbs,html[dir="rtl"] footer,html[dir="rtl"] .end,html[dir="rtl"] .note,html[dir="rtl"] .small,html[dir="rtl"] .faq,html[dir="rtl"] caption{text-align:right}
html[dir="rtl"] .platforms,html[dir="rtl"] ul.related,html[dir="rtl"] footer nav{direction:rtl}
html[dir="rtl"] .tool input,html[dir="rtl"] .tool textarea,html[dir="rtl"] .tool select{text-align:right}
.link-icon{width:32px;height:32px;border-radius:8px}
@media(max-width:700px){.top{flex-wrap:wrap}.top nav{margin-left:0;width:100%;overflow-x:auto;flex-wrap:nowrap;gap:16px;font-size:14px;white-space:nowrap;padding-bottom:4px}}
h1,h2,h3{font-family:"Segoe UI Variable Display","Segoe UI",system-ui,-apple-system,sans-serif;line-height:1.15;letter-spacing:-.015em}
h1{font-size:clamp(32px,4.4vw,46px);margin:12px 0 8px;font-weight:750;max-width:18em}
h1 .m{background:linear-gradient(transparent 60%,var(--marker) 60% 92%,transparent 92%)}
.sub h1{font-size:clamp(30px,4vw,42px);margin:8px 0 8px}
h2{font-size:clamp(26px,3.4vw,34px);margin:64px 0 14px;font-weight:700}
h3{font-size:19px;margin:0 0 6px;font-weight:650}
p.lead{font-size:20px;color:var(--muted);max-width:36em;margin:0 0 26px}
.cta{display:flex;gap:16px;align-items:center;flex-wrap:wrap}
.btn{display:inline-block;background:var(--cobalt);color:#fff;text-decoration:none;font-weight:650;padding:15px 26px;border-radius:12px;font-size:18px}
.btn[hidden],button[hidden]{display:none !important}
.btn:hover{background:var(--cobalt-dark)}
.small{font-size:14px;color:var(--muted)}
.hero{padding:0 0 8px}
.hero .lead{font-size:18px;margin:0 0 14px;max-width:40em}
.prose h3{margin:22px 0 6px}
.related{display:flex;flex-wrap:wrap;gap:8px;margin:8px 0 0;padding:0;list-style:none}
.related a{display:inline-block;background:#fff;border:1px solid var(--line);border-radius:999px;padding:6px 12px;text-decoration:none;font-size:14px}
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
table.limits{width:100%;border-collapse:collapse;margin:18px 0 24px;background:var(--card);border:1px solid var(--line);border-radius:14px;overflow:hidden;font-size:15px}
table.limits th,table.limits td{padding:10px 14px;border-bottom:1px solid var(--line);text-align:left;vertical-align:top}
table.limits th{background:#f6f8fb;font-weight:650}
table.limits tr:last-child td,table.limits tr:last-child th{border-bottom:0}
table.limits caption{text-align:left;font-weight:650;margin:0 0 8px}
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
.crumbs ol{display:flex;flex-wrap:wrap;list-style:none;margin:0;padding:0}
.crumbs li:not(:last-child)::after{content:" / "}
.crumbs li span{color:var(--ink)}
.end{background:var(--ink);color:#fff;border-radius:20px;padding:34px;margin:70px 0 30px;display:flex;gap:20px;align-items:center;flex-wrap:wrap}
.end h2{margin:0;color:#fff;font-size:28px}
.end .btn{background:var(--marker);color:var(--ink);margin-left:auto}
footer{border-top:1px solid var(--line);padding:24px 0 40px;font-size:14px;color:var(--muted)}
footer nav{display:flex;gap:16px;flex-wrap:wrap;margin-bottom:10px;align-items:center}
footer a,footer .text-link{color:var(--muted)}
footer .text-link{background:none;border:0;padding:0;font:inherit;cursor:pointer;text-decoration:underline;text-underline-offset:3px}
footer .club{display:flex;justify-content:center;margin:16px 0 0}
footer .club a{line-height:0;text-decoration:none}
.consent{position:fixed;left:0;right:0;bottom:0;z-index:40;background:var(--card);border-top:1px solid var(--line);box-shadow:0 -6px 18px rgba(14,27,46,.08)}
.consent[hidden]{display:none}
.consent .bar{max-width:1080px;margin:0 auto;padding:12px 24px;display:flex;gap:12px;align-items:center;flex-wrap:wrap}
.consent p{margin:0;flex:1 1 220px;font-size:14.5px;line-height:1.45}
.consent .actions{display:flex;gap:8px;flex:1 1 220px}
.consent button{flex:1;min-height:44px;border-radius:10px;padding:10px 16px;font:650 15px/1 system-ui,sans-serif;cursor:pointer}
.consent .no{background:#fff;color:var(--ink);border:2px solid var(--ink)}
.consent .yes{background:var(--cobalt);color:#fff;border:2px solid var(--cobalt)}
body.consent-open{padding-bottom:8.5rem}
@media(max-width:600px){.consent .actions{flex-basis:100%}}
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
html.no-ads .ad-slot{display:none !important}
.ad-slot[hidden]{display:none !important}
"""

API = 'https://api.bulkmediadownloader.com'
# Railway stays as the fallback if the API hostname cannot be reached.
API_FALLBACK = 'https://bulk-media-downloader-production.up.railway.app'

STRINGS = {
    'en': {
        'nav_home': 'Home', 'nav_yt': 'YouTube', 'nav_ig': 'Instagram', 'nav_tt': 'TikTok', 'nav_fb': 'Facebook',
        'nav_reels': 'Instagram Reels', 'nav_photos': 'Instagram photos',
        'nav_tiktok': 'TikTok', 'nav_shorts': 'YouTube Shorts', 'nav_videos': 'YouTube videos',
        'nav_privacy': 'Privacy', 'nav_terms': 'Terms',
        'cookie_settings': 'Cookie settings',
        'consent_text': 'Cookies for analytics stay off until you press Accept. Reject leaves them off.',
        'consent_yes': 'Accept', 'consent_no': 'Reject',
        'end_h_tool': 'Paste the links. Get the files.', 'end_h_plain': 'Paste the links. Get the files.',
        'end_btn': 'Open the downloader',
        'footer_note': 'Download only what you created or have permission to use. Bulk Media Downloader is not affiliated with Instagram, Meta, TikTok, YouTube, X, Facebook, Pinterest or Reddit; their names are used only to say which links the site reads.',
        'ad_label': 'Advertisement', 'ad_title': 'Advertisement', 'continue_zip': 'Continue to ZIP',
        'links_label': 'Videos and photos from YouTube, Instagram, TikTok, Facebook, X, Pinterest, Reddit, Vimeo, Dailymotion and more',
        'links_ph': 'https://www.youtube.com/watch?v=...\nhttps://www.instagram.com/p/...\nhttps://www.pinterest.com/pin/...',
        'fmt_label': 'Format', 'q_label': 'Quality', 'fmt_auto': 'Auto (video or photos)', 'fmt_mp4': 'Video (MP4)', 'fmt_mp3': 'Audio (MP3)',
        'q1080': 'Up to 1080p', 'q720': 'Up to 720p', 'q480': 'Up to 480p', 'q360': 'Up to 360p',
        'yt_hd_note': 'YouTube is saved up to {n}p.',
        'hint': 'Start with one link. Add link makes another row, up to 33. Pasting several links into one field splits them into rows. Auto saves the video, the photos, or both.',
        'path_direct': 'your browser', 'path_link': 'direct link', 'path_tunnel': 'streamed', 'path_server': 'server', 'path_mixed': 'browser + server',
        'building': 'Building the ZIP in your browser…', 'zip_fail': 'The ZIP could not be built in the browser. Try again.',
        'kinds_empty': 'links. Add one below.', 'download': 'Download',
        'add_link': '+ Add link', 'paste_link': 'Paste', 'remove_link': 'Remove',
        'link_label': 'Link {n}', 'paste_label': 'Paste into link {n}', 'remove_label': 'Remove link {n}',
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
.link-rows{display:flex;flex-direction:column;gap:8px}
.link-row{display:flex;gap:8px;align-items:center}
.link-row input{flex:1;min-width:0;border:1px solid var(--line);border-radius:12px;padding:12px 14px;background:#f8fafc;font:16px/1.4 Consolas,"Cascadia Mono",ui-monospace,monospace;color:var(--ink)}
.link-row button{flex:0 0 auto;min-height:44px;border:1px solid var(--line);background:#fff;border-radius:10px;padding:10px 12px;font:600 14px/1 system-ui,sans-serif;cursor:pointer;color:var(--ink)}
#add-link{margin-top:8px;min-height:44px;border:1px dashed var(--line);background:#fff;border-radius:12px;padding:12px 14px;font:650 16px/1 system-ui,sans-serif;cursor:pointer;color:var(--cobalt)}
#add-link:disabled{color:var(--muted);cursor:not-allowed}
@media(max-width:600px){.link-row{flex-wrap:wrap}.link-row input{flex:1 1 100%}}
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
  <div class="cnt" aria-live="polite"><b id="n">0</b><span id="kinds">links. Add one below.</span></div>
  <p id="links-label" class="small" data-i18n="links_label" style="margin:0 0 6px">Links from YouTube, Instagram, TikTok, X, Facebook and more</p>
  <div id="link-rows" role="group" aria-labelledby="links-label"></div>
  <button type="button" id="add-link" data-i18n="add_link">+ Add link</button>
  <div class="row">
    <select id="format" data-i18n-label="fmt_label" aria-label="Format"><option value="auto" data-i18n="fmt_auto">Auto (video or photos)</option><option value="mp4" data-i18n="fmt_mp4">Video (MP4)</option><option value="mp3" data-i18n="fmt_mp3">Audio (MP3)</option></select>
    <select id="quality" data-i18n-label="q_label" aria-label="Quality"><option value="720" data-i18n="q720">Up to 720p</option><option value="480" data-i18n="q480">Up to 480p</option><option value="360" data-i18n="q360">Up to 360p</option></select>
    <button class="go" id="go" type="button" disabled data-i18n="download">Download</button>
  </div>
  <p class="hint" id="yt-cap">YouTube is saved up to 720p.</p>
  <div id="turnstile" hidden></div>
  <div class="err" id="err" role="alert"></div>
  <div class="hint" data-i18n="hint">Up to 33 links at once. Auto saves the video, the photos, or both. When a site allows it, the file downloads in your browser; otherwise the server streams or prepares it.</div>
  <div class="res" id="res" hidden></div>
</div>
""" + ("""
<div class="ads-below">
  <div class="ad-slot" data-ad="banner-leader" hidden></div>
  <div class="ad-slot" data-ad="banner-rect" hidden></div>
</div>""" if ADS_ENABLED else "")

TOOL_JS = r"""<script>
(function () {
  var DEFAULT_API = '__API__', FALLBACK = '__API2__';
  var params = new URLSearchParams(location.search);
  var override = params.get('api') || '';
  var base = String(override || window.BMD_API || DEFAULT_API).replace(/\/$/, '');
  var canFallback = !override;
  var MAX = 33, turnstileKey = null, pendingZip = null;
  var $ = function (id) { return document.getElementById(id); };
  var job = null, timer = null;
  function t(k) { return (window.bmdT && window.bmdT(k)) || k; }
  function plural(n) { return n === 1 ? t('one_link') : t('many_links'); }
  function pname(p) { return t('name_' + p) || t('name_other'); }
  function once(url, path, opt) {
    return fetch(url + path, opt).then(function (r) {
      return r.json().catch(function () { return {}; }).then(function (j) {
        if (!r.ok) {
          var err = new Error(j.error || t('server_down'));
          err.turnstile = !!j.turnstile_required;
          err.status = r.status;
          throw err;
        }
        return j;
      });
    });
  }
  function call(path, opt) {
    opt = opt || {};
    opt.credentials = 'include';
    opt.headers = opt.headers || {};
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
  function urlsIn(text) {
    var re = /https?:\/\/[^\s<>"'`]+/gi, out = [], m;
    while ((m = re.exec(text || ''))) out.push(m[0].replace(/[.,;:!?)\]}>]+$/, ''));
    return out;
  }
  function fieldText() {
    return [].map.call(document.querySelectorAll('#link-rows input.link'), function (el) { return el.value; }).join('\n');
  }
  function links() {
    var seen = {}, out = [];
    urlsIn(fieldText()).forEach(function (u) { var k = u.split('#')[0]; if (!seen[k]) { seen[k] = 1; out.push(u); } });
    return out;
  }
  function rowCount() { return document.querySelectorAll('#link-rows .link-row').length; }
  function renumber() {
    [].forEach.call(document.querySelectorAll('#link-rows .link-row'), function (row, i) {
      var n = String(i + 1);
      var input = row.querySelector('input');
      input.id = 'link-' + n;
      input.setAttribute('aria-label', (t('link_label') || 'Link {n}').replace('{n}', n));
      row.querySelector('.paste').setAttribute('aria-label', (t('paste_label') || 'Paste into link {n}').replace('{n}', n));
      row.querySelector('.remove').setAttribute('aria-label', (t('remove_label') || 'Remove link {n}').replace('{n}', n));
    });
  }
  function syncAdd() {
    var btn = $('add-link');
    if (btn) btn.disabled = rowCount() >= MAX;
  }
  function addRow(value, focus) {
    if (rowCount() >= MAX) { syncAdd(); return null; }
    var row = document.createElement('div');
    row.className = 'link-row';
    var input = document.createElement('input');
    input.type = 'text';
    input.className = 'link';
    input.inputMode = 'url';
    input.autocomplete = 'off';
    input.autocapitalize = 'off';
    input.spellcheck = false;
    input.placeholder = 'https://';
    input.value = value || '';
    var paste = document.createElement('button');
    paste.type = 'button';
    paste.className = 'paste';
    paste.textContent = t('paste_link') || 'Paste';
    var remove = document.createElement('button');
    remove.type = 'button';
    remove.className = 'remove';
    remove.textContent = t('remove_link') || 'Remove';
    row.append(input, paste, remove);
    $('link-rows').appendChild(row);
    input.addEventListener('input', function () { maybeSplit(input); count(); });
    input.addEventListener('paste', function (e) {
      var text = (e.clipboardData && e.clipboardData.getData('text')) || '';
      if (fillFrom(input, urlsIn(text))) e.preventDefault();
    });
    paste.addEventListener('click', function () {
      var clip = navigator.clipboard && navigator.clipboard.readText ? navigator.clipboard.readText() : null;
      if (!clip) { input.focus(); return; }
      clip.then(function (text) {
        var found = urlsIn(text);
        if (!fillFrom(input, found)) input.value = text.trim();
        count();
      }).catch(function () { input.focus(); });
    });
    remove.addEventListener('click', function () {
      if (rowCount() <= 1) { input.value = ''; count(); input.focus(); return; }
      row.remove();
      renumber();
      syncAdd();
      count();
    });
    renumber();
    syncAdd();
    if (focus) input.focus();
    return input;
  }
  function fillFrom(input, found) {
    if (!found || found.length < 2) return false;
    input.value = found[0];
    found.slice(1).forEach(function (u) { addRow(u, false); });
    count();
    return true;
  }
  function maybeSplit(input) {
    fillFrom(input, urlsIn(input.value));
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
    var parts = [], central = [], offset = 0, enc = new TextEncoder(), utf8 = 0x0800;
    files.forEach(function (file) {
      var name = enc.encode(file.name), crc = crc32(file.data), local = [
        le(0x04034b50, 4), le(20, 2), le(utf8, 2), le(0, 2), le(0, 2), le(0, 2),
        le(crc, 4), le(file.data.length, 4), le(file.data.length, 4), le(name.length, 2), le(0, 2), name
      ];
      var localSize = local.reduce(function (sum, part) { return sum + part.length; }, 0);
      parts.push.apply(parts, local); parts.push(file.data);
      central.push(le(0x02014b50, 4), le(20, 2), le(20, 2), le(utf8, 2), le(0, 2), le(0, 2), le(0, 2),
        le(crc, 4), le(file.data.length, 4), le(file.data.length, 4), le(name.length, 2), le(0, 2), le(0, 2),
        le(0, 2), le(0, 2), le(0, 4), le(offset, 4), name);
      offset += localSize + file.data.length;
    });
    var cdSize = central.reduce(function (sum, part) { return sum + part.length; }, 0);
    parts.push.apply(parts, central);
    parts.push(le(0x06054b50, 4), le(0, 2), le(0, 2), le(files.length, 2), le(files.length, 2), le(cdSize, 4), le(offset, 4), le(0, 2));
    return new Blob(parts, {type: 'application/zip'});
  }
  function zipName(name) {
    var clean = String(name || 'file').replace(/[\\/:*?"<>|\u0000-\u001f]/g, '_').replace(/^\.+/, '_');
    if (!clean || clean === '.' || clean === '..') clean = 'file';
    return clean.slice(0, 180);
  }
  function uniqueName(name, used) {
    name = zipName(name);
    var next = name, k = 2;
    while (used[next]) { var dot = name.lastIndexOf('.'); next = (dot > 0 ? name.slice(0, dot) + ' (' + k + ')' + name.slice(dot) : name + ' (' + k + ')'); k++; }
    used[next] = 1;
    return next;
  }
  function looksLikeUrl(s) { return /^https?:\/\//i.test(String(s || '').trim()); }
  function fileLabel(name, url) {
    var n = String(name || '').trim();
    if (n && !looksLikeUrl(n)) return n;
    try {
      var path = decodeURIComponent((new URL(url || n, location.href)).pathname.split('/').pop() || '');
      if (path && !looksLikeUrl(path)) return path.slice(0, 80);
    } catch (e) {}
    return 'Download';
  }
  function itemTitle(item) {
    var title = String(item.title || '').trim();
    if (title && !looksLikeUrl(title)) return title;
    if (item.links && item.links[0]) {
      var n = fileLabel(item.links[0].name, item.links[0].url);
      if (n && n !== 'Download') return n;
    }
    try {
      var u = new URL(item.url, location.href);
      var parts = u.pathname.split('/').filter(Boolean);
      var last = decodeURIComponent(parts[parts.length - 1] || '').replace(/[_-]+/g, ' ');
      if (last && !/^https?:/i.test(last)) return last.slice(0, 140);
      return u.hostname.replace(/^www\./, '');
    } catch (e) { return item.url || ''; }
  }
  function pathText(kind) { return t('path_' + kind) || ''; }
  function zipFetchUrl(item, link, index) {
    if ((link.delivery || item.delivery) === 'link') {
      return full('/tunnel/' + job.id + '/' + item.n + '/' + index);
    }
    return full(link.url);
  }
  function fetchBytes(url) {
    return fetch(url, {mode: 'cors'}).then(function (r) {
      if (!r.ok) throw new Error('http ' + r.status);
      return r.blob();
    });
  }
  function dataSize(d) { return d ? (typeof d.size === 'number' ? d.size : (d.length || 0)) : 0; }
  function zipProgress(done, total, bytes) {
    var mb = (bytes / 1048576).toFixed(1).replace(/\.0$/, '');
    $('err').textContent = t('building') + ' ' + done + '/' + total + ' · ' + mb + ' MB';
  }
  function runPool(tasks, limit) {
    var i = 0, active = 0;
    return new Promise(function (resolve) {
      function next() {
        if (i >= tasks.length && active === 0) { resolve(); return; }
        while (active < limit && i < tasks.length) {
          active++;
          Promise.resolve().then(tasks[i++]).then(function () { active--; next(); }, function () { active--; next(); });
        }
      }
      next();
    });
  }
  function buildClientZip() {
    $('err').textContent = t('building');
    var used = {}, files = [], failures = [], tasks = [];
    job.items.forEach(function (item) {
      if (!item.links || !item.links.length) {
        if (item.error) failures.push(item.url + '\n  ' + item.error);
        return;
      }
      item.links.forEach(function (link, index) {
        tasks.push(function () {
          var url = zipFetchUrl(item, link, index);
          return fetchBytes(url).catch(function () {
            if ((link.delivery || item.delivery) === 'direct') {
              return call('/api/jobs/' + job.id + '/fallback', {method: 'POST', headers: {'Content-Type': 'application/json'}, body: JSON.stringify({n: item.n, i: index})})
                .then(function (updated) {
                  job = updated;
                  var again = job.items[item.n].links[index];
                  item.delivery = job.items[item.n].delivery;
                  return fetchBytes(full(again.url));
                });
            }
            throw new Error('pack');
          }).then(function (data) {
            files.push({name: uniqueName(link.name || 'file', used), data: data});
            zipProgress(files.length, tasks.length, files.reduce(function (sum, f) { return sum + dataSize(f.data); }, 0));
          }).catch(function () {
            failures.push((item.url || '') + '\n  ' + (link.name || url));
            zipProgress(files.length + failures.length, tasks.length, files.reduce(function (sum, f) { return sum + dataSize(f.data); }, 0));
          });
        });
      });
    });
    zipProgress(0, tasks.length, 0);
    runPool(tasks, 4).then(function () {
      if (!files.length) { $('err').textContent = t('nothing'); ping('zip_empty', 0, failures.length, 0); return; }
      if (failures.length) files.push({name: 'failures.txt', data: new TextEncoder().encode('Bulk Media Downloader\nThese links could not be packed into the ZIP.\n\n' + failures.join('\n\n') + '\n')});
      zipInBackground(files).then(function (blob) {
        var a = document.createElement('a');
        a.href = URL.createObjectURL(blob);
        a.download = 'Bulk Media Downloader.zip';
        document.body.appendChild(a); a.click(); a.remove();
        ping('zip', files.length - (failures.length ? 1 : 0), failures.length, blob.size || 0);
        $('err').textContent = '';
        renderJob();
      }).catch(function (e) { $('err').textContent = e.message || t('zip_fail'); });
    }).catch(function (e) { $('err').textContent = e.message || t('zip_fail'); });
  }
  /* Build the ZIP on a background thread (zip-worker.js) so the page can still react to taps.
     Falls back to building it on this thread if workers are not available or the worker fails. */
  function zipInBackground(files) {
    return new Promise(function (resolve) {
      var worker = null, url = null, settled = false;
      function fallback() {
        if (settled) return;
        settled = true;
        if (worker) { try { worker.terminate(); } catch (e) {} }
        setTimeout(function () {
          Promise.all(files.map(function (file) {
            if (file.data instanceof Blob) return file.data.arrayBuffer().then(function (buf) { return {name: file.name, data: new Uint8Array(buf)}; });
            return Promise.resolve(file);
          })).then(function (ready) { resolve(zipStore(ready)); }, function (e) { resolve(Promise.reject(e)); });
        }, 0);
      }
      if (typeof Worker !== 'function') { fallback(); return; }
      try {
        url = new URL('/zip-worker.js', location.href).href;
        worker = new Worker(url);
      } catch (e) { fallback(); return; }
      worker.onmessage = function (e) {
        if (settled) return;
        if (e.data && e.data.blob) {
          settled = true;
          worker.terminate();
          resolve(e.data.blob);
        } else {
          fallback();
        }
      };
      worker.onerror = function (e) { if (e && e.preventDefault) e.preventDefault(); fallback(); };
      try {
        worker.postMessage({files: files.map(function (file) { return {name: file.name, data: file.data}; })});
      } catch (e) { fallback(); }
    });
  }
  function renderJob() {
    var box = $('res'); box.hidden = false; box.replaceChildren();
    var ok = job.items.filter(function (i) { return normState(i.state) === 'done' && i.links && i.links.length; }).length;
    var fileCount = job.items.reduce(function (sum, i) { return sum + ((i.links && i.links.length) || 0); }, 0);
    if (job.done && (job.client_zip || job.zip)) {
      var z = el('div', 'zip'), b = el('button', '', t('zip_btn'));
      b.type = 'button';
      b.onclick = function () { buildClientZip(); };
      z.append(b);
      z.append(el('span', '', ok + ' ' + t('of') + ' ' + job.items.length + ' ' + t('downloaded_hour')));
      box.append(z);
    } else if (job.done && !fileCount) {
      box.append(el('div', 'e', job.zip_error || t('nothing')));
    } else if (!job.done) {
      var msg = (job.phase === 'packing' ? t('packing') : t('keep_open'));
      box.append(el('div', 'small', ok + ' ' + t('of') + ' ' + job.items.length + ' ' + t('done_word') + '. ' + msg));
    }
    if (job.notice) box.append(el('div', 'small', job.notice));
    job.items.forEach(function (i) {
      var st = normState(i.state);
      var row = el('div', 'it'), what = el('div');
      row.append(el('span', 'src', pname(i.platform)));
      what.append(el('div', 't', itemTitle(i)));
      if (st === 'downloading' || st === 'extracting') { var bar = el('div', 'bar'), fill = el('i'); fill.style.width = Math.max(4, i.percent || 8) + '%'; bar.append(fill); what.append(bar); }
      if (i.error) what.append(el('div', 'e', i.error));
      if (i.note) what.append(el('div', 'small', i.note));
      if (i.links && i.links.length) {
        var files = el('div', 'files');
        i.links.forEach(function (link) {
          var a = document.createElement('a');
          a.href = full(link.url);
          a.textContent = fileLabel(link.name, link.url);
          if ((link.delivery || i.delivery) === 'link') {
            a.setAttribute('download', zipName(link.name || 'download'));
            a.rel = 'noopener';
          }
          a.addEventListener('click', function () { ping('file', 1, 0, 0); });
          files.appendChild(a);
        });
        what.append(files);
      }
      row.append(what);
      var label = st === 'downloading' && i.percent ? (i.percent + '%') : (t('state_' + st) || st);
      if (st === 'done' && i.delivery) label += ' · ' + pathText(i.delivery);
      row.append(el('span', 'st ' + st, label));
      box.append(row);
    });
  }
  var jobQuality = '720';
  var reported = {};
  function limitKind(message) {
    var m = String(message || '').toLowerCase();
    if (/longer than|too long|duration/.test(m)) return 'duration';
    if (/larger than|size limit|too (big|large)|\bmb\b/.test(m)) return 'size';
    if (/taller|height|above \d+p|\b720p\b|\b1080p\b/.test(m) && /free|cap|stop|limit/.test(m)) return 'height';
    return '';
  }
  function errorType(message) {
    var m = String(message || '').toLowerCase();
    if (/private|login|logged|sign in/.test(m)) return 'private';
    if (/rate|limiting|too many/.test(m)) return 'rate';
    if (/not supported|unsupported/.test(m)) return 'unsupported';
    if (/unavailable|not available|restricted|blocked/.test(m)) return 'unavailable';
    if (/connection|network|timed out/.test(m)) return 'network';
    return 'other';
  }
  function trackItems(j) {
    if (!j || !j.items || !window.bmdTrack) return;
    j.items.forEach(function (item) {
      var st = normState(item.state);
      if (st !== 'done' && st !== 'error') return;
      var key = String(item.n) + ':' + st;
      if (reported[key]) return;
      reported[key] = 1;
      var platform = item.platform || platformOf(item.url || '');
      if (st === 'done') {
        window.bmdTrack('download_success', {platform: platform, quality: jobQuality});
        return;
      }
      var kind = limitKind(item.error);
      if (kind) window.bmdTrack('limit_hit', {platform: platform, limit_type: kind});
      else window.bmdTrack('download_error', {platform: platform, error_type: errorType(item.error)});
    });
  }
  var pollFails = 0, pollWaiting = false;
  function tt(k, en) { var v = t(k); return v === k ? en : v; }
  function pollLater(ms) {
    clearTimeout(timer);
    if (document.hidden) { pollWaiting = true; return; }
    timer = setTimeout(poll, ms);
  }
  document.addEventListener('visibilitychange', function () {
    if (!document.hidden && pollWaiting && job && !job.done) { pollWaiting = false; clearTimeout(timer); poll(); }
  });
  function ping(result, ok, failed, bytes) {
    try {
      call('/api/jobs/' + job.id + '/client', {method: 'POST', headers: {'Content-Type': 'application/json'},
        body: JSON.stringify({result: result, ok: ok, failed: failed, bytes: bytes || 0}), keepalive: true}).catch(function () {});
    } catch (e) {}
  }
  function poll() {
    call('/api/jobs/' + job.id).then(function (j) { pollFails = 0; job = j; trackItems(j); renderJob(); count(); if (!j.done) pollLater(1500); })
      .catch(function (e) {
        if (e && (e.status === 404 || /expired/i.test(e.message || ''))) {
          $('err').textContent = tt('expired', 'This download has expired. Paste your links again to start a new one.');
          return;
        }
        pollFails++;
        if (pollFails > 8) { $('err').textContent = tt('poll_gave_up', 'Lost the connection to the server. Reload the page to check again.'); return; }
        $('err').textContent = e.message;
        pollLater(Math.min(4000 * Math.pow(2, pollFails - 1), 30000));
      });
  }
  var turnstileShown = false;
  function token() {
    if (!turnstileShown || !turnstileKey || !window.turnstile) return '';
    try { return turnstile.getResponse() || ''; } catch (e) { return ''; }
  }
  function showTurnstile() {
    if (!turnstileKey) return;
    turnstileShown = true;
    var box = $('turnstile');
    if (!box || box.childNodes.length) { if (box) box.hidden = false; return; }
    var s = document.createElement('script');
    s.src = 'https://challenges.cloudflare.com/turnstile/v0/api.js';
    s.async = true; s.defer = true;
    document.head.appendChild(s);
    var w = document.createElement('div');
    w.className = 'cf-turnstile';
    w.setAttribute('data-sitekey', turnstileKey);
    w.setAttribute('data-action', 'download');
    box.hidden = false;
    box.appendChild(w);
  }
  $('format').addEventListener('change', syncFormat);
  $('add-link').onclick = function () {
    if (rowCount() >= MAX) return;
    addRow('', true);
    count();
  };
  function visitorId() {
    try {
      var key = 'bmd_vid';
      var id = localStorage.getItem(key) || '';
      if (!/^[0-9a-f]{32}$/.test(id)) {
        var bytes = new Uint8Array(16);
        crypto.getRandomValues(bytes);
        id = Array.from(bytes, function (b) { return ('0' + b.toString(16)).slice(-2); }).join('');
        localStorage.setItem(key, id);
      }
      return id;
    } catch (e) { return ''; }
  }
  $('go').onclick = function () {
    $('err').textContent = ''; clearTimeout(timer);
    if (turnstileShown && !token()) { $('err').textContent = t('turnstile_wait'); return; }
    $('go').disabled = true;
    jobQuality = $('format').value === 'mp3' ? 'audio' : String($('quality').value || '720');
    var submitted = links().slice(0, MAX);
    var body = {text: fieldText(), format: $('format').value, quality: $('quality').value, turnstile: token(), vid: visitorId()};
    call('/api/jobs', {method: 'POST', headers: {'Content-Type': 'application/json'}, body: JSON.stringify(body)})
      .then(function (j) {
        reported = {};
        if (window.bmdTrack) submitted.forEach(function (u) { window.bmdTrack('link_submitted', {platform: platformOf(u)}); });
        job = {id: j.id, done: false, phase: j.phase || 'running', notice: j.notice || '', items: (j.items && j.items.length) ? j.items : submitted.map(function (u, n) { return {n: n, url: u, platform: platformOf(u), state: 'queued', percent: 0, title: '', error: '', links: []}; })};
        if (window.turnstile && turnstileKey) { try { turnstile.reset(); } catch (e) {} }
        renderJob(); poll();
      })
      .catch(function (e) {
        if (e.turnstile) showTurnstile();
        $('err').textContent = e.message; job = null; count();
      });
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
    if (cfg.turnstile_site_key) turnstileKey = cfg.turnstile_site_key;
    if ($('yt-cap')) {
      var cap = cfg.youtube_free_max_height || 720;
      $('yt-cap').textContent = (t('yt_hd_note') || 'YouTube is saved up to {n}p.').replace('{n}', cap);
    }
    if (window.bmdApplyAdTier) window.bmdApplyAdTier(cfg.tier);
    if (cfg.max_duration_seconds) window.BMD_MAX_DURATION = cfg.max_duration_seconds;
    syncAdd();
    count();
  }).catch(function () {});
  addRow('', false);
  syncFormat();
  count();
})();
</script>""".replace('__API__', API).replace('__API2__', API_FALLBACK)

PAGES = {}



LIMITS_TABLE = """
<table class="limits">
  <caption>Limits on this site</caption>
  <thead><tr><th>Limit</th><th>This site</th></tr></thead>
  <tbody>
    <tr><th scope="row">Links in one batch</th><td>33</td></tr>
    <tr><th scope="row">Links per hour</th><td>About 120 from one address</td></tr>
    <tr><th scope="row">Size of one batch</th><td>About 1 GB</td></tr>
    <tr><th scope="row">Video quality</th><td>720p (720×1280 for a vertical Short; the cap is the shorter side)</td></tr>
    <tr><th scope="row">Video length</th><td>Up to 60 minutes (360p over 10 minutes)</td></tr>
    <tr><th scope="row">Ads</th><td>Currently off</td></tr>
    <tr><th scope="row">Private posts, Stories, Highlights</th><td>Not supported (the site does not log in)</td></tr>
  </tbody>
</table>
"""


def page(slug, title, description, h1, body, faq=None, crumb=None, tool=False, howto=None, canonical=None,
         robots=None, lang='en', alternates=None, prefix='', english_slug=None):
    PAGES[slug] = dict(title=title, description=description, h1=h1, body=body, faq=faq or [], crumb=crumb, tool=tool,
                       howto=howto, canonical=canonical, robots=robots, lang=lang or 'en',
                       alternates=alternates or {}, prefix=prefix or '',
                       english_slug=english_slug or slug)


def esc(s):
    return html.escape(s, quote=True)


NAV = [('/youtube-downloader/', 'nav_yt', 'YouTube'),
       ('/instagram-downloader/', 'nav_ig', 'Instagram'),
       ('/tiktok-downloader/', 'nav_tt', 'TikTok'),
       ('/facebook-downloader/', 'nav_fb', 'Facebook')]


def cta(text='Open the downloader'):
    return f'<div class="cta"><a class="btn" href="/" id="download">{text}</a></div>'


def ad_slot(name):
    """Empty banner. Drop an Adsterra or PropellerAds script inside the comment's element later."""
    return f'''<div class="ad-slot" data-ad="{name}">
<!-- AD:{name}
     Paste an Adsterra or PropellerAds script tag inside this element, in place of the placeholder.
     Google AdSense usually disallows sites that download YouTube videos, so do not use it here.
-->
<div class="ad-placeholder" data-i18n="ad_label">Advertisement</div>
</div>'''


def faq_html(faq, heading='Frequently asked questions', anchor='faq'):
    if not faq:
        return ''
    items = ''.join(f'<h3>{esc(q)}</h3><p>{a}</p>' for q, a in faq)
    return f'<h2 id="{anchor}">{esc(heading)}</h2><div class="prose">{items}</div>'


def i18n_script(lang='en'):
    merged = dict(STRINGS['en'])
    if lang in STRINGS:
        merged.update(STRINGS[lang])
    blob = json.dumps(merged, ensure_ascii=False, separators=(',', ':'))
    lang_js = json.dumps(lang)
    return f'''<script>
(function () {{
  var STR = {blob};
  window.bmdT = function (k) {{ return STR[k] || ''; }};
  function apply() {{
    document.documentElement.lang = {lang_js};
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


def consent_head():
    """Consent defaults only. The GA library loads after Accept (see consent_banner)."""
    return """<script>
window.dataLayer = window.dataLayer || [];
function gtag(){dataLayer.push(arguments);}
gtag('consent', 'default', {
  analytics_storage: 'denied',
  ad_storage: 'denied',
  ad_user_data: 'denied',
  ad_personalization: 'denied',
  wait_for_update: 500
});
</script>"""


def consent_banner():
    gid = GA_MEASUREMENT_ID
    return f"""<div id="consent" class="consent" hidden>
  <div class="bar">
    <p data-i18n="consent_text">Cookies for analytics stay off until you press Accept. Reject leaves them off.</p>
    <div class="actions">
      <button type="button" class="no" id="consent-no" data-i18n="consent_no">Reject</button>
      <button type="button" class="yes" id="consent-yes" data-i18n="consent_yes">Accept</button>
    </div>
  </div>
</div>
<script>
(function () {{
  var KEY = 'bmd-consent';
  var GID = {json.dumps(gid)};
  var bar = document.getElementById('consent');
  function read() {{ try {{ return localStorage.getItem(KEY) || ''; }} catch (e) {{ return ''; }} }}
  function save(value) {{ try {{ localStorage.setItem(KEY, value); }} catch (e) {{}} }}
  function loadGa() {{
    if (window.__bmdGaLoaded) return;
    window.__bmdGaLoaded = true;
    /* Load Google Analytics after the page has loaded and the browser is idle,
       so its start-up does not delay an early tap or key press. */
    var later = function () {{
      if (typeof window.requestIdleCallback === 'function') window.requestIdleCallback(insertGa, {{timeout: 3000}});
      else insertGa();
    }};
    if (document.readyState === 'complete') setTimeout(later, 1000);
    else window.addEventListener('load', function () {{ setTimeout(later, 1000); }});
  }}
  function insertGa() {{
    var s = document.createElement('script');
    s.async = true;
    s.src = 'https://www.googletagmanager.com/gtag/js?id=' + GID;
    s.onload = function () {{
      gtag('js', new Date());
      gtag('config', GID);
    }};
    document.head.appendChild(s);
  }}
  function apply(granted) {{
    var state = granted ? 'granted' : 'denied';
    gtag('consent', 'update', {{
      analytics_storage: state,
      ad_storage: state,
      ad_user_data: state,
      ad_personalization: state
    }});
    save(state);
    if (granted) loadGa();
    if (bar) bar.hidden = true;
    document.body.classList.remove('consent-open');
  }}
  function openBar() {{
    if (!bar) return;
    bar.hidden = false;
    document.body.classList.add('consent-open');
  }}
  if (read() === 'granted') loadGa();
  else if (!read()) openBar();
  var yes = document.getElementById('consent-yes');
  var no = document.getElementById('consent-no');
  if (yes) yes.addEventListener('click', function () {{ apply(true); }});
  if (no) no.addEventListener('click', function () {{ apply(false); }});
  var settings = document.getElementById('cookie-settings');
  if (settings) settings.addEventListener('click', openBar);
}})();
window.bmdTrack = function (name, params) {{
  if (typeof gtag !== 'function') return;
  var allowed = {{platform: 1, quality: 1, error_type: 1, limit_type: 1, value: 1, currency: 1, transaction_id: 1}};
  var clean = {{}};
  params = params || {{}};
  Object.keys(allowed).forEach(function (key) {{
    if (params[key] == null || params[key] === '') return;
    var value = params[key];
    if (typeof value === 'string' && (value.indexOf('http') >= 0 || value.indexOf('@') >= 0 || value.indexOf('://') >= 0)) return;
    clean[key] = value;
  }});
  gtag('event', name, clean);
}};
</script>"""



LOCALE_META = {
    'en': {'name': 'English', 'og': 'en_US', 'dir': 'ltr'},
    'es': {'name': 'Español', 'og': 'es_ES', 'dir': 'ltr'},
    'pt': {'name': 'Português', 'og': 'pt_BR', 'dir': 'ltr'},
    'id': {'name': 'Bahasa Indonesia', 'og': 'id_ID', 'dir': 'ltr'},
    'fr': {'name': 'Français', 'og': 'fr_FR', 'dir': 'ltr'},
    'de': {'name': 'Deutsch', 'og': 'de_DE', 'dir': 'ltr'},
    'it': {'name': 'Italiano', 'og': 'it_IT', 'dir': 'ltr'},
    'tr': {'name': 'Türkçe', 'og': 'tr_TR', 'dir': 'ltr'},
    'ru': {'name': 'Русский', 'og': 'ru_RU', 'dir': 'ltr'},
    'hi': {'name': 'हिन्दी', 'og': 'hi_IN', 'dir': 'ltr'},
    'vi': {'name': 'Tiếng Việt', 'og': 'vi_VN', 'dir': 'ltr'},
    'ar': {'name': 'العربية', 'og': 'ar_001', 'dir': 'rtl'},
    'ja': {'name': '日本語', 'og': 'ja_JP', 'dir': 'ltr'},
    'ko': {'name': '한국어', 'og': 'ko_KR', 'dir': 'ltr'},
    'pl': {'name': 'Polski', 'og': 'pl_PL', 'dir': 'ltr'},
    'nl': {'name': 'Nederlands', 'og': 'nl_NL', 'dir': 'ltr'},
}


def locale_url(lang, english_slug):
    if not lang or lang == 'en':
        return english_slug
    return f'/{lang}/' if english_slug == '/' else f'/{lang}{english_slug}'


def language_switcher(current_lang, english_slug, alternates):
    items = []
    codes = []
    # en-only (plus x-default) means no translations yet: list shipped languages
    # and send each missing one to its locale home so legal pages do not 404.
    has_translations = any(c in LOCALE_META and c != 'en' for c in (alternates or {}))
    if has_translations:
        codes = [c for c in LOCALE_META if c in alternates]
        if 'en' not in codes:
            codes = ['en'] + codes
    else:
        codes = list(LOCALE_META)
    for code in codes:
        meta = LOCALE_META[code]
        href = (alternates or {}).get(code) or (DOMAIN + locale_url(code, english_slug if code == 'en' or code in (alternates or {}) else '/'))
        if href.startswith(DOMAIN):
            path = href[len(DOMAIN):] or '/'
        else:
            path = href
        current = ' aria-current="true"' if code == current_lang else ''
        items.append(f'<li><a href="{esc(path)}" hreflang="{code}" lang="{code}"{current}>{esc(meta["name"])}</a></li>')
    return '<ul class="langs" aria-label="Language"><span>Language</span>' + ''.join(items) + '</ul>'


# The paste box always mentions the YouTube quality cap. That sentence is useful on
# YouTube pages and on mixed pages. On a page about one other network it is noise.
_YT_NOTE = '<p class="hint" id="yt-cap">YouTube is saved up to 720p.</p>'
_KEEP_YT_NOTE = {
    '/', '/mp3-downloader/', '/faq/', '/limits/', '/troubleshooting/',
    '/supported-sites/', '/bulk-download-guide/', '/compare-downloaders/',
    '/privacy/', '/terms/', '/video-link-downloader/', '/mp4-downloader/',
}


def _show_youtube_note(slug, lang):
    if lang != 'en':
        return True
    if slug in _KEEP_YT_NOTE or 'youtube' in slug:
        return True
    return False


def render(slug, p):
    url = DOMAIN + slug
    canon = p.get('canonical') or url
    lang = p.get('lang') or 'en'
    meta = LOCALE_META.get(lang) or LOCALE_META['en']
    prefix = p.get('prefix') or ('' if lang == 'en' else f'/{lang}')
    home = f'{prefix}/' if prefix else '/'
    english_slug = p.get('english_slug') or slug
    alternates = dict(p.get('alternates') or {})
    if 'en' not in alternates:
        alternates['en'] = DOMAIN + (english_slug if english_slug.startswith('/') else '/' + english_slug)
    if 'x-default' not in alternates:
        alternates['x-default'] = alternates['en']
    robots = p.get('robots') or 'index, follow, max-image-preview:large'
    import re
    graph = [
        {'@type': 'Organization', '@id': DOMAIN + '/#organization', 'name': NAME, 'url': DOMAIN + '/',
         'logo': {'@type': 'ImageObject', 'url': DOMAIN + '/icon-512.png'}},
        {'@type': 'WebSite', '@id': DOMAIN + '/#website', 'name': NAME, 'url': DOMAIN + '/', 'inLanguage': lang,
         'publisher': {'@id': DOMAIN + '/#organization'}},
        {'@type': 'WebPage', '@id': url + '#webpage', 'url': url, 'name': p['title'], 'description': p['description'],
         'inLanguage': lang, 'isPartOf': {'@id': DOMAIN + '/#website'}},
    ]
    if p.get('tool'):
        graph.append({'@type': 'WebApplication', '@id': DOMAIN + '/#webapp', 'name': NAME, 'url': DOMAIN + '/',
                      'applicationCategory': 'MultimediaApplication', 'operatingSystem': 'Any',
                      'browserRequirements': 'Requires JavaScript. Works in a phone or computer browser.',
                      'offers': [
                          {'@type': 'Offer', 'name': 'Free', 'price': '0', 'priceCurrency': 'USD',
                           'description': 'Up to 33 links at once, video up to 720p (360p over 10 minutes), up to 60 minutes.'},
                      ],
                      'description': 'Paste public links and download the videos and photos as one ZIP.'})
    steps = p.get('howto') or ([
        ('Copy the links', 'On the site the video is on, use Share and Copy link.'),
        ('Add each link', 'Press Add link for each address, or paste several links into one field and they split into rows.'),
        ('Download one ZIP', 'Choose Auto, MP4, or MP3. Your browser saves the ZIP.'),
    ] if p.get('tool') and lang == 'en' else None)
    if steps:
        graph.append({'@type': 'HowTo', 'name': re.sub('<[^>]+>', '', p['h1'] or p['title']),
                      'totalTime': 'PT2M', 'tool': {'@type': 'HowToTool', 'name': NAME},
                      'step': [{'@type': 'HowToStep', 'position': i, 'name': name, 'text': text}
                               for i, (name, text) in enumerate(steps, 1)]})
    if p['faq']:
        graph.append({'@type': 'FAQPage', 'mainEntity': [
            {'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': re.sub('<[^>]+>', '', a)}}
            for q, a in p['faq']]})
    crumb_name = (p.get('crumb') or '').strip() or (p.get('h1') or p.get('title') or '').strip()
    if p['crumb'] and crumb_name:
        def list_item(position, name, item_url):
            # Google's BreadcrumbList docs want a text name plus a URL string
            # on every ListItem. A nested WebPage object can make Search Console
            # report a missing name.
            name = (name or '').strip() or NAME
            return {'@type': 'ListItem', 'position': position, 'name': name, 'item': item_url}
        graph[2]['breadcrumb'] = {'@id': url + '#breadcrumb'}
        graph.append({'@type': 'BreadcrumbList', '@id': url + '#breadcrumb', 'itemListElement': [
            list_item(1, NAME, DOMAIN + home),
            list_item(2, crumb_name, url)]})
    ld = [{'@context': 'https://schema.org', '@graph': graph}]
    nav = ''.join(f'<a href="{prefix}{s}" data-i18n="{k}">{esc(t)}</a>' for s, k, t in NAV)
    crumbs = (
        f'<nav class="crumbs" aria-label="Breadcrumb"><ol>'
        f'<li><a href="{home}">{esc(NAME)}</a></li>'
        f'<li><span>{esc(crumb_name)}</span></li>'
        f'</ol></nav>'
    ) if p['crumb'] and crumb_name else ''
    faq_en = faq_html(p['faq']) if p['faq'] else ''
    body = p['body']
    if not _show_youtube_note(english_slug, lang):
        body = body.replace('  ' + _YT_NOTE + '\n', '')
    top = language_switcher(lang, english_slug, alternates)
    mid = ''
    bottom = ''
    end_key = 'end_h_plain'
    end_fallback = 'Paste the links. Get the files.'
    hreflang = '\n'.join(
        f'<link rel="alternate" hreflang="{esc(code)}" href="{esc(href)}">'
        for code, href in alternates.items()
    )
    dir_attr = f' dir="{meta["dir"]}"' if meta.get('dir') == 'rtl' else ''
    ads_tag = '<script src="/ads.js"></script>' if (ADS_ENABLED and p.get('tool')) else ''
    def loc_href(slug):
        candidate = f'{prefix}{slug}' if prefix else slug
        return candidate if candidate in PAGES else slug
    footer_note = (STRINGS.get(lang) or STRINGS['en']).get('footer_note') or STRINGS['en']['footer_note']
    tt_nowm_link = '<a href="/tiktok-downloader-no-watermark/">TikTok no watermark</a>' if lang == 'en' else ''
    fb_reels_link = '<a href="/facebook-reels-downloader/">Facebook Reels</a>' if lang == 'en' else ''
    def footer_page_link(english_slug, fallback):
        href = loc_href(english_slug)
        data = PAGES.get(href) or PAGES.get(english_slug) or {}
        label = (data.get('crumb') or fallback).strip() or fallback
        return f'<a href="{href}">{esc(label)}</a>'
    guide_links = (
        footer_page_link('/bulk-download-guide/', 'Bulk download guide')
        + footer_page_link('/supported-sites/', 'Supported sites')
        + footer_page_link('/compare-downloaders/', 'Compare downloaders')
    )
    return f"""<!doctype html>
<html lang="{esc(lang)}"{dir_attr}>
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(p['title'])}</title>
<meta name="description" content="{esc(p['description'])}">
<link rel="canonical" href="{canon}">
{hreflang}
<meta name="robots" content="{esc(robots)}">
<meta property="og:type" content="website">
<meta property="og:locale" content="{esc(meta['og'])}">
<meta property="og:site_name" content="{NAME}">
<meta property="og:title" content="{esc(p['title'])}">
<meta property="og:description" content="{esc(p['description'])}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{OG_IMAGE}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:type" content="image/png">
<meta property="og:image:alt" content="{esc(p['title'])}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:image" content="{OG_IMAGE}">
<meta name="twitter:image:alt" content="{esc(p['title'])}">
<meta name="twitter:title" content="{esc(p['title'])}">
<meta name="twitter:description" content="{esc(p['description'])}">
<meta name="theme-color" content="#2346d9">
<meta name="google-adsense-account" content="ca-pub-3268132968970296">
<link rel="icon" href="/favicon.ico" sizes="any">
<link rel="icon" type="image/png" sizes="32x32" href="/favicon-32.png">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
{consent_head()}
<style>{CSS}{TOOL_CSS if p.get('tool') else ''}</style>
<script type="application/ld+json">{json.dumps(ld, separators=(',', ':'))}</script>
<script defer src='https://static.cloudflareinsights.com/beacon.min.js' data-cf-beacon='{{"token": "a36474dbed0447ef83e94d67f3eb4e3b"}}'></script>
</head>
<body class="{'sub' if p['crumb'] else 'home'}">
<div class="wrap">
<header class="top"><a class="brand" href="{home}"><img src="/favicon-32.png" alt="" width="32" height="32">{NAME}</a><nav aria-label="Downloaders">{nav}</nav></header>
{top}
{crumbs}
<main>
{body}
{mid}
{faq_en}
{bottom}
<section class="end"><h2 data-i18n="{end_key}">{end_fallback}</h2><a class="btn" data-i18n="end_btn" href="{home}">Open the downloader</a></section>
</main>
<footer>
<nav><a href="{home}" data-i18n="nav_home">Home</a>{nav}<a href="{loc_href('/instagram-downloader/')}">Instagram</a><a href="{loc_href('/tiktok-downloader/')}">TikTok</a><a href="{loc_href('/youtube-downloader/')}">YouTube</a><a href="{loc_href('/twitter-downloader/')}">X</a><a href="{loc_href('/pinterest-downloader/')}">Pinterest</a><a href="{loc_href('/imgur-downloader/')}">Imgur</a><a href="{loc_href('/flickr-downloader/')}">Flickr</a><a href="{loc_href('/wikimedia-downloader/')}">Wikimedia</a>{tt_nowm_link}{fb_reels_link}{guide_links}<a href="/privacy/" data-i18n="nav_privacy">Privacy</a><a href="/terms/" data-i18n="nav_terms">Terms</a><a href="{loc_href('/troubleshooting/')}">Help</a><button type="button" class="text-link" id="cookie-settings" data-i18n="cookie_settings">Cookie settings</button></nav>
<p data-i18n="footer_note">{esc(footer_note)}</p>
<p><a href="https://taxiro.ai/">Taxiro – free AI detector</a></p>
<p class="club">
<a href="https://openhunts.com" target="_blank" title="OpenHunts Club">
  <img alt="OpenHunts Club Member" height="105" src="https://cdn.openhunts.com/badges/club.webp" style="width: 195px; height: auto;" width="486" loading="lazy">
</a>
</p>
</footer>
</div>
{consent_banner()}
<script src="/config.js"></script>
{ads_tag}
{i18n_script(lang)}
{TOOL_JS if p.get('tool') else ''}
</body>
</html>
"""




# ------------------------------------------------------------------ home
def plat(name, blurb, kinds, href=None, open_label='Open'):
    badges = ''.join(f'<span class="badge {"v" if k == "Video" else "p"}">{k}</span>' for k in kinds)
    more = f'<p><a class="more" href="{href}">{open_label}</a></p>' if href else ''
    return f'<div class="plat"><h3>{name}</h3><div class="badges">{badges}</div><p>{blurb}</p>{more}</div>'


RELATED = """<h2>Downloaders for each site</h2>
<ul class="related">
<li><a href="/youtube-downloader/">YouTube video downloader</a></li>
<li><a href="/youtube-shorts-downloader/">YouTube Shorts downloader</a></li>
<li><a href="/instagram-downloader/">Instagram downloader</a></li>
<li><a href="/instagram-reels-downloader/">Instagram Reels downloader</a></li>
<li><a href="/instagram-photo-downloader/">Instagram photo downloader</a></li>
<li><a href="/instagram-to-mp4/">Instagram to MP4</a></li>
<li><a href="/tiktok-downloader/">TikTok video downloader</a></li>
<li><a href="/tiktok-downloader-no-watermark/">TikTok downloader without watermark</a></li>
<li><a href="/tiktok-to-mp4/">TikTok to MP4</a></li>
<li><a href="/facebook-downloader/">Facebook video downloader</a></li>
<li><a href="/facebook-reels-downloader/">Facebook Reels downloader</a></li>
<li><a href="/twitter-downloader/">Twitter video downloader</a></li>
<li><a href="/twitter-gif-downloader/">Twitter GIF downloader</a></li>
<li><a href="/pinterest-downloader/">Pinterest downloader</a></li>
<li><a href="/pinterest-image-downloader/">Pinterest image downloader</a></li>
<li><a href="/reddit-downloader/">Reddit video downloader</a></li>
<li><a href="/vimeo-downloader/">Vimeo downloader</a></li>
<li><a href="/dailymotion-downloader/">Dailymotion downloader</a></li>
<li><a href="/imgur-downloader/">Imgur downloader</a></li>
<li><a href="/flickr-downloader/">Flickr downloader</a></li>
<li><a href="/wikimedia-downloader/">Wikimedia downloader</a></li>
<li><a href="/mp3-downloader/">MP3 downloader</a></li>
<li><a href="/video-link-downloader/">Video link downloader</a></li>
<li><a href="/mp4-downloader/">MP4 downloader</a></li>
<li><a href="/telegram-video-downloader/">Telegram video downloader</a></li>
</ul>"""
if not HIDE_SOUNDCLOUD_UNTIL_ADSENSE:
    RELATED = RELATED[:-5] + '<li><a href="/soundcloud-downloader/">SoundCloud downloader</a></li>\n</ul>'

page('/', 'Bulk Media Downloader – Download Multiple Videos, Free',
     'Paste up to 33 links from YouTube, Instagram, TikTok, X and more, and get one ZIP. Free bulk video downloader: no sign-up, no extension.',
     'Bulk Video Downloader: Batch Download Many Links at Once', f"""
<section class="hero">
  <h1>Bulk Video Downloader: Batch Download Many Links at Once</h1>
  <p class="lead">Download multiple videos at once. Paste a list of up to 33 public links and save one ZIP on your device. Free, with no account and no extension.</p>
  {TOOL}
</section>
<p class="small">On this page: video up to 720p (360p over 10 minutes) and up to 60 minutes. Photos are saved as pictures. See the <a href="/limits/">limits</a>.</p>

<h2>How to download multiple videos at once</h2>
<ol class="steps">
  <li><h3>Copy the links</h3>On YouTube, Instagram, TikTok, Facebook, X, Pinterest, or Reddit, open the post, tap Share, then Copy link.</li>
  <li><h3>Add each link</h3>Press Add link for the next address, up to 33. Or paste several links into one field and they split into rows.</li>
  <li><h3>Download one ZIP</h3>Leave Auto selected, or pick MP4 or MP3. Press Download. Your browser saves one ZIP.</li>
</ol>
<p style="margin:16px 0 0"><img src="/how-it-works.webp" width="1000" height="420" loading="lazy" decoding="async" alt="Bulk Media Downloader: paste several links and download one ZIP" style="display:block;width:100%;max-width:1000px;height:auto;border:1px solid var(--line);border-radius:14px"></p>
{LIMITS_TABLE}
<div class="prose">
<h2>Batch download a list of links</h2>
<p>Bulk Media Downloader takes the whole list. Paste your links, one per line, up to 33. One Download click builds one ZIP, and YouTube, Instagram, TikTok, and the other sites on this page can share that batch. The <a href="/video-link-downloader/">video link downloader</a> shows how to copy a link on a phone or a computer and paste one or many. The <a href="/mp4-downloader/">MP4 downloader</a> is the same box when you want the video saved as MP4.</p>
<p>The <a href="/telegram-video-downloader/">Telegram video downloader</a> is the same box for a public t.me channel post.</p>
<h2>One ZIP, not one download per link</h2>
<p>Most downloaders take a single address and hand you one file. This page is a bulk video downloader: the list is the job. Successful files go into one ZIP named for the batch. A link that fails is written into failures.txt inside that ZIP, and the rest of the list still finishes.</p>
<p>When the file host allows a web page to read the file, your browser fetches it directly. When it does not, the server streams the file or joins separate picture and sound into one MP4, and the ZIP is still built in your browser. Files the server has to hold are deleted about an hour after the ZIP is ready.</p>
<h2>MP4, MP3, and photos</h2>
<p>Auto keeps the video, the photos, or both, depending on what the link points at. Video (MP4) asks for a video file up to 720p. Audio (MP3) keeps the sound and skips the picture. A photo post or a carousel is saved as pictures, one file per image, when you leave Auto selected. Choosing MP3 on a photo post skips the pictures, so leave Auto on if the list mixes videos and photos.</p>
<h2>On a phone and on a computer</h2>
<p>The page works in Chrome, Firefox, Safari, and Edge, on a phone, a tablet, or a computer. You do not install anything. On a computer the ZIP usually lands in Downloads. On an iPhone it opens through Files. Android saves it to the browser's Downloads folder.</p>
<h2>What this page will not do</h2>
<p>It does not log in, so private posts, members-only videos, and anything behind a password are skipped. It does not download Stories. Video on this page stops at 720p (360p over 10 minutes) and up to 60 minutes, and a batch stops at 33 links, with about 120 links per hour from one address. A site that blocks a data-center address shows the reason on that row. The other rows continue.</p>
<p>Download only what you made or have the right to save. See the <a href="/terms/">terms</a>.</p>
</div>
<h2 id="platforms">Supported platforms</h2>
<p>A badge is shown only where this server actually saves that kind of file. Open a platform for the steps and the limits.</p>
<div class="platforms">
{plat('YouTube', 'Videos and Shorts as MP4, up to 720p, or MP3.', ['Video'], '/youtube-downloader/')}
{plat('Instagram', 'Reels, video posts, single photos and carousel slides.', ['Video', 'Photo'], '/instagram-downloader/')}
{plat('TikTok', 'Videos without the TikTok watermark, and photo slideshows.', ['Video', 'Photo'], '/tiktok-downloader/')}
{plat('Facebook', 'Public videos, Reels, and photo posts.', ['Video', 'Photo'], '/facebook-downloader/')}
{plat('X', 'Videos and images on public posts.', ['Video', 'Photo'], '/twitter-downloader/')}
{plat('Pinterest', 'Pins with a picture, a carousel, or a video.', ['Video', 'Photo'], '/pinterest-downloader/')}
{plat('Reddit', 'Videos, images and galleries.', ['Video', 'Photo'], '/reddit-downloader/')}
{plat('Vimeo', 'Public videos.', ['Video'], '/vimeo-downloader/')}
{plat('Dailymotion', 'Public videos.', ['Video'], '/dailymotion-downloader/')}
{plat('Wikimedia', 'Current public files from Wikimedia Commons and Wikipedia.', ['Photo', 'Video'], '/wikimedia-downloader/')}
{plat('Imgur', 'Public images, albums, and videos.', ['Photo', 'Video'], '/imgur-downloader/')}
{plat('Flickr', 'Public Flickr photos.', ['Photo'], '/flickr-downloader/')}
</div>
__HOWTO_LINKS__
{RELATED}
""", tool=True, howto=[
    ('Copy the links', 'Use Share and Copy link on YouTube, Instagram, TikTok, Facebook, X, Pinterest, or Reddit.'),
    ('Add each link', 'Press Add link for each address. Pasting several links into one field splits them into rows, up to 33.'),
    ('Download one ZIP', 'Choose Auto, MP4, or MP3. Your browser saves the ZIP.'),
], faq=[
    ('Is this bulk video downloader free?', 'Yes. The page needs no account. A batch is up to 33 links, about 120 links per hour from one address. Video is up to 720p (360p over 10 minutes) and up to 60 minutes. Photos are saved as pictures.'),
    ('How do I download multiple videos at once?', 'Copy a link into the first field. Press Add link for the next one, or paste several links into one field and they split into rows. Then press Download. You get one ZIP of the files that worked, plus a short report of the ones that failed.'),
    ('Do I need an extension?', 'No. The box on this page is the downloader. It works in a phone or computer browser.'),
    ('Where is the ZIP saved?', 'Your browser saves it, usually in Downloads. On an iPhone it opens through Files.'),
    ('Which sites can I mix in one list?', 'YouTube, Instagram, TikTok, Facebook, X, Pinterest, Reddit, Vimeo, Dailymotion, Wikimedia, Imgur, and Flickr can share one batch. Other public links the downloader can read are accepted too.'),
    ('Can I download private posts?', 'No. The site never logs in, so it only saves posts anyone can open without an account. Stories are not supported.'),
    ('Why does one link fail while the others finish?', 'The post may be private, deleted, longer than the limit, or the site may be blocking the server. The reason is written on that row and in failures.txt. The rest of the batch continues.'),
    ('Do you keep a copy of what I download?', 'Files the server has to hold are deleted about one hour after the ZIP is ready. The page does not keep an account of your downloads. See the privacy note.'),
    ('Is it legal?', 'Only if you have the rights. Save your own files, or files that are freely licensed for you to keep. You are responsible for what you download.'),
])

# ------------------------------------------------------------------ platform pages
def platform_page(slug, crumb, title, desc, h1, lead, copy_steps, details_html, faq):
    body = f"""
<h1>{h1}</h1>
<p class="lead">{lead}</p>
{TOOL}
{LIMITS_TABLE}
<p class="small" style="margin-top:12px">On this website, up to 33 links. Video is up to 720p (360p over 10 minutes) and up to 60 minutes. Auto also saves photos where the site has them.</p>
<h2>How to download {crumb} in bulk</h2>
<ol class="steps">
  <li><h3>Copy the links</h3>{copy_steps}</li>
  <li><h3>Add each link</h3>Press Add link for each address, up to 33. Pasting several links into one field splits them into rows.</li>
  <li><h3>Download</h3>Leave Auto to save the video, the photos, or both. Or pick MP4 or MP3. Then press Download all (ZIP).</li>
</ol>
<div class="prose">{details_html}</div>
<p class="note">Download only what you made or have the right to save. Posts that are private or need a login cannot be downloaded.</p>
"""
    page(slug, title, desc, h1, body, faq=faq, crumb=crumb, tool=True)


platform_page('/instagram-reels-downloader/', 'Instagram Reels',
              'Instagram Reels Downloader: Download Many Reels at Once',
              'Download public Instagram Reels in bulk: paste up to 33 reel links and get every video as MP4 in one ZIP.',
              'Instagram Reels downloader for <span class="m">many reels at once</span>',
              'Save public Instagram Reels by the dozen. Paste the reel links, press Download, and get every reel as an MP4 in one ZIP (up to 720p on the website).',
              'In Instagram, open a reel, tap the paper plane or the three dots, then Copy link. Do it for every reel you want.',
              """<h2>What you get</h2>
<p>Each reel is saved as an MP4 file named after the account and the caption, so you can tell them apart at a glance. Reels download one after another with a short pause between them, because Instagram limits how fast visitors who are not logged in can open posts. A batch of 33 reels usually takes a few minutes.</p>
<p>Links to normal posts work too: a video post is saved as a video, a photo post as pictures, and a carousel slide by slide. For photo posts, see the <a href="/instagram-photo-downloader/">Instagram photo downloader</a>.</p>
<h2>Good to know</h2>
<ul><li>Only public reels can be downloaded. This page never asks for your Instagram login.</li>
<li>If Instagram shows a reel only to logged-in users, that row shows the reason, and the rest of the batch goes on.</li>
<li>If Instagram starts limiting downloads, wait a few minutes and press Retry on the reels that failed.</li></ul>
<p>The <a href="/instagram-to-mp4/">Instagram to MP4</a> page is the same box when you want the Reel saved as an MP4 file.</p>""",
              [('How many reels can I download at once?', 'Up to 33 on this page, in one ZIP.'),
               ('Are the reels saved in full quality?', 'Up to 720p as MP4.'),
               ('Do I need an Instagram account?', 'No. Only public reels are downloaded, without logging in.'),
               ('Can I save only the sound of a reel?', 'Yes. Choose Audio (MP3) as the format.')])

platform_page('/instagram-photo-downloader/', 'Instagram photos',
              'Instagram Photo Downloader: Save Posts and Carousels in Bulk',
              'Download public Instagram photos and every slide of a carousel in full size. Paste many post links at once and get the pictures in one ZIP.',
              'Instagram photo downloader, <span class="m">carousels included</span>',
              'Save the photos of public Instagram posts in full size: single pictures and every slide of a carousel, from many posts at once.',
              'In Instagram, open a post, tap the paper plane or the three dots, then Copy link.',
              """<h2>What you get</h2>
<p>Every photo is saved in the largest size Instagram offers. A carousel with several slides gives you one file per slide, numbered in order, and video slides inside a carousel are saved as MP4 next to the pictures.</p>
<h2>Good to know</h2>
<ul><li>Only public posts can be downloaded. This page never logs in to Instagram.</li>
<li>Choosing Audio (MP3) skips photos, so keep Video (MP4) selected for photo posts.</li>
<li>For reels, see the <a href="/instagram-reels-downloader/">Instagram Reels downloader</a>.</li></ul>""",
              [('Does it download every slide of a carousel?', 'Yes. Each slide is saved as its own file, numbered in order.'),
               ('In what size are the photos saved?', 'In the largest size Instagram makes available for the post.'),
               ('Can I download photos from a private account?', 'No. Only posts anyone can see without logging in.')])

platform_page('/tiktok-downloader/', 'TikTok',
              'TikTok Downloader Without Watermark: Many Videos at Once',
              'Download TikTok videos without the watermark. Paste up to 33 links and save MP4 or a photo slideshow in one ZIP.',
              'TikTok downloader <span class="m">without a watermark</span>',
              'Paste TikTok links and save each public video as MP4 without the TikTok watermark. No logo, no @username on top of the picture.',
              'In TikTok, tap Share on a video, then Copy link. Short links like vm.tiktok.com work too.',
              """<h2>What you get</h2>
<p>Each TikTok is saved as an MP4 file named after the creator and the caption, up to 720p on the website. Choose Audio (MP3) if you only need the sound. A link that fails is listed in the ZIP and the rest of the batch goes on.</p>
<p>Photo posts (slideshows) are saved as pictures when TikTok shows them without a login.</p>
<h2>Good to know</h2>
<ul><li>Only public videos can be downloaded. This page never logs in to TikTok.</li>
<li>A video that was deleted or made private is marked with the reason, and the rest of the batch goes on.</li></ul>""",
              [('Can I paste short TikTok links?', 'Yes. Links like vm.tiktok.com/… and full links both work.'),
               ('How many TikTok videos can I download at once?', 'Up to 33 on this website, in one ZIP.'),
               ('Can I download just the sound?', 'Yes. Choose Audio (MP3) as the format.')])

platform_page('/youtube-shorts-downloader/', 'YouTube Shorts',
              'YouTube Shorts Downloader: Download Shorts in Bulk',
              'Download many YouTube Shorts at once as vertical MP4 files, or their sound as MP3. Paste up to 33 links and save one ZIP. No account.',
              'YouTube Shorts downloader for <span class="m">whole lists of Shorts</span>',
              'Collect the Shorts you need, paste all their links, and get every Short as a vertical MP4 file in one folder.',
              'In YouTube, tap Share on a Short, then Copy link. Links like youtube.com/shorts/… work.',
              """<h2>What you get</h2>
<p>On this website each Short is an MP4 up to 720p, or just the sound as MP3. For ordinary videos, use the <a href="/youtube-downloader/">YouTube video downloader</a>.</p>
<p>For long videos, see the <a href="/youtube-video-downloader/">YouTube video downloader</a>.</p>
<h2>Good to know</h2>
<ul><li>Age-restricted Shorts need a login and cannot be downloaded.</li>
<li>If YouTube asks to confirm you are not a bot, wait a while and press Retry.</li></ul>""",
              [('Are Shorts saved vertically?', 'Yes, in the same 9:16 shape as on YouTube.'),
               ('Can I download Shorts as MP3?', 'Yes. Choose Audio (MP3) as the format.'),
               ('How many Shorts at once?', 'Up to 33 on this website, in one ZIP.')])

platform_page('/youtube-video-downloader/', 'YouTube to MP4',
              'YouTube to MP4 Converter - YouTube MP4 Downloader',
              'YouTube to MP4 converter. Paste a YouTube link, or up to 33, and save one ZIP. Up to 720p (360p over 10 min). Free, no login.',
              'YouTube to MP4 Converter',
              'Paste a YouTube link to MP4, or up to 33 links, and download multiple YouTube videos as one ZIP. This YouTube MP4 downloader joins picture and sound. Public videos only, up to 720p.',
              'In YouTube, tap Share under the video, then Copy link. A youtu.be link and a youtube.com/watch link both work. Copy each video on its own. A playlist page is not a list of files.',
              """<h2>A YouTube link to MP4</h2>
<p>Paste the address of one public video. YouTube often keeps the picture and the sound apart. This YouTube to MP4 converter joins them into one MP4 so the file plays in a normal player. On this page the tallest picture is 720p. You can pick 480p or 360p in the quality menu for a smaller file. A video from 10 to 60 minutes is saved at 360p, and its row says so. A video longer than 60 minutes is refused. There is no 1080p and no 4K.</p>
<h2>Download multiple YouTube videos</h2>
<p>Use the box as a bulk YouTube video downloader when you already have the links. Add up to 33, or paste several into one field and they split into rows, then press Download once. Successful files share one ZIP. A link that fails is written into failures.txt and the rest of the list finishes. The <a href="/youtube-downloader/">YouTube video downloader</a> is the same box. Shorts use the <a href="/youtube-shorts-downloader/">YouTube Shorts downloader</a>.</p>
<h2>Playlists are not expanded</h2>
<p>A playlist link does not become every video in that playlist. If the address is a watch link that also carries a playlist id, only that one video is saved. A playlist page (youtube.com/playlist?list=…), a channel, or a Mix is refused, and the row says collections are not supported. To save several videos, paste each video link yourself, up to 33 at once.</p>
<h2>Good to know</h2>
<ul>
<li>Public videos only. Age-restricted and members-only videos need a login, and this site does not log in.</li>
<li>The cap is 720p (360p over 10 minutes) and 60 minutes. This page does not offer 1080p or 4K.</li>
<li>Choose Audio (MP3) if you only want the sound. MP3 still stops at 60 minutes.</li>
</ul>""",
              [('Can I convert a YouTube playlist to MP4?', 'No. Playlists are not expanded. Paste each video link yourself, up to 33 at once. A watch link that also has a playlist id saves only that one video. A playlist page, a channel, or a Mix is not downloaded.'),
               ('How do I turn a YouTube link into MP4?', 'Copy the public video link, paste it here, and press Download. Picture and sound are joined into one MP4, up to 720p, inside one ZIP.'),
               ('Can I download multiple YouTube videos?', 'Yes. Paste up to 33 public video links and save one ZIP. This page does not open a channel or a playlist and collect the rest for you.'),
               ('Can I download YouTube videos in 1080p or 4K?', 'No. On this page video stops at 720p. A video from 10 to 60 minutes is saved at 360p. Longer videos are refused.'),
               ('Can I download YouTube as MP3?', 'Yes. Choose Audio (MP3). The sound is saved for videos up to 60 minutes.'),
               ('Do I need to log in or install anything?', 'No. Only public videos that play without a YouTube login can be saved. The box runs in the browser.')])

# ------------------------------------------------------------------ keyword landings
def landing(slug, crumb, title, description, h1, lead, body_html, faq, howto):
    page(slug, title, description, h1, f"""
<section class="hero">
<h1>{h1}</h1>
<p class="lead">{lead}</p>
{TOOL}
</section>
{LIMITS_TABLE}
<div class="prose">{body_html}
<p>Download only what you made or have the right to save. Private posts and posts that need a login cannot be downloaded. See the <a href="/terms/">terms</a>.</p>
{RELATED}
</div>
""", faq=faq, crumb=crumb, tool=True, howto=howto)


landing('/instagram-downloader/', 'Instagram video downloader',
        'Instagram Video Downloader - Videos, Reels and Photos',
        'Download Instagram videos, Reels, and photos online. Paste up to 33 public links and save one ZIP. No login. Stories are not supported.',
        'Instagram Video Downloader',
        'Download Instagram videos, Reels, and photos with this Instagram downloader. Paste up to 33 public links and save one ZIP online.',
        """<h2>How to download from Instagram</h2>
<h3>Copy the URL</h3>
<p>Open Instagram. On a Reel or a post, tap the paper plane or the three dots, then Copy link. A full instagram.com address and a short link both work. Repeat that for every post you want. You can copy them one after another before you come back here.</p>
<h3>Paste the links</h3>
<p>Press Add link for each post, or paste several links into one field and they split into rows. The counter stops at 33. Leave the format on Auto if the list mixes Reels and photo posts. An Instagram video download starts from the post link, not from a username or a profile.</p>
<h3>Download</h3>
<p>Press Download. Each public Reel or video post becomes an MP4, up to 720p on this page. Each photo becomes a picture, and a carousel becomes one picture per slide, in order. When the rows finish, download one ZIP. Your browser saves it, usually in Downloads. On an iPhone it opens through Files.</p>
<h2>Instagram videos, photos, Reels, and carousels</h2>
<p>If you were looking for an Insta downloader or an IG download, this is that page for public posts. Paste the Reel, video, or photo link. Stories are not part of that list.</p>
<h3>Video downloader</h3>
<p>A public video post is saved as MP4. Instagram often stores picture and sound separately. When that happens the server joins them into one file before the ZIP is built. Videos longer than 60 minutes are refused on this page. Choose Audio (MP3) if you only want the sound of a video or a Reel.</p>
<h3>Download Instagram photos</h3>
<p>A public photo post is saved as a picture in the size Instagram offers to someone who is not logged in. Keep Auto selected. Choosing MP3 skips photos, because an MP3 job is only the soundtrack. The <a href="/instagram-photo-downloader/">Instagram photo downloader</a> is the same box with notes for still posts.</p>
<h3>Reels downloader</h3>
<p>Reels are short vertical videos. They are saved as MP4 in that same shape, up to 720p. If you only want Reels, the <a href="/instagram-reels-downloader/">Instagram Reels downloader</a> uses the same box with Reel-specific notes.</p>
<h3>Carousel and album posts</h3>
<p>A carousel, sometimes called an album, can mix photos and video slides. Auto mode saves every slide: pictures as images, and a video slide as MP4. The files are numbered in the order Instagram shows them, so a ten-slide post does not collapse into a single cover image.</p>
<h2>Download many Instagram links at once</h2>
<p>Paste a list instead of one link. That is the difference from a one-at-a-time Instagram downloader. Thirty Reels and three photo posts can share one batch. A post Instagram hides from logged-out visitors is marked on its row. The other links still finish, and the ZIP includes failures.txt so you can see what was skipped.</p>
<p>Instagram limits how fast an unknown server may open posts. A long list can take a few minutes. If Instagram starts refusing requests, wait and press Download again for the rows that failed. This page never asks for your Instagram password.</p>
<h2>On your phone and on a computer</h2>
<p>Use Chrome, Firefox, Safari, or Edge. Nothing to install, and no account on this site. On Android the ZIP goes to the browser Downloads folder. On iPhone, save it into Files, then move the pictures or videos into Photos if you want them in the camera roll. On a computer, open the ZIP and the files are ordinary MP4 and image files you can drop into a folder.</p>
<h2>What this Instagram downloader does not do</h2>
<p>Stories are not supported. Private accounts are not supported. A post that only appears after you log in cannot be saved, because this site does not log in. There is no separate IGTV product. A long public video is just a video, with the same 720p and 60-minute limits. The page does not promise the original upload when Instagram only shows a smaller file to logged-out visitors.</p>""",
        [('How do I download an Instagram video?', 'Copy the link of a public Reel or video post, paste it here, and press Download. You get an MP4 inside one ZIP. It runs in the browser.'),
         ('What can I download from Instagram?', 'Public Reels and video posts as MP4, public photos as pictures, and every slide of a public carousel. Audio (MP3) keeps only the sound of a video or Reel.'),
         ('Do I need to log in or create an account?', 'No. Only posts that open without an Instagram login can be saved. This page never asks for your password.'),
         ('Can I download from a private account?', 'No. If you cannot open the post in a private browser window, this downloader cannot open it either.'),
         ('Does it save every slide of a carousel?', 'Yes, when the post is public. Each slide is its own file, numbered in order. A video slide is an MP4 next to the pictures.'),
         ('How many Instagram links at once?', 'Up to 33 on this page, and about 120 links per hour from one address. You get one ZIP.'),
         ('Are Stories supported?', 'No. Stories are not downloaded.'),
         ('Where do the files go?', 'Your browser saves one ZIP, usually in Downloads. On iPhone, use Files.'),
         ('Is my link list stored?', 'The links are sent to the download server to fetch the public posts. Files the server has to hold are deleted about an hour after the ZIP is ready. There is no account of your downloads.'),
         ('Why would a Reel fail?', 'It may be private, deleted, or Instagram may be blocking the server. The reason is on that row. The rest of the batch continues.'),
         ('Is downloading from Instagram legal?', 'Only when you have the rights. Save your own posts, or posts that are licensed for you to keep.')],
        [('Copy the Instagram URL', 'Use Share or the three dots, then Copy link, on each Reel or post.'),
         ('Add each link', 'Press Add link, or paste several links into one field. They split into rows. Leave Auto selected for mixed videos and photos.'),
         ('Download one ZIP', 'Press Download. Your browser saves the ZIP.')])

landing('/youtube-downloader/', 'YouTube downloader',
        'YouTube Video Downloader - Download YouTube Videos as MP4',
        'YouTube downloader for many links at once. MP4 up to 720p (360p over 10 min) or MP3, in one ZIP. No extension. Videos up to 60 minutes.',
        'YouTube Video Downloader',
        'Download YouTube videos as MP4 or MP3. Paste up to 33 links, including Shorts, and save one ZIP.',
        """<h2>How to download YouTube videos</h2>
<h3>Copy the video URL</h3>
<p>Open the video on YouTube. Tap Share, then Copy link. A youtu.be short link and a youtube.com/watch link are the same kind of link here. For a Short, copy the youtube.com/shorts link the same way. Copy every video you want before you paste.</p>
<h3>Paste the list</h3>
<p>Press Add link for each video, or paste several links into one field and they split into rows. The counter stops at 33. A link that points at one video inside a playlist saves that video only. It does not walk the rest of the playlist.</p>
<h3>Choose MP4 or MP3 and download</h3>
<p>Leave Auto selected, or choose Video (MP4) or Audio (MP3). Press Download. When the rows finish, save one ZIP. You do not install a browser add-on.</p>
<h2>YouTube to MP4</h2>
<p>YouTube often keeps the picture and the sound as two streams. This downloader joins them into one MP4 so the file plays in a normal player. On this page the picture stops at 720p. You can also pick 480p or 360p in the quality menu if you want a smaller file. A video from 10 to 60 minutes is saved at 360p, and longer videos are refused here. A page that talks only about the joined MP4 file is the <a href="/youtube-video-downloader/">YouTube to MP4</a> note. The box is the same.</p>
<h2>YouTube to MP3</h2>
<p>Choose Audio (MP3) when you want the soundtrack and not the picture. The server extracts the audio and the ZIP contains MP3 files. MP3 works for videos up to 60 minutes on this page; the audio is not reduced for long videos. It is not a music store, and it does not write artist tags beyond what the extractor already knows.</p>
<h2>YouTube Shorts</h2>
<p>Shorts stay vertical. Paste them in the same list as ordinary videos. The <a href="/youtube-shorts-downloader/">YouTube Shorts downloader</a> is the same tool with notes for short vertical videos. Age-restricted Shorts need a login and are skipped.</p>
<h2>Many YouTube videos, one ZIP</h2>
<p>A typical YouTube downloader saves one video, then you go back for the next. Here the list is one job. Successful files share a ZIP. If YouTube asks the server to prove it is not a bot, that row shows the error and the other videos still finish. Age-restricted videos, members-only videos, and private videos are skipped, because this site never logs in to a YouTube account.</p>
<h2>On a phone and on a computer</h2>
<p>The page works in a phone browser and on a computer. No helper extension. The ZIP is a normal download: Downloads on a computer or Android, Files on an iPhone. After you unzip, each video is an MP4 you can play offline, within the limits above.</p>
<h2>Which YouTube links work</h2>
<p>Paste youtube.com/watch links, youtu.be links, and youtube.com/shorts links that point at one public video. A channel page, a playlist page, or a YouTube Mix does not download every video on that page. Copy each video on its own. A live stream that is still broadcasting is not a finished file here. Use the video after it is a normal upload, and only if it is within the 60-minute limit.</p>
<h2>What this page does not do</h2>
<p>It does not offer 4K, 2K, or 1080p. The cap is 720p. It does not download subtitles or a transcript. It does not download a whole playlist from a playlist link. It does not bypass an age gate. If YouTube blocks the server, a proxy can be configured by the operator later. It is not turned on unless they set it, and this page does not pretend every video will succeed.</p>""",
        [('How do I download YouTube videos?', 'Copy the video link, paste up to 33 links in the box, choose MP4 or MP3, and download one ZIP.'),
         ('Can I download YouTube as MP4?', 'Yes. Auto or Video (MP4) saves an MP4 up to 720p. Picture and sound are joined when YouTube splits them.'),
         ('Can I download YouTube as MP3?', 'Yes. Choose Audio (MP3). MP3 works for videos up to 60 minutes. Longer videos are refused.'),
         ('Does a playlist download every video?', 'No. A link to one video inside a playlist saves that video only. A playlist page (youtube.com/playlist?list=…), a channel, or a Mix is not downloaded: that row says collections are not supported, so paste each video link separately.'),
         ('Can I download YouTube in 4K?', 'No. This website stops at 720p.'),
         ('Do Shorts work?', 'Yes. Paste the Shorts link. The file stays vertical, up to 720p.'),
         ('Why did YouTube block a video?', 'YouTube sometimes asks a server to prove it is not a bot. That row fails and the rest of the list continues. Age-restricted and private videos are skipped because this site does not log in.'),
         ('Do I need an extension?', 'No. Paste the links on this page.'),
         ('Where is the file saved?', 'Your browser saves one ZIP, usually in Downloads.'),
         ('Is it free?', 'Yes. Up to 33 links at once and about 120 links per hour from one address. No account.')],
        [('Copy the YouTube link', 'Use Share, then Copy link. youtu.be and youtube.com/watch links both work.'),
         ('Add each link', 'Press Add link, or paste a list into one field. A playlist link saves only the video in that URL.'),
         ('Save MP4 or MP3', 'Pick the format and download one ZIP.')])

landing('/tiktok-downloader/', 'TikTok downloader',
        'TikTok Downloader - Download TikTok Videos (MP4, Bulk)',
        'TikTok video downloader for public videos. Download a TikTok video as MP4 or MP3, or save a photo slideshow. Up to 33 links, one ZIP. No login.',
        'TikTok Video Downloader',
        'Download TikTok videos as MP4, save the sound as MP3, or keep a photo slideshow as pictures. Paste up to 33 public links and save one ZIP.',
        """<h2>How to download a TikTok video</h2>
<h3>Copy the link</h3>
<p>Open the public video in TikTok so you know it is the right one. Tap Share, then Copy link. A full tiktok.com address and a short vm.tiktok.com or vt.tiktok.com link both work. Copy each video before you paste. You do not paste a username, and you do not connect a TikTok account.</p>
<h3>Paste up to 33 links</h3>
<p>Press Add link for each video, or paste several links into one field and they split into rows. The counter stops at 33. TikTok links can sit next to YouTube or Instagram links in the same batch. The <a href="/">bulk video downloader</a> on the home page uses the same rows.</p>
<h3>Save one ZIP</h3>
<p>Leave Auto selected, or choose Video (MP4) or Audio (MP3), then press Download. Your browser saves one ZIP, usually in Downloads. On an iPhone it opens through Files. A link that fails is listed in failures.txt. The other links still finish.</p>
<h2>TikTok to MP4</h2>
<p>Choose Video (MP4), or leave Auto on a video link. The result is one MP4 with the picture and the sound together, so it plays in a normal player. The quality menu on this page stops at 720p. You can pick 480p or 360p when you want a smaller file. A video longer than 60 minutes is refused. An HD TikTok download on this page means 720p. 1080p and 4K are not offered.</p>
<p>The <a href="/tiktok-to-mp4/">TikTok to MP4</a> page is the same box when you want the video saved as an MP4 file.</p>
<h2>TikTok to MP3</h2>
<p>Choose Audio (MP3) when you want the sound and not the picture. The server saves the soundtrack at 192 kbps. MP3 works for videos up to 60 minutes. Photo slideshows have no useful soundtrack in this mode and are skipped. The <a href="/tiktok-to-mp3/">TikTok to MP3</a> page is the same box, with notes for a sound-only batch.</p>
<h2>TikTok photo downloader</h2>
<p>Some public TikTok posts are a sequence of photos, not a video. Auto mode saves each picture as its own file, in the order of the slideshow, when TikTok shows the post without a login. The slides are not turned into a video. Choosing MP3 skips those pictures, so leave Auto on if the list mixes videos and photo posts. The <a href="/tiktok-photo-downloader/">TikTok photo downloader</a> is the same tool, with notes for slideshows.</p>
<h2>Save TikTok, many links at once</h2>
<p>A typical TikTok downloader takes one address and hands you one file. Here the list is the job. You can save TikTok videos in a batch of up to 33 and take them home as one ZIP. Nothing to install. A deleted video, a private video, or a video TikTok refuses to a server is marked on its row. The rest of the list continues. From one address you can start about 120 links per hour, and one batch can be about 1 GB.</p>
<p>When TikTok sends a creator name and a caption, the file name uses those, so a batch of ten videos is not ten files all called video.mp4. If you chose MP3, the ZIP contains audio. Slideshow photos stay images. Nothing is posted back to TikTok.</p>
<h2>Without the TikTok watermark, every time</h2>
<p>Inside the app, a video is drawn with the TikTok logo and the creator's @username. The file TikTok's own player streams has neither. This downloader saves that clean file, and it never saves the copy TikTok marks with its logo. If TikTok ever offers only the marked copy for a post, that row shows an error and nothing is saved, so a watermarked file never ends up in your ZIP. Nothing is painted over, cropped or edited. Text or a logo the creator put into the video themselves stays, because it is part of the video. The <a href="/tiktok-downloader-no-watermark/">TikTok downloader without watermark</a> explains the same thing. It uses this same box.</p>
<h2>On a phone and on a computer</h2>
<p>On a phone, copy the link in the TikTok app, then open this page in Chrome, Safari, Firefox, or Edge and paste. On a computer, copy the address from tiktok.com. The ZIP saves through the browser. After you unzip, each video is an ordinary MP4 you can play offline, within the limits above.</p>
<h2>What this TikTok downloader does not do</h2>
<p>It does not download private accounts. It does not download Stories. It does not log in. It does not offer a picture taller than 720p. It does not remove logos or text the creator added to the video. It does not crawl a profile: you paste each video you want.</p>""",
        [('How do I download a TikTok video?', 'Copy the link of a public video, paste it here, and press Download. You get an MP4 inside one ZIP. It runs in the browser.'),
         ('Can I save a TikTok as MP4?', 'Yes. Auto or Video (MP4) saves one MP4, up to 720p (360p over 10 minutes) and up to 60 minutes on this page.'),
         ('Can I convert TikTok to MP3?', 'Yes. Choose Audio (MP3). The sound is saved at 192 kbps. Photo slideshows are skipped in that mode.'),
         ('Is this a TikTok video downloader HD?', 'The quality menu stops at 720p. You can also pick 480p or 360p. 1080p and 4K are not offered here.'),
         ('How do I download a TikTok photo slideshow?', 'Leave Auto selected. Each public slide is saved as its own picture. The TikTok photo downloader is the same box.'),
         ('How many TikTok links at once?', 'Up to 33 on this page, in one ZIP, and about 120 links per hour from one address.'),
         ('Do I need an extension or a TikTok account?', 'No. A browser and a public link are enough. This site never logs in to TikTok.'),
         ('Can I download a video without a watermark?', 'Yes. TikTok videos are saved without the TikTok watermark: the downloader takes the clean file TikTok serves to its player, never the copy marked with the logo. If only the marked copy is available for a post, you get an error for that link instead of a watermarked file.'),
         ('Where is the ZIP saved?', 'Your browser saves it, usually in Downloads. On iPhone, use Files.'),
         ('Can I save videos from a private account?', 'No. Stories are not supported either.')],
        [('Copy the TikTok link', 'Tap Share, then Copy link. Short vm.tiktok.com and vt.tiktok.com links work.'),
         ('Add each link', 'Press Add link, or paste several links into one field, up to 33. No TikTok login.'),
         ('Download the ZIP', 'MP4 keeps the video. MP3 keeps the sound. Slideshows stay pictures in Auto mode.')])

landing('/tiktok-downloader-no-watermark/', 'TikTok no watermark',
        'TikTok Downloader Without Watermark - No Watermark MP4',
        'Download TikTok videos without the watermark, every time. Paste up to 33 links and save MP4 or MP3. Not a watermark remover: it saves TikTok\'s clean file.',
        'TikTok Downloader Without Watermark',
        'Save a public TikTok video as MP4 without the TikTok watermark. Paste up to 33 links and download one ZIP.',
        """<h2>How a TikTok download without a watermark works</h2>
<p>Inside the TikTok app, a video is drawn with a logo and a username. TikTok keeps a separate clean MP4 without them, and its own player streams that file. This downloader asks TikTok for that clean file and saves it. It never saves the copy TikTok labels as watermarked, and it checks every file before it reaches your ZIP. If TikTok offers only the marked copy for a post, that link fails with a clear message and nothing is saved, so you never receive a watermarked video by surprise. It does not paint over a corner, crop a logo out, or run a remover on a frame: the clean file is simply the one TikTok serves.</p>
<p>The box is the same bulk tool as the <a href="/tiktok-downloader/">TikTok video downloader</a>. The <a href="/supported-sites/">supported sites</a> note says the same thing: public videos without the TikTok watermark.</p>
<h2>How to download a TikTok video without a watermark</h2>
<h3>Copy the link</h3>
<p>Open a video that plays without you signing in. Tap Share, then Copy link. A full tiktok.com/@name/video/… address works. So do short vm.tiktok.com and vt.tiktok.com links, when they point at that public video. A profile, a sound page, or a search page is not one video. Copy each video you want before you paste.</p>
<h3>Paste up to 33 links</h3>
<p>Press Add link for each video, or paste several links into one field and they split into rows. The counter stops at 33. You can put YouTube or Instagram links in the same list. You do not connect a TikTok account, and this site does not ask for a password.</p>
<h3>Save one ZIP</h3>
<p>Leave Auto selected, or choose Video (MP4), then press Download. Each public video that succeeds becomes one MP4 in a single ZIP. Choose Audio (MP3) first if you only want the sound. Your browser saves the ZIP, usually in Downloads. On an iPhone it opens through Files. Keep the tab open until the file arrives.</p>
<h2>MP4, MP3, and photo slideshows</h2>
<p>Video (MP4) keeps the picture and the sound in one file. The quality menu on this page stops at 720p, and you can pick 480p or 360p for a smaller file. A video longer than 60 minutes is refused. 720p is the cap on this page, even when TikTok has a taller file. A shorter video makes a smaller MP4, which matters on a phone with little free space.</p>
<p>Audio (MP3) keeps the soundtrack at 192 kbps and drops the picture. There is no logo in that file, because there is no picture. The <a href="/tiktok-to-mp3/">TikTok to MP3</a> page is the same box, with notes for sound-only batches. The 60-minute limit still applies.</p>
<p>A photo slideshow is not a video. Auto mode saves each picture as its own file, in order, when TikTok shows the post without a login. Those slides are not sent through a watermark tool. Choosing MP3 skips them. The <a href="/tiktok-photo-downloader/">TikTok photo downloader</a> covers slideshows.</p>
<h2>Many links, one ZIP</h2>
<p>A one-link saver makes you repeat the paste for every video. Here the list is one job: up to 33 addresses, about 120 links per hour from one address, and about 1 GB for the batch. A deleted video, a private video, or a video TikTok refuses is marked on its row. The other links continue, and failures.txt inside the ZIP lists what did not save. You do not install an extension.</p>
<p>When TikTok sends a creator name and a caption, the file name uses those, so a batch is not a pile of files all called video.mp4. The MP4 plays in the phone player, or in VLC or QuickTime. Nothing is posted back to TikTok.</p>
<h2>On a phone and on a computer</h2>
<p>In the TikTok app, open the public video, tap Share, then Copy link. Paste it on this page in Chrome, Safari, Firefox, or Edge. On a computer, copy the address from the bar on tiktok.com. If TikTok asks you to log in before the video plays, this downloader cannot play it either. Android and a computer usually save the ZIP in Downloads. On iPhone, open it in Files, then move the MP4 into Photos if you want it in the camera roll.</p>
<h2>What this page does not do</h2>
<p>It is not a watermark remover. It does not edit a frame. It does not remove a logo or text the creator put into the video themselves. It does not download private accounts or Stories. It does not log in. It does not offer 1080p or 4K. It does not crawl a profile: you paste each video you want. If a public video still fails, the row gives the reason and the rest of the batch continues.</p>""",
        [('How do I download a TikTok video without a watermark?', 'Paste the public video link and press Download. You get the MP4 TikTok serves without the logo and without the @username.'),
         ('Is this a watermark remover?', 'No. It does not paint over, crop, or filter a logo. TikTok already keeps a clean file for its player. This site saves that file and never the copy marked with the watermark.'),
         ('What if TikTok only has the watermarked copy?', 'Then that link shows an error and nothing is saved, instead of a watermarked file. Try the link again in a minute.'),
         ('Why does the video still show a logo or text?', 'Some creators add their own logo, text or an end card inside the video. That is part of the video, not the TikTok watermark, and it stays.'),
         ('Is the download MP4?', 'Yes for video. Choose Audio (MP3) for the sound only, at 192 kbps. Photo posts are saved as pictures in Auto mode.'),
         ('Can I paste more than one link?', 'Yes. Up to 33, in one ZIP. A failed link does not cancel the others. About 120 links per hour are allowed from one address.'),
         ('Is it HD?', 'The quality menu stops at 720p. 480p and 360p are smaller choices. 1080p and 4K are not offered here.'),
         ('Do photo slideshows lose a watermark?', 'A slideshow is saved as pictures, not run through a remover. Use Auto, or the TikTok photo downloader, for the slides.'),
         ('Do I need the TikTok app or an account?', 'No account on TikTok, and no account here. Copy the link in the app or from tiktok.com, then paste it in the browser.'),
         ('Where is the file saved?', 'Your browser saves one ZIP, usually in Downloads. On iPhone, use Files.'),
         ('Can I download a private TikTok?', 'No. Stories are not supported. This site does not log in.')],
        [('Copy the TikTok link', 'Tap Share, then Copy link, on a public video. vm.tiktok.com and vt.tiktok.com short links work.'),
         ('Paste up to 33 links', 'Add each video, or paste a list into one field. Other public sites can share the batch.'),
         ('Download one ZIP', 'MP4 keeps the video without the TikTok watermark. MP3 keeps only the sound.')])

landing('/facebook-downloader/', 'Facebook downloader',
        'Facebook Video Downloader - FB Videos to MP4 (HD, Bulk)',
        'Facebook video downloader for public videos. Save a Facebook video as MP4 online. Paste up to 33 links and get one ZIP. No Facebook login.',
        'Facebook Video Downloader',
        'Save video from Facebook as MP4. Paste up to 33 public links into this FB video downloader and download one ZIP online.',
        """<h2>How to download a Facebook video online</h2>
<h3>Copy the video link</h3>
<p>Open a video or post that anyone can watch without signing in. Tap Share, then Copy link. A facebook.com address and an fb.watch short link both work when they point at a public post. A profile, a Page home, or a group wall is not one video. If Facebook only shows the video after you log in, this page cannot see it either.</p>
<h3>Paste up to 33 links</h3>
<p>Press Add link for each post, or paste several links into one field and they split into rows. Facebook links can sit next to YouTube or Instagram links. The <a href="/">home page</a> uses the same rows. The download runs in the browser. There is nothing to install and no account on this site.</p>
<h3>Save one ZIP</h3>
<p>Leave Auto selected, or choose Video (MP4), then press Download. Your browser saves one ZIP, usually in Downloads. On an iPhone it opens through Files. If a browser plays a single file instead of saving it, use the ZIP, which is a file save. A link that fails is listed in failures.txt. The other links still finish.</p>
<h2>Facebook to MP4</h2>
<p>A public video becomes one MP4. When Facebook splits picture and sound, the server joins them into one file before the ZIP is built, so the file plays in a normal player. Choose Audio (MP3) first if you only want the sound, saved at 192 kbps. The <a href="/facebook-to-mp3/">Facebook to MP3</a> page is the same box, with notes for a sound-only batch. A public photo post stays pictures when you leave Auto selected. The <a href="/facebook-photo-downloader/">Facebook photo downloader</a> covers still posts. Choosing MP3 skips those pictures.</p>
<h2>HD, and the 720p cap</h2>
<p>People look for a Facebook video downloader HD. This page saves one file per video: the HD copy when Facebook offers a public HD file, otherwise the SD copy. It does not save both. The quality menu goes up to 720p, and you can pick 480p or 360p for a smaller file. A video longer than 60 minutes is refused. That is the same cap as the rest of this site. There is no 1080p or 4K choice.</p>
<h2>Facebook Reels</h2>
<p>A public Reel is a video too. facebook.com/reel/… and fb.watch links that point at a public Reel work in this box. The <a href="/facebook-reels-downloader/">Facebook Reels downloader</a> uses the same tool, with notes for Reel links. You still paste each Reel you want. A profile is not a list of every Reel on that profile.</p>
<h2>An FB downloader for a list</h2>
<p>If you were looking for an FB downloader, this is that page for public videos. A one-link tool makes you repeat the paste for every video. Here you save video from Facebook in a batch of up to 33, one ZIP. About 120 links per hour are allowed from one address, and one batch can be about 1 GB. A link Facebook blocks is marked with the reason, often because the server is not logged in. The other links still finish, and failures.txt records the misses.</p>
<p>Facebook frequently refuses data-center addresses. That is a real limit. When it happens you will see it on the row. Waiting and trying that link again sometimes helps. Sending a Facebook password will not, because this site never asks for one and would not use it.</p>
<h2>On a phone and on a computer</h2>
<p>In the Facebook app, open the public video, use Share, then Copy link. On a computer, copy the facebook.com or fb.watch address from the bar. Paste it here in Chrome, Safari, Firefox, or Edge. Nothing to install. Android and a computer usually save the ZIP in Downloads. On iPhone, open it in Files, then move the MP4 into Photos if you want it in the camera roll.</p>
<h2>What this Facebook downloader does not do</h2>
<p>It does not download private videos, videos in private groups, or friends-only posts. It does not include a private-video mode that depends on you being logged into Facebook in another tab. It does not download Stories. It does not claim a live video that never published a file. It does not repair a video that Facebook published with the sound removed. If a public video still fails, the row says why, and the rest of the batch continues.</p>""",
        [('How do I download a Facebook video?', 'Copy the link of a public video, paste it here with any other public links, and download one ZIP of MP4 files.'),
         ('How do I save video from Facebook as MP4?', 'Auto or Video (MP4) saves each public video as one MP4. Picture and sound are joined when Facebook splits them.'),
         ('Can I use this FB video downloader on a phone?', 'Yes. Chrome, Safari, Firefox, or Edge on Android and iPhone. The download is online. Nothing to install.'),
         ('Is there an HD download?', 'The page saves the HD file when Facebook offers a public HD file, otherwise the SD file. The quality menu stops at 720p. 1080p and 4K are not choices here.'),
         ('Where is the video saved?', 'Your browser saves one ZIP, usually in Downloads. On iPhone, use Files, then move the MP4 into Photos if you want it in the camera roll.'),
         ('Why does a video play instead of download?', 'Some browsers open a media file. Use the ZIP, which is a file save. If a single file opens in a tab, use the browser save command.'),
         ('Can I download private Facebook videos?', 'No. There is no private-video mode. If the video needs a Facebook login, it is skipped.'),
         ('Can I download Facebook Reels?', 'Yes, when the Reel is public. facebook.com/reel and fb.watch links work. The Facebook Reels downloader uses this same box.'),
         ('Can I download Facebook photos?', 'Yes, when the photo post is public. Leave Auto selected so pictures are kept.'),
         ('Does Facebook Live work?', 'This page does not claim a live video that never published a file. Use a public video that has already been posted as a normal video.'),
         ('Do you store the videos?', 'Files the server has to hold are deleted about an hour after the ZIP is ready. This site does not keep a library of Facebook videos.'),
         ('Why was my link blocked?', 'Facebook often refuses visitors that are not logged in, especially from a data-center address. The reason is written on that row. The other links still finish.')],
        [('Copy the Facebook link', 'Use Share on a public post, then Copy link. facebook.com and fb.watch links both work when the post is public.'),
         ('Paste up to 33 links', 'Facebook links can share a batch with other sites. A Reel can sit in the same list.'),
         ('Download the ZIP', 'Public videos become MP4. Public photos stay pictures in Auto mode. MP3 keeps only the sound.')])

landing('/facebook-reels-downloader/', 'Facebook Reels downloader',
        'Facebook Reels Downloader - Download Reels as MP4',
        'Download public Facebook Reels as MP4, or the sound as MP3. Paste up to 33 reel links, including fb.watch, and save one ZIP. No login.',
        'Facebook Reels Downloader',
        'Download public Facebook Reels as MP4. Paste up to 33 reel links and save one ZIP. Choose MP3 if you only want the sound.',
        """<h2>How to download a Facebook Reel</h2>
<h3>Copy the Reel link</h3>
<p>Open a Reel that anyone can watch without signing in. Tap Share, then Copy link. A facebook.com/reel/… address is the one this page expects. An fb.watch short link works too, when it points at a public Reel or video. A profile, a Page home, or a group wall is not a single Reel.</p>
<h3>Paste up to 33 links</h3>
<p>Press Add link for each Reel, or paste several links into one field and they split into rows. The counter stops at 33. You can put public Facebook videos next to Reels, or mix in a YouTube or Instagram link. The <a href="/facebook-downloader/">Facebook video downloader</a> and the <a href="/">home page</a> use the same rows.</p>
<h3>Save one ZIP of MP4 files</h3>
<p>Leave Auto selected, or choose Video (MP4), then press Download. Each public Reel becomes one MP4. Choose Audio (MP3) first if you only want the sound, saved at 192 kbps. When the rows finish, your browser saves one ZIP, usually in Downloads. On an iPhone it opens through Files.</p>
<h2>Public Reels, as MP4</h2>
<p>A Facebook Reel is a short public video. This downloader asks Facebook for that video and keeps one file: the HD copy when Facebook offers a public HD file, otherwise the SD copy. It does not save both. When Facebook splits picture and sound, the server joins them into one MP4 before the ZIP is built.</p>
<p>The quality menu on this page goes up to 720p, and you can pick 480p or 360p for a smaller file. A Reel longer than 60 minutes is refused. That is the same cap as the rest of this site, not a promise of the original upload.</p>
<h2>Convert a Facebook Reel to MP4 or MP3</h2>
<p>Video (MP4) is the normal result. Audio (MP3) keeps the soundtrack and drops the picture. There is no separate converter to install. Set the format, then press Download. Photo posts have no soundtrack in MP3 mode; use Auto on the <a href="/facebook-photo-downloader/">Facebook photo downloader</a> if the list also has pictures.</p>
<h2>Many Reels, one ZIP</h2>
<p>A one-link saver makes you repeat the paste for every Reel. Here the list is one job. A Reel Facebook hides from logged-out visitors is marked on its row. The other links still finish, and failures.txt inside the ZIP lists what was skipped.</p>
<p>Facebook often refuses a data-center address. When that happens the row says so. Waiting and retrying that link sometimes helps. Sending a Facebook password will not, because this site never asks for one and would not use it.</p>
<h2>On a phone and on a computer</h2>
<p>In the Facebook app, open the public Reel, use Share, then Copy link. On a computer, copy the facebook.com/reel or fb.watch address from the bar. Paste it on this page in Chrome, Firefox, Safari, or Edge. Nothing to install. Android and a computer usually save the ZIP in Downloads. On iPhone, open it in Files, then move the MP4 into Photos if you want it in the camera roll.</p>
<h2>What this Facebook Reels downloader does not do</h2>
<p>It saves public Reels only. It does not download Facebook Stories. It does not open friends-only Reels, private groups, or a Reel that Facebook shows only after a login. It does not claim a live video that never published a file. It does not crawl a profile: you paste each Reel you want. If a public Reel still fails, the row gives the reason and the rest of the batch continues.</p>""",
        [('How do I download a Facebook Reel?', 'Copy the link of a public Reel, paste it here with any other public links, and download one ZIP.'),
         ('Can I convert Facebook Reels to MP4?', 'Yes. Auto or Video (MP4) saves each public Reel as one MP4 file.'),
         ('Can I save only the sound?', 'Yes. Choose Audio (MP3) before you press Download. The sound is saved at 192 kbps.'),
         ('Do fb.watch links work?', 'Yes, when the short link points at a public Reel or video. facebook.com/reel/… links work the same way.'),
         ('Can I download a private Reel?', 'No. If Facebook asks you to log in before the Reel plays, this page cannot see it either.'),
         ('Does it download Facebook Stories?', 'No. Stories are not supported.'),
         ('How many Reels at once?', 'Up to 33 on this page, in one ZIP, and about 120 links per hour from one address.'),
         ('Why was a Reel blocked?', 'Facebook often refuses visitors that are not logged in, especially from a data-center address. The reason is on that row. The other Reels still finish.'),
         ('Where is the file saved?', 'Your browser saves one ZIP, usually in Downloads. On iPhone, use Files.')],
        [('Copy the Reel link', 'Use Share on a public Reel, then Copy link. facebook.com/reel and fb.watch links both work when the Reel is public.'),
         ('Paste up to 33 links', 'Add each Reel, or paste a list into one field. Other public sites can share the batch.'),
         ('Download one ZIP', 'MP4 keeps the video. MP3 keeps only the sound.')])

landing('/twitter-downloader/', 'Twitter video downloader',
        'Twitter Video Downloader | Twitter Media Downloader',
        'Twitter video downloader and Twitter media downloader. Videos, images, and GIFs as MP4. Up to 33 links, one ZIP. Free, no login.',
        'Twitter Video Downloader',
        'Save videos, images, and GIFs from public Twitter and X posts. This Twitter media downloader takes up to 33 links and returns one ZIP.',
        """<h2>How to save media from Twitter</h2>
<h3>Copy the post link</h3>
<p>Open the post on X, the site that used to be called Twitter. Tap Share, then Copy link. Both x.com and twitter.com addresses work. Copy each post you want. A text-only post has nothing to save.</p>
<h3>Paste the list</h3>
<p>Press Add link for each post, or paste several links into one field and they split into rows. This Twitter downloader stops at 33. Leave Auto selected so a video, a GIF, and any images on the post are all kept.</p>
<h3>Download the ZIP</h3>
<p>Press Download. A public video becomes an MP4, up to 720p on this page (360p when the video is over 10 minutes). Images become pictures, one file each. A GIF becomes a short looping MP4. Choose Audio (MP3) if you only want the sound of a video. Your browser saves one ZIP.</p>
<h2>Twitter media downloader: videos, images, and GIFs</h2>
<p>A Twitter video downloader, an X video downloader, and an X downloader are the same job on this page: one public post. X and Twitter addresses can share a list. A link you copied on twitter.com and a link you copy today on x.com both point at a post. A video is an ordinary MP4. Pictures are image files. A GIF is the short silent video X already stores, saved here as MP4, not as a .gif file. This is a bulk save: up to 33 posts, one ZIP, not a separate download for every status.</p>
<p>When X splits picture and sound, the server joins them into one file. Choose Audio (MP3) only when you want the sound of a video and not the pictures. The <a href="/twitter-photo-downloader/">X photo downloader</a> is the same box with notes for still images. The <a href="/twitter-gif-downloader/">Twitter GIF downloader</a> has the notes for GIFs. Protected accounts and posts that only appear when you are logged in cannot be saved.</p>
<h2>Several posts, one ZIP</h2>
<p>Paste the posts you actually need, not a whole profile. This page does not crawl an account or a search. It saves the posts whose links you pasted. A failed post is listed in failures.txt, and the others still finish. Videos longer than 60 minutes are refused on this page. There is no 1080p or 4K choice.</p>
<h2>Phone and computer</h2>
<p>Copy the link in X, then paste it in your browser on this page. No extension and no account on this site. The same steps work on a computer from x.com or twitter.com. On Android and a computer the ZIP usually lands in Downloads. On iPhone, open it in Files.</p>
<h2>What this page does not do</h2>
<p>It does not log in to X. It does not open protected accounts. It does not download a profile from one link. It does not promise a taller file than the public post already offers. The cap on this page is 720p (360p over 10 minutes) and up to 60 minutes.</p>""",
        [('How do I save videos from Twitter?', 'Copy the link of a public post on X or Twitter, paste up to 33 links, and download one ZIP. Videos and GIFs are MP4. Images stay pictures when Auto is selected.'),
         ('What does this Twitter media downloader save?', 'Public videos as MP4, images as picture files, and GIFs as short looping MP4 files. A text-only post has nothing to save.'),
         ('Does it work with X and Twitter links?', 'Yes. This X video downloader accepts x.com and twitter.com links to a public post.'),
         ('Is the file MP4?', 'Yes for a public video and for a GIF. Choose Audio (MP3) if you only want the sound of a video. Auto also keeps pictures when the post has them.'),
         ('Can I save images from a post?', 'Yes. Auto mode saves the pictures as well as a video or a GIF when the post has them.'),
         ('What if the post has no video?', 'An image post still saves the pictures. A text-only post has nothing to download.'),
         ('Can I download a whole profile?', 'No. Paste each public post. A profile link is not expanded.'),
         ('Can I download protected accounts?', 'No. The site never logs in.'),
         ('How many links?', 'Up to 33, in one ZIP. About 120 links per hour from one address.'),
         ('Where is the file saved?', 'Your browser saves the ZIP, usually in Downloads. On iPhone, use Files.')],
        [('Copy the post link', 'Tap Share on the X or Twitter post, then Copy link.'),
         ('Paste up to 33 links', 'x.com and twitter.com links both work. A profile link is not enough.'),
         ('Download one ZIP', 'Auto keeps the video, the images, or both. MP4 is the video file.')])

landing('/twitter-gif-downloader/', 'Twitter GIF downloader',
        'Twitter GIF Downloader - Save X GIFs as MP4',
        'Twitter GIF downloader for public X posts. Paste up to 33 tweet links and save each GIF as a looping MP4 in one ZIP. No login, no app.',
        'Twitter GIF Downloader',
        'Download GIFs from tweets. Paste the link of a public X post with a GIF and save it as a small looping MP4. Up to 33 links, one ZIP.',
        """<h2>How to download a GIF from a tweet</h2>
<h3>Copy the post link</h3>
<p>Open the post that holds the GIF on X, the site that used to be called Twitter. Press Share, then Copy link. Both x.com and twitter.com addresses work. Use the link of the post itself, not the link of the account.</p>
<h3>Paste the link</h3>
<p>Press Add link for each post, or paste several links into one field and they split into rows. This Twitter GIF downloader stops at 33. Leave the format on Auto.</p>
<h3>Download</h3>
<p>Press Download. Each GIF is saved as an MP4 file, and your browser saves one ZIP with all of them. Open the ZIP and play the files; they loop the way the GIF did on X.</p>
<h2>Why the file is an MP4 and not a .gif</h2>
<p>When someone attaches a GIF to a post, X does not keep a .gif file. It turns the GIF into a short looping video with no sound, and that video is the file this page saves. The picture is the same, the file is much smaller than a real GIF, and it plays in any phone gallery, video player, or editor. If you need a real .gif for a chat app or a website, open the MP4 in any video-to-GIF converter.</p>
<h2>Download many GIFs at once</h2>
<p>Most tools take one tweet at a time. Here you paste every post you need, up to 33 links, and press Download once. A post that has no GIF or video is listed as failed with the message that nothing was found to download, and the other posts still finish. The reasons are also copied into failures.txt in the ZIP.</p>
<h2>GIFs, videos, and pictures on the same post</h2>
<p>The same box saves videos and images from X. A post with a normal video becomes an MP4 up to 720p. A post with pictures is saved as picture files. See the <a href="/twitter-downloader/">Twitter video downloader</a> and the <a href="/twitter-photo-downloader/">X photo downloader</a> if you want those instead of a GIF.</p>
<h2>Phone and computer</h2>
<p>Copy the link in the X app, then paste it in your browser on this page. No extension, no app, and no account on this site. On an Android phone or a computer the ZIP usually lands in Downloads. On an iPhone, open it in Files.</p>
<h2>What this page does not do</h2>
<p>It does not log in to X, so GIFs in protected accounts, or in posts that show only when you are signed in, cannot be saved. It does not crawl a profile or a search for GIFs; it saves the posts whose links you paste. Save a GIF only when you made it or have the right to reuse it.</p>""",
        [('How do I download a GIF from Twitter?', 'Copy the link of the public post that has the GIF, paste it here, and press Download. The GIF is saved as a looping MP4 inside a ZIP.'),
         ('Why is the GIF an MP4?', 'X stores every GIF as a short looping video with no sound. This page saves that video, so the file is an MP4, not a .gif.'),
         ('Can I turn the MP4 into a .gif file?', 'Yes. Open the MP4 in any video-to-GIF converter. This page only downloads the file X serves.'),
         ('Do x.com and twitter.com links both work?', 'Yes. Either form of a public post link is accepted.'),
         ('Can I download several GIFs at once?', 'Yes. Paste up to 33 post links and download one ZIP. About 120 links per hour are allowed from one address.'),
         ('Do I need a Twitter or X account?', 'No. Only GIFs in public posts that open without a login can be saved.'),
         ('What if the post has no GIF?', 'That row shows that nothing was found to download. A text-only post has no file, and the other links still finish.'),
         ('Where is the file saved?', 'Your browser saves one ZIP, usually in Downloads. On iPhone, use Files.')],
        [('Copy the post link', 'Open the post with the GIF on X, press Share, then Copy link.'),
         ('Paste up to 33 links', 'x.com and twitter.com links both work. An account link is not enough.'),
         ('Download one ZIP', 'Each GIF is saved as a looping MP4 file.')])

landing('/soundcloud-downloader/', 'SoundCloud downloader',
        'SoundCloud Downloader - SoundCloud to MP3 in Bulk',
        'SoundCloud to MP3 for public tracks you may save. Paste up to 33 SoundCloud links, choose Audio (MP3), and get one ZIP. No account, no app.',
        'SoundCloud Downloader',
        'Convert SoundCloud tracks to MP3. Paste up to 33 public track links, choose Audio (MP3), and save one ZIP. Only for audio you have the right to save.',
        """<h2>How to convert SoundCloud to MP3</h2>
<h3>Copy the track link</h3>
<p>Open the public track on soundcloud.com or in the SoundCloud app, press Share, then Copy link. The address looks like soundcloud.com/artist/track-name. Copy one link for each track you want.</p>
<h3>Paste the links and choose Audio (MP3)</h3>
<p>Press Add link for each track, or paste several links into one field and they split into rows. Open the format menu in the box above and pick Audio (MP3). The box stops at 33 links.</p>
<h3>Download one ZIP</h3>
<p>Press Download. Each track is saved as a 192 kbps MP3 named after the track, and your browser saves one ZIP. On a computer or Android it usually lands in Downloads. On an iPhone, open it in Files.</p>
<h2>What this page is for</h2>
<p>SoundCloud is full of work that belongs to the artist. Use this page for your own uploads, for tracks whose artist allows downloading or reuse, such as a Creative Commons licence or a free download, and for audio you otherwise have permission to keep. Saving a track does not give you the right to re-upload or sell it. See the <a href="/terms/">terms</a>.</p>
<h2>Many tracks, one ZIP</h2>
<p>Most SoundCloud converters take one link at a time. Here you paste every track you need and press Download once. A track that fails does not stop the others. The reason appears on that row and in failures.txt inside the ZIP. You can also mix SoundCloud links with YouTube, TikTok, or other public links in the same list; the <a href="/mp3-downloader/">MP3 downloader</a> and the <a href="/youtube-to-mp3/">YouTube to MP3</a> page use the same box.</p>
<h2>Limits you should know</h2>
<ul>
<li>A track longer than 60 minutes is refused on its row, so a very long DJ mix will not convert here.</li>
<li>Private tracks and anything that needs a SoundCloud login cannot be saved, because this site never logs in.</li>
<li>This page is for track links. Paste one link per track, up to 33 at a time.</li>
<li>The MP3 is made from the audio SoundCloud serves for the public track. A track that SoundCloud plays only as a short preview for visitors who are not signed in may give only that preview.</li>
</ul>
<h2>Phone and computer</h2>
<p>Copy the link in the SoundCloud app, then paste it in your browser on this page. There is no extension and no account on this site.</p>""",
        [('How do I convert SoundCloud to MP3?', 'Copy the link of a public track, paste it here, set the format to Audio (MP3), and press Download. You get a 192 kbps MP3 inside a ZIP.'),
         ('Is it legal to download from SoundCloud?', 'Only for audio you made or have permission to keep, such as your own uploads or tracks that the artist allows to be downloaded or reused. Respect the licence and the artist.'),
         ('Can I download many tracks at once?', 'Yes. Paste up to 33 track links and download one ZIP. About 120 links per hour are allowed from one address.'),
         ('What is the MP3 quality?', '192 kbps. It is made from the audio SoundCloud serves for the track.'),
         ('Why did a long track fail?', 'Audio longer than 60 minutes is refused on its row. The other links still finish.'),
         ('Can I download private tracks?', 'No. The site never logs in to SoundCloud, so private tracks and tracks that need a login cannot be saved.'),
         ('Do I need a SoundCloud account or an app?', 'No account and no app. It runs in your browser.'),
         ('Where is the file saved?', 'Your browser saves one ZIP, usually in Downloads. On iPhone, use Files.')],
        [('Copy the track link', 'Press Share, then Copy link, on a public SoundCloud track.'),
         ('Paste links and choose Audio (MP3)', 'Add up to 33 links and set the format to Audio (MP3).'),
         ('Download one ZIP', 'Each track is saved as a 192 kbps MP3 file.')])

landing('/pinterest-downloader/', 'Pinterest downloader',
        'Pinterest Downloader: Save Pin Images and Videos',
        'Pinterest downloader for images, photos and videos. Paste up to 33 public pin or pin.it links and save them all in one ZIP. No login.',
        'Pinterest Downloader for Images and Videos',
        'Download Pinterest images, photos, and videos from public pins. Paste up to 33 pin links and save one ZIP, with no Pinterest account.',
        """<h2>How to download from Pinterest</h2>
<h3>Copy the pin link</h3>
<p>Open the pin in the Pinterest app or on pinterest.com, press Share, and choose Copy link. A full pinterest.com/pin address and a short pin.it link both work. Copy every pin you want before you come back here.</p>
<h3>Paste your pins</h3>
<p>Press Add link for each pin, or paste several links into one field and they split into rows. The counter stops at 33. Leave the format on Auto, so a picture pin and a video pin can share the same list.</p>
<h3>Download the ZIP</h3>
<p>Press Download. When the rows finish, your browser saves one ZIP with a file for every pin that worked, and a short failure report for the ones that did not.</p>
<h2>Download Pinterest images and photos</h2>
<p>A picture pin is saved as an image file, the one Pinterest serves for that pin, so it opens in any gallery or editor. A carousel pin is saved as one picture per slide, in order. This page saves the media on the pin, not a screenshot of the Pinterest page, so there is no frame, button, or comment around the picture. The <a href="/pinterest-image-downloader/">Pinterest image downloader</a> has the steps for still photos and carousels. It uses the same box.</p>
<h2>Download a Pinterest video</h2>
<p>A pin with a public video becomes an MP4, up to 720p (360p over 10 minutes) and up to 60 minutes. You do not need the Pinterest app or an extension to save it. If you mostly collect video pins, the <a href="/pinterest-video-downloader/">Pinterest video downloader</a> page has notes for that case; it uses the same box.</p>
<h2>A whole list of pins in one go</h2>
<p>Most Pinterest downloaders take one pin at a time. Here you paste the pins you need, up to 33 links, and press Download once. One pin that fails does not stop the others. This page saves the pins whose links you paste. It does not crawl a board or a profile for you.</p>
<h2>Phone and computer</h2>
<p>Use Pinterest to copy the link, then this page in your browser to download. On an Android phone or a computer the ZIP usually lands in Downloads. On an iPhone, open it in Files. There is no extension on either device and no account on this site.</p>
<h2>What this page does not do</h2>
<p>It does not log in to Pinterest, so private boards, secret pins, and pins that Pinterest shows only to signed-in visitors cannot be saved. If a pin is removed or private, that row shows the reason and the rest of the list still finishes. The <a href="/how-to/pinterest/">bulk Pinterest guide</a> walks through a long list step by step.</p>""",
        [('How do I download a Pinterest image?', 'Copy the link of a public pin, paste it here, and press Download. A picture pin is saved as an image file in a ZIP.'),
         ('Can I download a Pinterest video?', 'Yes, when the pin has a public video. It is saved as MP4 up to 720p.'),
         ('Are carousel pins supported?', 'Yes. Each public slide is its own picture.'),
         ('Do I need a Pinterest account?', 'No. Only pins that open without a login can be saved.'),
         ('Do short pin.it links work?', 'Yes. So do full pinterest.com/pin links.'),
         ('Can I download a whole board?', 'No. Paste the pins you want, one link each, up to 33 at a time. A board link is not a list of files.'),
         ('How many pins at once?', 'Up to 33, in one ZIP. About 120 links per hour are allowed from one address.'),
         ('Where are the files saved?', 'Your browser saves one ZIP, usually in Downloads. On iPhone, use Files.')],
        [('Copy the pin link', 'Press Share, then Copy link. pin.it links are fine.'),
         ('Paste up to 33 pins', 'Add each link, or paste a list into one field.'),
         ('Download the ZIP', 'Auto saves pictures and videos together.')])

landing('/reddit-downloader/', 'Reddit downloader',
        'Reddit Video Downloader - Save Public Videos and Galleries',
        'Reddit downloader for public videos, images, and galleries. Paste up to 33 post links and save one ZIP of MP4 files and pictures.',
        'Reddit Video Downloader',
        'Download public Reddit videos as MP4 and galleries as pictures. Paste up to 33 post links and save one ZIP.',
        """<h2>How to download a Reddit video</h2>
<h3>Copy the post link</h3>
<p>Open the post, tap Share, and copy the link. A v.redd.it video and a normal reddit.com post link are both accepted when the post is public.</p>
<h3>Paste the posts</h3>
<p>Paste up to 33 links. Image posts and video posts can share the list if Auto is selected.</p>
<h3>Download the ZIP</h3>
<p>A hosted video becomes an MP4, up to 720p. Reddit often splits picture and sound. Those are joined into one file. A gallery becomes one picture per image. Your browser saves one ZIP.</p>
<h2>Videos and galleries</h2>
<p>This page saves media hosted on the public post. It does not log in, so a private subreddit and a post Reddit hides from logged-out visitors are skipped. Some data-center addresses are blocked by Reddit entirely. The row shows that error, and the other links continue.</p>
<h2>Phone and computer</h2>
<p>Copy the link in Reddit, then paste it here in a browser. No extension.</p>""",
        [('Can I download Reddit videos?', 'Yes, when the post has a public video and Reddit does not block the server. Picture and sound are joined into one MP4.'),
         ('Do galleries work?', 'Yes. Each image in a public gallery is saved.'),
         ('Do I need a Reddit account?', 'No.'),
         ('Why do some posts fail?', 'The post may be private, or Reddit may be blocking the server address. The reason is on that row.'),
         ('How many links?', 'Up to 33, in one ZIP.'),
         ('Where is the ZIP saved?', 'Your browser saves it, usually in Downloads.')],
        [('Copy the post link', 'Use Share on the Reddit post.'),
         ('Paste up to 33 links', 'Videos and image posts can share a batch.'),
         ('Download the ZIP', 'Auto keeps videos and images.')])

landing('/vimeo-downloader/', 'Vimeo downloader',
        'Vimeo Video Downloader - Public Videos to MP4',
        'Vimeo downloader for public videos. Paste up to 33 links and save MP4 up to 720p, or MP3, in one ZIP. Private videos are skipped.',
        'Vimeo Video Downloader',
        'Download public Vimeo videos as MP4 or MP3. Paste up to 33 links and save one ZIP.',
        """<h2>How to download a Vimeo video</h2>
<h3>Copy the link</h3>
<p>On the video, use Share, then Copy link. The video has to be playable without a Vimeo login.</p>
<h3>Paste the list</h3>
<p>Paste up to 33 links. Choose Video (MP4) or Audio (MP3).</p>
<h3>Download</h3>
<p>Each public video is an MP4 up to 720p (360p over 10 minutes) and up to 60 minutes, or an MP3 if you chose audio. The ZIP is saved by your browser.</p>
<h2>Public videos only</h2>
<p>Password-protected videos and videos that require a Vimeo account are skipped. This page saves video, not a still frame from the player. It does not log in.</p>
<h2>A list, one ZIP</h2>
<p>Paste every public video you need. One failure does not stop the batch.</p>""",
        [('Can I download a private Vimeo video?', 'No. Only videos anyone can play without logging in.'),
         ('Is there an MP3 option?', 'Yes. Choose Audio (MP3).'),
         ('How many at once?', 'Up to 33 links, in one ZIP.'),
         ('What quality?', 'Up to 720p (360p over 10 minutes), and up to 60 minutes, on this page.'),
         ('Do I need an extension?', 'No.'),
         ('Where is the file saved?', 'Your browser saves one ZIP.')],
        [('Copy the Vimeo link', 'Use Share, then Copy link.'),
         ('Paste the list', 'Up to 33 public videos.'),
         ('Choose MP4 or MP3', 'Then download one ZIP.')])

landing('/dailymotion-downloader/', 'Dailymotion downloader',
        'Dailymotion Video Downloader - Save Public Videos as MP4',
        'Dailymotion downloader for public videos. Paste up to 33 links and save MP4 up to 720p, or MP3, in one ZIP.',
        'Dailymotion Video Downloader',
        'Download public Dailymotion videos as MP4 or MP3. Paste up to 33 links and save one ZIP.',
        """<h2>How to download a Dailymotion video</h2>
<h3>Copy the link</h3>
<p>Use Share on the video, then Copy link.</p>
<h3>Add each link</h3>
<p>Press Add link for each video, or paste several links into one field. Choose MP4 or MP3.</p>
<h3>Download the ZIP</h3>
<p>When Dailymotion splits picture and sound, they are joined into one MP4. This page stops at 720p (360p over 10 minutes) and up to 60 minutes. Your browser saves one ZIP.</p>
<h2>Public videos</h2>
<p>Private videos, and videos limited to a country or an age check that needs a login, may fail. The reason is on that row. This page saves the video, not a still image from the player. It does not log in.</p>
<h2>Several videos at once</h2>
<p>The list is one batch. A failed link is reported, and the videos that worked are in the ZIP.</p>""",
        [('Can I save Dailymotion as MP4?', 'Yes. Leave Auto selected or choose Video (MP4), up to 720p.'),
         ('Can I save MP3?', 'Yes. Choose Audio (MP3).'),
         ('What about age-restricted videos?', 'If Dailymotion requires a login, the video cannot be saved.'),
         ('How many links?', 'Up to 33 on this page, in one ZIP.'),
         ('Do I need software?', 'No. Use this page in a browser.'),
         ('Where is the ZIP saved?', 'Your browser saves it, usually in Downloads.')],
        [('Copy the video link', 'Use Share on Dailymotion, then Copy link.'),
         ('Paste up to 33 links', 'One per line.'),
         ('Download', 'Pick MP4 or MP3 and save one ZIP.')])

# ------------------------------------------------------------------ legal
page('/privacy/', 'Privacy | Bulk Media Downloader', 'What Bulk Media Downloader stores: links for the download, an in-memory rate limit, and files for about an hour.',
     'Privacy', f"""<h1>Privacy</h1><div class="prose">
<p>Updated {LEGAL_UPDATED}.</p>
<h2>Downloading on this website</h2>
<p>When you press Download, the links you pasted are sent to our download server, which runs in the EU on a server rented from Hetzner. If that server cannot be reached, the page can fall back to a backup server hosted by Railway. The server fetches the public posts and prepares one ZIP. The files and the ZIP are deleted about one hour after the ZIP is ready. Your IP address is kept only in memory, to limit how many links one visitor can send per hour. It is not written to a log or a database. We look up the country from that address with a free offline database (IP to Country Lite by <a href="https://db-ip.com">DB-IP</a>, Creative Commons Attribution 4.0) and then store only the two-letter country code, together with the browser language. We do not store the raw IP address or the raw browser identifier. We also record the site the link came from (for example TikTok or YouTube), whether the file was a video, a photo or MP3, its length and size, whether the download succeeded and a general reason if it failed, how many seconds it took, and how much data went through our proxy. To see how many people come back, the page saves a random number in this browser (in local storage, not a cookie). That number is not your name and is not tied to your IP address. We store it with the date we first saw it. Download logs are kept for about 14 days. We do not keep an account of the links you pasted, and the job itself disappears when the server restarts or the hour is up.</p>
<p>If a human-check is turned on (Cloudflare Turnstile), the page loads Cloudflare's script and the server asks Cloudflare whether the check succeeded. That is off unless the operator sets it up. Turnstile uses its own cookies according to Cloudflare's policy.</p>
<h2>This website</h2>
<p>The pages are hosted on GitHub Pages. No ad network is loaded on these pages today, and no advertisement slots are shown. If ads are turned back on later (for example Adsterra banners), that network can set its own cookies after you accept, and the slots would be labelled Advertisement. GitHub, Hetzner and Railway may log technical data such as IP addresses to run and protect their services.</p>
<h2>Analytics</h2>
<p>Google Analytics 4 can run on these pages. It stays off until you press Accept on the cookie bar. Until then, analytics storage and advertising storage are denied in Google Consent Mode. Press Reject and they stay denied. Nothing is sent to Google Analytics before Accept.</p>
<p>After you accept, Google Analytics receives the pages you open, a general location, the browser and device type, and the site that linked you here. Google processes that data for us so we can see which pages are used. Google Analytics 4 does not give us your full IP address. We do not use it to sell a profile of you.</p>
<p>The choice is saved in this browser only. Cookie settings in the footer opens the bar again. Press Reject there to withdraw consent. You can also block googletagmanager.com in your browser.</p>
<h2>Payments</h2>
<p>Nothing is sold on this website. There is no account, no sign-in, and no payment.</p>
</div>""", crumb='Privacy')

page('/terms/', 'Terms of use | Bulk Media Downloader', 'Terms of use: download only content you have the rights to. Bulk Media Downloader is provided as it is.',
     'Terms of use', f"""<h1>Terms of use</h1><div class="prose">
<p>Updated {LEGAL_UPDATED}.</p>
<p>{NAME} is a website. It is provided as it is, without any warranty. We are not liable for any damage from using it, as far as the law allows.</p>
<p>You may download only content you created, or content that is freely licensed so that you have the right to save it. You must follow the terms of the sites you download from. You are responsible for what you download and what you do with it. Do not use {NAME} to infringe anyone's copyright or other rights.</p>
<p>The website is a convenience for small batches of public links: up to 33 at once, video up to 720p, and a limit on length and size. Auto also saves photos from posts and carousels when the site provides them. A link that fails does not cancel the others. Files are deleted from the server about one hour after the ZIP is ready. We can refuse or slow a visitor who sends too many links.</p>
<p>The website is free. There is nothing to buy.</p>
<p>{NAME} is not affiliated with, endorsed by or sponsored by Instagram, Meta, TikTok, ByteDance, YouTube, Google, X, Pinterest or Reddit. Their names are trademarks of their owners and are used only to say which links the site can read.</p>
<p>The software includes open-source components (yt-dlp, gallery-dl, FFmpeg, Deno, Python and others) under their own licenses; see NOTICE.txt.</p>
</div>""", crumb='Terms')



HOWTOS = [
    ('youtube', 'YouTube', '/youtube-downloader/',
     'public videos and Shorts as MP4, or the sound as MP3',
     'On YouTube, open the video or Short, tap Share, then Copy link. A youtube.com/shorts link works.',
     'The page saves the video or the audio. It does not also save a still image from the player.'),
    ('instagram', 'Instagram', '/instagram-downloader/',
     'public Reels, video posts, single photos, and carousel slides',
     'On Instagram, open the Reel or post, tap the paper plane or the three dots, then Copy link.',
     'A video becomes an MP4. A photo becomes a picture. A carousel becomes one file per slide. Private accounts and Stories are skipped.'),
    ('tiktok', 'TikTok', '/tiktok-downloader/',
     'public videos as MP4, the sound as MP3, or a photo slideshow as pictures',
     'On TikTok, tap Share, then Copy link. Short vm.tiktok.com links work.',
     'The downloader saves the clean file TikTok serves to its player, without the TikTok watermark, and never the copy marked with the logo. If only the marked copy is available, you get an error for that link instead.'),
    ('facebook', 'Facebook', '/facebook-downloader/',
     'public videos as MP4 and public photo posts as pictures',
     'On Facebook, open a public video or photo post, tap Share, then Copy link.',
     'A video that only appears after you log in cannot be saved. This page does not log in and does not download Stories.'),
    ('x', 'X', '/twitter-downloader/',
     'public videos and images',
     'On X, open the post, tap Share, then Copy link. twitter.com and x.com links both work.',
     'Protected accounts and posts that only appear when you are logged in cannot be saved.'),
    ('pinterest', 'Pinterest', '/pinterest-downloader/',
     'public pins with a picture, a carousel, or a video',
     'On Pinterest, open the pin, tap Share, then Copy link.',
     'A picture pin is saved as an image. A video pin is saved as MP4 when Pinterest shows it without a login.'),
    ('reddit', 'Reddit', '/reddit-downloader/',
     'public videos, images, and galleries',
     'On Reddit, open the post, tap Share, then Copy link.',
     'A gallery becomes one picture per image. A video becomes MP4. Private communities are skipped.'),
    ('vimeo', 'Vimeo', '/vimeo-downloader/',
     'public videos as MP4 or MP3',
     'On Vimeo, open the video, use Share, then Copy link.',
     'The page saves the video or the audio. It does not also save a still image from the player. A video that requires a Vimeo login is skipped.'),
    ('dailymotion', 'Dailymotion', '/dailymotion-downloader/',
     'public videos as MP4 or MP3',
     'On Dailymotion, open the video, use Share, then Copy link.',
     'The page saves the video or the audio. It does not also save a still image from the player. Age-restricted videos that need a login are skipped.'),
    ('wikimedia', 'Wikimedia', '/wikimedia-downloader/',
     'public Wikimedia files, including Commons photos',
     'On Wikimedia Commons, open the file page and copy the page link.',
     'Auto mode saves the picture when the file is an image. A video file is saved as video. Use only files you have the right to keep.'),
    ('imgur', 'Imgur', '/imgur-downloader/',
     'public Imgur images, albums, and videos',
     'On Imgur, open the image or album and copy the link from the address bar.',
     'An album becomes one file per image. A video becomes MP4 when Imgur shows it without a login.'),
    ('flickr', 'Flickr', '/flickr-downloader/',
     'public Flickr photos',
     'On Flickr, open the photo and copy the page link.',
     'Auto mode saves the picture Flickr shows to visitors who are not logged in. Private photos are skipped.'),
]

HOWTO_LINKS = '<h2>How to download a list</h2><p>The steps are the same tool on this page. Each guide covers the steps, the limits, and common errors for that site.</p><ul class="related">' + ''.join(
    f'<li><a href="/how-to/{slug}/">How to download multiple {name} {"files" if slug in ("wikimedia", "imgur", "flickr") else "videos"} at once</a></li>'
    for slug, name, *_ in HOWTOS) + '</ul><p><a href="/faq/">Read the FAQ</a>.</p>'


def _howto_pages():
    for slug, name, downloader, saves, copy, extra in HOWTOS:
        noun = 'files' if slug in ('wikimedia', 'imgur', 'flickr') else 'videos'
        title = f'How to download multiple {name} {noun} at once'
        desc = f'How to download multiple {name} {noun} at once. Paste the links on Bulk Media Downloader and save one ZIP. {saves[0].upper() + saves[1:]}.'
        steps = [
            (f'Copy each {name} link', copy),
            ('Open the downloader', 'Go to the Bulk Media Downloader home page. Press Add link for each address, or paste several links into one field and they split into rows.'),
            ('Download one ZIP', 'Leave Auto selected, or pick MP4 or MP3. Press Download. Your browser saves one ZIP of the files that worked.'),
        ]
        body = f"""<h1>{title}</h1>
<p class="lead">{esc(saves[0].upper() + saves[1:])}. Use the <a href="/">downloader</a> on this website. Nothing to install.</p>
<ol class="steps">
  <li><h3>{esc(steps[0][0])}</h3>{esc(steps[0][1])}</li>
  <li><h3>{esc(steps[1][0])}</h3>{steps[1][1]} <a href="/">Open the downloader</a>.</li>
  <li><h3>{esc(steps[2][0])}</h3>{esc(steps[2][1])}</li>
</ol>
<div class="prose">
<p>{esc(extra)}</p>
<p>On this page a batch is up to 33 links, video is up to 720p, and a video longer than 60 minutes is refused. About 120 links per hour are allowed from one address, and one batch can be about 1 GB. Ads are currently off.</p>
<p>Download only content you created or have the right to save. The site does not log in, so private posts are skipped.</p>
<p>More on this site: <a href="{downloader}">{name} downloader</a>, <a href="/">bulk downloader</a>, <a href="/faq/">FAQ</a>, <a href="/limits/">limits</a>.</p>
</div>"""
        page(f'/how-to/{slug}/', title, desc, title, body, crumb=name, howto=steps,
             canonical=f'{DOMAIN}/how-to/{slug}/')


def _faq_page():
    faq = [
        ('What does Bulk Media Downloader do?', 'It is a website that downloads a list of public links as one ZIP in your browser. Paste the links, press Download, and save the files that worked.'),
        ('Which sites can I use?', 'YouTube, Instagram, TikTok, Facebook, X, Pinterest, Reddit, Vimeo, Dailymotion, Wikimedia, Imgur, and Flickr. Other public links are accepted when the downloader can read them.'),
        ('Is it free?', 'Yes. This page allows 33 links at once, video up to 720p (360p over 10 minutes), and up to 60 minutes per video. Photos are saved as pictures when the site provides them.'),
        ('Does anything cost money?', 'No. Nothing is sold on this site. Everyone gets the same limits: 33 links at once, about 120 links per hour, about 1 GB per batch, video up to 720p (360p over 10 minutes) and up to 60 minutes.'),
        ('Are there ads?', 'Ads are currently off for every visitor.'),
        ('Do I need to install anything?', 'No. Open the downloader in a phone or computer browser.'),
        ('Can I download private posts?', 'No. The site does not log in. Stories and posts that only appear after a login are skipped.'),
        ('What am I allowed to download?', 'Only content you created or have the right to save. You are responsible for what you download.'),
        ('Where is the ZIP saved?', 'Your browser saves it, usually in Downloads. On an iPhone it opens through Files.'),
    ]
    links = ''.join(
        f'<li><a href="/how-to/{slug}/">How to download multiple {name} {"files" if slug in ("wikimedia", "imgur", "flickr") else "videos"} at once</a></li>'
        for slug, name, *_ in HOWTOS)
    body = f"""<h1>Frequently asked questions</h1>
<p class="lead">Short answers about the bulk downloader. The paste box below is the same tool as on the home page: add up to 33 public links and save one ZIP.</p>
{TOOL}
{LIMITS_TABLE}
<div class="prose">
<h2>Guides</h2>
<ul>{links}</ul>
<p>All limits are also on the <a href="/limits/">limits page</a>.</p>
</div>"""
    page('/faq/', 'FAQ | Bulk Media Downloader',
         'Answers about Bulk Media Downloader: supported sites, the limits (33 links at once, 120 an hour), formats, and where the ZIP is saved.',
         'Frequently asked questions', body, faq=faq, crumb='FAQ', tool=True,
         howto=[
             ('Paste the links', 'Add public YouTube, Instagram, TikTok, or other supported links, up to 33 on this page.'),
             ('Choose a format', 'Leave Auto selected for a mixed list, or pick MP4 or MP3.'),
             ('Download one ZIP', 'Press Download and keep the tab open until your browser saves the ZIP.'),
         ])


def _llms_text(full=False):
    lines = [
        '# Bulk Media Downloader',
        '',
        '> Paste public links in the browser and download the videos and photos as one ZIP. Free, with no account.',
        '',
        'Bulk Media Downloader is a website at https://bulkmediadownloader.com. There is nothing to install. You paste links from social sites. The server reads the public file address. Your browser saves one ZIP.',
        '',
        'Download only content you created or have the right to save. The site does not log in, so private posts and Stories are skipped.',
        '',
        '## Limits',
        '',
        '- Up to 33 links at once, about 120 links per hour from one address, about 1 GB per batch.',
        '- Video up to 720p (360p over 10 minutes), up to 60 minutes per video. Photos are saved as pictures when the site provides them.',
        '- Nothing is sold and there is no account. Ads are currently off for every visitor.',
        '',
        '## Platforms the downloader recognizes',
        '',
    ]
    for slug, name, downloader, saves, copy, extra in HOWTOS:
        lines.append(f'- {name}: {saves}.')
        if full:
            lines.append(f'  Copy: {copy} {extra}')
    lines += [
        '',
        '## Pages',
        '',
        '- [Downloader](https://bulkmediadownloader.com/): paste the links and save one ZIP.',
        '- [Limits](https://bulkmediadownloader.com/limits/): links per batch and per hour, quality, and length.',
        '- [FAQ](https://bulkmediadownloader.com/faq/): short answers.',
        '- [Terms](https://bulkmediadownloader.com/terms/): download only what you have the right to save.',
    ]
    for slug, name, *_ in HOWTOS:
        noun = 'files' if slug in ('wikimedia', 'imgur', 'flickr') else 'videos'
        lines.append(f'- [How to download multiple {name} {noun} at once](https://bulkmediadownloader.com/how-to/{slug}/).')
    lines.append('')
    return '\n'.join(lines)


def _load_existing_lastmods():
    """Read lastmod values already written to site/sitemaps, keyed by loc URL."""
    import xml.etree.ElementTree as ET
    found = {}
    if not os.path.isdir(SITE):
        return found
    for name in os.listdir(SITE):
        if not (name == 'sitemap.xml' or (name.startswith('sitemap-') and name.endswith('.xml'))):
            continue
        path = os.path.join(SITE, name)
        try:
            tree = ET.parse(path)
        except (ET.ParseError, OSError):
            continue
        for el in tree.iter():
            if not el.tag.endswith('url'):
                continue
            loc = last = None
            for child in el:
                if child.tag.endswith('loc') and child.text:
                    loc = child.text.strip()
                elif child.tag.endswith('lastmod') and child.text:
                    last = child.text.strip()
            if loc and last:
                found[loc] = last
    return found


def _git_commit_date(relpath):
    """YYYY-MM-DD of the last commit that touched relpath, or None."""
    import subprocess
    try:
        out = subprocess.check_output(
            ['git', 'log', '-1', '--format=%cs', '--', relpath],
            cwd=ROOT, text=True, stderr=subprocess.DEVNULL,
        ).strip()
        return out or None
    except (subprocess.CalledProcessError, OSError):
        return None


def _page_html_path(slug):
    folder = os.path.join(SITE, slug.strip('/'))
    return os.path.join(folder, 'index.html')


def lastmod_for_page(slug, new_html, existing_lastmods):
    """Keep the previous lastmod when the generated HTML did not change."""
    loc = DOMAIN + slug
    path = _page_html_path(slug)
    old = None
    if os.path.isfile(path):
        with open(path, encoding='utf-8') as f:
            old = f.read()
    if old is not None and old == new_html:
        rel = os.path.relpath(path, ROOT)
        return existing_lastmods.get(loc) or _git_commit_date(rel) or TODAY
    return TODAY


PAGE_LASTMODS = {}


def sitemap_indexable():
    """Pages Google should see. Utility pages with noindex stay out of the sitemap."""
    out = []
    for slug, p in PAGES.items():
        robots = (p.get('robots') or '')
        if 'noindex' in robots:
            continue
        loc = DOMAIN + slug
        lastmod = PAGE_LASTMODS.get(slug, TODAY)
        alts = p.get('alternates') or {}
        links = ''
        if alts:
            links = ''.join(
                f'<xhtml:link rel="alternate" hreflang="{html.escape(code, quote=True)}" href="{html.escape(href, quote=True)}"/>'
                for code, href in alts.items()
            )
        out.append(f'<url><loc>{loc}</loc><lastmod>{lastmod}</lastmod>{links}</url>')
    return out


def _check_meta_lengths():
    errors = []
    for slug, p in PAGES.items():
        if 'noindex' in (p.get('robots') or ''):
            continue
        title, desc = p['title'], p['description']
        if len(title) > 60:
            errors.append(f'{slug} title {len(title)}: {title}')
        if len(desc) > 155:
            errors.append(f'{slug} description {len(desc)}: {desc}')
    if errors:
        raise SystemExit('Title/description length errors (title<=60, desc<=155):\n' + '\n'.join(errors))



def write_sitemaps():
    """Write a sitemap index plus one urlset per locale (and English)."""
    groups = {}
    # Rebuild entries grouped by page language, keeping hreflang links.
    for slug, p in PAGES.items():
        if 'noindex' in (p.get('robots') or ''):
            continue
        lang = p.get('lang') or 'en'
        loc = DOMAIN + slug
        alts = p.get('alternates') or {}
        links = ''
        if alts:
            links = ''.join(
                f'<xhtml:link rel="alternate" hreflang="{html.escape(code, quote=True)}" href="{html.escape(href, quote=True)}"/>'
                for code, href in alts.items()
            )
        lastmod = PAGE_LASTMODS.get(slug, TODAY)
        groups.setdefault(lang, []).append(
            f'<url><loc>{loc}</loc><lastmod>{lastmod}</lastmod>{links}</url>'
        )
    order = ['en'] + [c for c in LOCALE_META if c != 'en']
    for lang in groups:
        if lang not in order:
            order.append(lang)
    header = (
        '<?xml version="1.0" encoding="UTF-8"?>'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" '
        'xmlns:xhtml="http://www.w3.org/1999/xhtml">'
    )
    index_parts = []
    for lang in order:
        if lang not in groups:
            continue
        name = f'sitemap-{lang}.xml'
        with open(os.path.join(SITE, name), 'w', encoding='utf-8') as f:
            f.write(header + ''.join(groups[lang]) + '</urlset>\n')
        dates = [PAGE_LASTMODS.get(p_slug, TODAY) for p_slug, p in PAGES.items()
                 if (p.get('lang') or 'en') == lang and 'noindex' not in (p.get('robots') or '')]
        index_lastmod = max(dates) if dates else TODAY
        index_parts.append(
            f'<sitemap><loc>{DOMAIN}/{name}</loc><lastmod>{index_lastmod}</lastmod></sitemap>'
        )
    with open(os.path.join(SITE, 'sitemap.xml'), 'w', encoding='utf-8') as f:
        f.write(
            '<?xml version="1.0" encoding="UTF-8"?>'
            '<sitemapindex xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
            + ''.join(index_parts)
            + '</sitemapindex>\n'
        )


# The site no longer sells anything. These pages are not generated; their old
# addresses get a small noindex page that sends the visitor to the home page.
RETIRED_SLUGS = ('/pricing/', '/thanks/', '/login/', '/account/', '/refund/')


def _retire_paid_pages():
    retired = {}
    for slug in list(PAGES):
        p = PAGES[slug]
        if (p.get('english_slug') or slug) in RETIRED_SLUGS:
            prefix = p.get('prefix') or ('' if (p.get('lang') or 'en') == 'en' else '/' + p['lang'])
            retired[slug] = (prefix + '/') if prefix else '/'
            del PAGES[slug]
    for slug in RETIRED_SLUGS:
        retired.setdefault(slug, '/')
    # Locale /pricing/ pages were left on disk after paid pages were retired.
    # Keep those live stubs in sync (same redirect, including verification meta).
    from locale_full import SHIPPED_LANGS
    for lang in SHIPPED_LANGS:
        retired.setdefault(f'/{lang}/pricing/', f'/{lang}/')
    return retired


def _redirect_stub(target):
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{NAME}</title>
<meta name="robots" content="noindex, follow">
<meta name="google-adsense-account" content="ca-pub-3268132968970296">
<link rel="canonical" href="{DOMAIN}{target}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="{NAME}">
<meta property="og:title" content="{NAME}">
<meta property="og:description" content="{NAME}">
<meta property="og:url" content="{DOMAIN}{target}">
<meta property="og:image" content="{OG_IMAGE}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:type" content="image/png">
<meta property="og:image:alt" content="{NAME}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:image" content="{OG_IMAGE}">
<meta name="twitter:image:alt" content="{NAME}">
<meta name="twitter:title" content="{NAME}">
<meta name="twitter:description" content="{NAME}">
<meta http-equiv="refresh" content="0; url={target}">
<script defer src='https://static.cloudflareinsights.com/beacon.min.js' data-cf-beacon='{{"token": "a36474dbed0447ef83e94d67f3eb4e3b"}}'></script>
</head>
<body>
<p><a href="{target}">{NAME}</a></p>
<script>location.replace({json.dumps(target)});</script>
</body>
</html>
"""



def _is_soundcloud_landing(slug, p=None):
    english = (p or {}).get('english_slug') if p else None
    return (english or slug) == SOUNDCLOUD_LANDING_SLUG or str(slug).endswith(SOUNDCLOUD_LANDING_SLUG)


def _strip_soundcloud_landing_links(html):
    """Drop nav/footer/body links to the hidden SoundCloud landing. Keep the page itself."""
    if not html or 'soundcloud-downloader' not in html.lower():
        return html
    def drop_li(match):
        return '' if 'soundcloud-downloader' in match.group(0).lower() else match.group(0)
    html = re.sub(r'<li\b[^>]*>.*?</li>', drop_li, html, flags=re.I | re.S)
    html = re.sub(
        r'<a\s+[^>]*href="[^"]*soundcloud-downloader/?[^"]*"[^>]*>.*?</a>\s*,?\s*',
        '',
        html,
        flags=re.I | re.S,
    )
    html = re.sub(r',\s*,', ',', html)
    html = re.sub(r',\s*</', '</', html)
    return html


def _apply_soundcloud_visibility():
    """Noindex the SoundCloud landing and remove internal links while the flag is on."""
    if not HIDE_SOUNDCLOUD_UNTIL_ADSENSE:
        return
    for slug, p in PAGES.items():
        if _is_soundcloud_landing(slug, p):
            p['robots'] = 'noindex, follow'
        if p.get('body'):
            p['body'] = _strip_soundcloud_landing_links(p['body'])
        faq = p.get('faq') or []
        if faq:
            p['faq'] = [(q, _strip_soundcloud_landing_links(a) if isinstance(a, str) else a) for q, a in faq]
        howto = p.get('howto') or []
        if howto:
            p['howto'] = [
                (name, _strip_soundcloud_landing_links(text) if isinstance(text, str) else text)
                for name, text in howto
            ]


def _validate_breadcrumb_schema(site_dir=SITE):
    """Fail the build if any BreadcrumbList ListItem is missing name or item."""
    missing = []
    checked = 0
    for dirpath, _, files in os.walk(site_dir):
        for name in files:
            if name != 'index.html':
                continue
            path = os.path.join(dirpath, name)
            html_text = open(path, encoding='utf-8', errors='replace').read()
            blocks = re.findall(r'<script type="application/ld\+json">(.*?)</script>', html_text, re.S)
            crumbs = []
            def walk(obj):
                if isinstance(obj, dict):
                    if obj.get('@type') == 'BreadcrumbList':
                        crumbs.append(obj)
                    for value in obj.values():
                        walk(value)
                elif isinstance(obj, list):
                    for value in obj:
                        walk(value)
            for block in blocks:
                try:
                    walk(json.loads(block))
                except json.JSONDecodeError as exc:
                    missing.append((os.path.relpath(path, site_dir), f'invalid JSON-LD: {exc}'))
            for crumb in crumbs:
                for element in crumb.get('itemListElement') or []:
                    checked += 1
                    name = element.get('name')
                    item = element.get('item')
                    item_ok = (isinstance(item, str) and item.strip()) or (
                        isinstance(item, dict) and (item.get('url') or item.get('@id'))
                    )
                    if not (isinstance(name, str) and name.strip()) or not item_ok:
                        missing.append((os.path.relpath(path, site_dir), element))
    if missing:
        preview = '; '.join(f'{path}: {detail}' for path, detail in missing[:8])
        raise SystemExit(f'breadcrumb schema errors ({len(missing)}): {preview}')
    print(f'breadcrumb schema ok: {checked} ListItems')


def write():
    _faq_page()
    _howto_pages()
    import site_guides
    site_guides.register(globals())
    import site_locales
    site_locales.register(globals())
    if '/' in PAGES:
        PAGES['/']['body'] = PAGES['/']['body'].replace('__HOWTO_LINKS__', HOWTO_LINKS)
    retired = _retire_paid_pages()
    _apply_soundcloud_visibility()
    _check_meta_lengths()
    existing_lastmods = _load_existing_lastmods()
    PAGE_LASTMODS.clear()
    for slug, p in PAGES.items():
        html_out = render(slug, p)
        PAGE_LASTMODS[slug] = lastmod_for_page(slug, html_out, existing_lastmods)
        folder = os.path.join(SITE, slug.strip('/'))
        os.makedirs(folder, exist_ok=True)
        with open(os.path.join(folder, 'index.html'), 'w', encoding='utf-8') as f:
            f.write(html_out)
    for slug, target in retired.items():
        folder = os.path.join(SITE, slug.strip('/'))
        os.makedirs(folder, exist_ok=True)
        with open(os.path.join(folder, 'index.html'), 'w', encoding='utf-8') as f:
            f.write(_redirect_stub(target))
    write_sitemaps()
    with open(os.path.join(ROOT, 'tools', 'indexnow.txt'), encoding='utf-8') as f:
        indexnow_key = f.read().strip()
    with open(os.path.join(SITE, f'{indexnow_key}.txt'), 'w', encoding='utf-8') as f:
        f.write(indexnow_key + '\n')
    bots = (
        'GPTBot', 'OAI-SearchBot', 'ChatGPT-User', 'PerplexityBot', 'ClaudeBot', 'Claude-Web',
        'anthropic-ai', 'Google-Extended', 'Applebot-Extended', 'Bingbot', 'CCBot',
    )
    robots = ['User-agent: *', 'Allow: /', '']
    for bot in bots:
        robots.extend([f'User-agent: {bot}', 'Allow: /', ''])
    robots.append(f'Sitemap: {DOMAIN}/sitemap.xml')
    with open(os.path.join(SITE, 'robots.txt'), 'w') as f:
        f.write('\n'.join(robots) + '\n')
    with open(os.path.join(SITE, 'ads.txt'), 'w', encoding='utf-8') as f:
        f.write('google.com, pub-3268132968970296, DIRECT, f08c47fec0942fa0\n')
    with open(os.path.join(SITE, 'llms.txt'), 'w', encoding='utf-8') as f:
        f.write(_llms_text(False))
    with open(os.path.join(SITE, 'llms-full.txt'), 'w', encoding='utf-8') as f:
        f.write(_llms_text(True))
    with open(os.path.join(SITE, 'CNAME'), 'w') as f:
        f.write('bulkmediadownloader.com\n')
    with open(os.path.join(SITE, '404.html'), 'w', encoding='utf-8') as f:
        f.write(render('/404.html', dict(title='Page not found | Bulk Media Downloader', description='This page does not exist.', h1='',
                                         body='<h1>This page does not exist.</h1><p class="lead">Go to the <a href="/">home page</a>.</p>',
                                         faq=[], crumb=None)).replace('<meta name="robots" content="index, follow, max-image-preview:large">',
                                                                      '<meta name="robots" content="noindex">'))
    _validate_breadcrumb_schema()
    print('wrote', len(PAGES), 'pages')


if __name__ == '__main__':
    write()
