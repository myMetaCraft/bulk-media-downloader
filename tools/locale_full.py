"""Wave 2: full locale sets, sitemap alternates, and real translations."""

from locale_ui import UI_NEW

ALL_LANGS = (
    'es', 'pt', 'fr', 'de', 'it', 'id', 'tr', 'ru',
    'hi', 'vi', 'ar', 'ja', 'ko', 'pl', 'nl',
)
# PR A ships the eight wave-1 locales. PR B adds the seven new languages.
SHIPPED_LANGS = (
    'es', 'pt', 'fr', 'de', 'it', 'id', 'tr', 'ru',
    'hi', 'vi', 'ar', 'ja', 'ko', 'pl', 'nl',
)

LOCALIZED_SLUGS = (
    '/',
    '/instagram-downloader/',
    '/tiktok-downloader/',
    '/youtube-downloader/',
    '/facebook-downloader/',
    '/twitter-downloader/',
    '/pinterest-downloader/',
    '/reddit-downloader/',
    '/vimeo-downloader/',
    '/dailymotion-downloader/',
    '/imgur-downloader/',
    '/flickr-downloader/',
    '/wikimedia-downloader/',
    '/instagram-reels-downloader/',
    '/instagram-photo-downloader/',
    '/instagram-carousel-downloader/',
    '/youtube-shorts-downloader/',
    '/youtube-video-downloader/',
    '/mp3-downloader/',
    '/youtube-to-mp3/',
    '/tiktok-to-mp3/',
    '/vimeo-to-mp3/',
    '/instagram-to-mp3/',
    '/facebook-to-mp3/',
    '/facebook-photo-downloader/',
    '/reddit-image-downloader/',
    '/pinterest-video-downloader/',
    '/twitter-photo-downloader/',
    '/tiktok-photo-downloader/',
    '/how-to/youtube/',
    '/how-to/instagram/',
    '/how-to/tiktok/',
    '/how-to/facebook/',
    '/how-to/x/',
    '/how-to/pinterest/',
    '/how-to/reddit/',
    '/how-to/vimeo/',
    '/how-to/dailymotion/',
    '/how-to/imgur/',
    '/how-to/flickr/',
    '/how-to/wikimedia/',
    '/troubleshooting/',
    '/limits/',
    '/faq/',
    '/compare-downloaders/',
    '/bulk-download-guide/',
    '/supported-sites/',
)

# Legal/account pages stay English-only and are not in LOCALIZED_SLUGS.

_LIMIT_ROWS = (
    'batch', 'quality', 'length', 'hourly', 'ads', 'private',
)


def _limits_table(cells):
    return f'''
<table class="limits">
  <caption>{cells["caption"]}</caption>
  <tbody>
    <tr><th scope="row">{cells["batch"]}</th><td>33</td></tr>
    <tr><th scope="row">{cells["quality"]}</th><td>{cells["quality_free"]}</td></tr>
    <tr><th scope="row">{cells["length"]}</th><td>{cells["length_free"]}</td></tr>
    <tr><th scope="row">{cells["hourly"]}</th><td>{cells["hourly_free"]}</td></tr>
    <tr><th scope="row">{cells["ads"]}</th><td>{cells["ads_val"]}</td></tr>
    <tr><th scope="row">{cells["private"]}</th><td>{cells["private_free"]}</td></tr>
  </tbody>
</table>
'''


LIMIT_CELLS = {
    'hi': dict(
        caption='इस साइट की सीमाएँ', free='मुफ़्त',
        batch='एक बैच में लिंक', quality='वीडियो गुणवत्ता',
        quality_free='720p (खड़े Short के लिए 720×1280; सीमा छोटी भुजा पर है)',
        length='वीडियो की लंबाई', length_free='60 मिनट तक (10 मिनट से लंबे वीडियो 360p में)',
        hourly='प्रति घंटे लिंक', hourly_free='एक पते से लगभग 120',
        ads='विज्ञापन', ads_val='इस समय बंद',
        private='निजी पोस्ट, Stories, Highlights',
        private_free='समर्थित नहीं (साइट लॉग इन नहीं करती)',
    ),
    'vi': dict(
        caption='Giới hạn trên trang này', free='Miễn phí',
        batch='Liên kết trong một lô', quality='Chất lượng video',
        quality_free='720p (720×1280 với Short dọc; giới hạn là cạnh ngắn hơn)',
        length='Độ dài video', length_free='Tối đa 60 phút (trên 10 phút lưu ở 360p)',
        hourly='Liên kết mỗi giờ', hourly_free='Khoảng 120 từ một địa chỉ',
        ads='Quảng cáo', ads_val='Hiện đang tắt',
        private='Bài riêng tư, Stories, Highlights',
        private_free='Không hỗ trợ (trang không đăng nhập)',
    ),
    'ar': dict(
        caption='حدود هذا الموقع', free='مجاني',
        batch='الروابط في دفعة واحدة', quality='جودة الفيديو',
        quality_free='720p (720×1280 لمقطع Short عمودي؛ الحد هو الضلع الأقصر)',
        length='مدة الفيديو', length_free='حتى 60 دقيقة (أكثر من 10 دقائق بدقة 360p)',
        hourly='الروابط في الساعة', hourly_free='نحو 120 من عنوان واحد',
        ads='الإعلانات', ads_val='متوقفة حالياً',
        private='المنشورات الخاصة وStories وHighlights',
        private_free='غير مدعومة (الموقع لا يسجّل الدخول)',
    ),
    'ja': dict(
        caption='このサイトの制限', free='無料',
        batch='1回のリストのリンク数', quality='動画の画質',
        quality_free='720p（縦型Shortは720×1280。上限は短い辺です）',
        length='動画の長さ', length_free='最長60分（10分を超える動画は360p）',
        hourly='1時間あたりのリンク', hourly_free='1つのアドレスから約120',
        ads='広告', ads_val='現在オフ',
        private='非公開投稿、Stories、ハイライト',
        private_free='非対応（このサイトはログインしません）',
    ),
    'ko': dict(
        caption='이 사이트의 한도', free='무료',
        batch='한 번에 넣는 링크', quality='동영상 화질',
        quality_free='720p (세로 Short는 720×1280, 한도는 짧은 변)',
        length='동영상 길이', length_free='최대 60분 (10분 초과 동영상은 360p)',
        hourly='시간당 링크', hourly_free='한 주소에서 약 120개',
        ads='광고', ads_val='현재 꺼짐',
        private='비공개 게시물, 스토리, 하이라이트',
        private_free='지원하지 않음(이 사이트는 로그인하지 않음)',
    ),
    'pl': dict(
        caption='Limity na tej stronie', free='Darmowe',
        batch='Linki w jednej paczce', quality='Jakość wideo',
        quality_free='720p (720×1280 dla pionowego Shorta; limit to krótszy bok)',
        length='Długość filmu', length_free='Do 60 minut (powyżej 10 minut w 360p)',
        hourly='Linki na godzinę', hourly_free='Około 120 z jednego adresu',
        ads='Reklamy', ads_val='Obecnie wyłączone',
        private='Prywatne posty, Stories, Highlights',
        private_free='Nieobsługiwane (strona się nie loguje)',
    ),
    'nl': dict(
        caption='Limieten op deze site', free='Gratis',
        batch='Links in één batch', quality='Videokwaliteit',
        quality_free='720p (720×1280 voor een verticale Short; de limiet is de korte zijde)',
        length='Videolengte', length_free='Tot 60 minuten (boven 10 minuten in 360p)',
        hourly='Links per uur', hourly_free='Ongeveer 120 vanaf één adres',
        ads='Advertenties', ads_val='Momenteel uit',
        private='Privéberichten, Stories, Highlights',
        private_free='Niet ondersteund (de site logt niet in)',
    ),
}


def loc(lang, english_slug):
    if not lang or lang == 'en':
        return english_slug
    return f'/{lang}/' if english_slug == '/' else f'/{lang}{english_slug}'


def prefix_links(lang, html, pages=None):
    """Rewrite internal content links to the locale path only when that locale page exists."""
    import re
    import locale_catalog
    localized = set(LOCALIZED_SLUGS)
    pages = pages or {}

    def repl(m):
        href = m.group(1)
        if href in localized:
            loc_href = loc(lang, href)
            if locale_catalog.get(lang, href) or loc_href in pages:
                return f'href="{loc_href}"'
        return m.group(0)

    return re.sub(r'href="(/[^"]*)"', repl, html)


def limits_html(lang, existing=None):
    if existing and lang in existing:
        return existing[lang]
    if lang in LIMIT_CELLS:
        return _limits_table(LIMIT_CELLS[lang])
    raise KeyError(f'No limits table for {lang}')


def render_tool_page(lang, data, tool, limits, pages=None):
    steps = ''.join(f'<li><h3>{t}</h3>{d}</li>' for t, d in data.get('howto') or [])
    def _chunk(p):
        s = (p or '').lstrip()
        if s.startswith(('<ul', '<ol', '<table', '<div')):
            return s + '\n'
        return f'<p>{p}</p>\n'

    sections = []
    for block in data.get('sections') or []:
        heading, paras = block[0], block[1:]
        sections.append(f'<h2>{heading}</h2>\n' + ''.join(_chunk(p) for p in paras))
    related = data.get('related') or ''
    body = f'''
<section class="hero">
<h1>{data["h1"]}</h1>
<p class="lead">{data["lead"]}</p>
{tool}
</section>
{limits}
{f'<ol class="steps">{steps}</ol>' if steps else ''}
<div class="prose">
{''.join(sections)}
{related}
</div>
'''
    return prefix_links(lang, body, pages)


# Alt text for the how-it-works image on the home page (languages updated so far).
HOW_ALT = {
    'ar': 'Bulk Media Downloader: الصق عدة روابط ونزّل ملف ZIP واحدًا',
    'vi': 'Bulk Media Downloader: dán nhiều liên kết và tải một ZIP',
    'ja': 'Bulk Media Downloader: 複数のリンクを貼り付けて1つのZIPをダウンロード',
    'nl': 'Bulk Media Downloader: plak meerdere links en download één ZIP',
    'pl': 'Bulk Media Downloader: wklej kilka linków i pobierz jeden ZIP',
    'hi': 'Bulk Media Downloader: कई लिंक चिपकाएँ और एक ZIP डाउनलोड करें',
    'ko': 'Bulk Media Downloader: 여러 링크를 붙여넣고 하나의 ZIP을 다운로드',
}


def render_home(lang, data, tool, plat, limits, pages=None):
    prefix = f'/{lang}'
    free = data['free_note']
    how_img = ''
    if lang in HOW_ALT:
        how_img = f'\n<p style="margin:16px 0 0"><img src="/how-it-works.webp" width="1000" height="420" loading="lazy" decoding="async" alt="{HOW_ALT[lang]}" style="display:block;width:100%;max-width:1000px;height:auto;border:1px solid var(--line);border-radius:14px"></p>'
    steps = ''.join(f'<li><h3>{t}</h3>{d}</li>' for t, d in data['howto'])
    sections = []
    for block in data['sections']:
        heading, paras = block[0], block[1:]
        sections.append(f'<h2>{heading}</h2>\n' + ''.join(f'<p>{p}</p>\n' for p in paras))
    order = (
        'youtube', 'instagram', 'tiktok', 'facebook', 'x',
        'pinterest', 'reddit', 'vimeo', 'dailymotion', 'wikimedia', 'imgur', 'flickr',
    )
    slugs = {
        'youtube': '/youtube-downloader/', 'instagram': '/instagram-downloader/',
        'tiktok': '/tiktok-downloader/', 'facebook': '/facebook-downloader/',
        'x': '/twitter-downloader/', 'pinterest': '/pinterest-downloader/',
        'reddit': '/reddit-downloader/', 'vimeo': '/vimeo-downloader/',
        'dailymotion': '/dailymotion-downloader/', 'wikimedia': '/wikimedia-downloader/',
        'imgur': '/imgur-downloader/', 'flickr': '/flickr-downloader/',
    }
    kinds = {
        'youtube': ['Video'], 'instagram': ['Video', 'Photo'], 'tiktok': ['Video', 'Photo'],
        'facebook': ['Video', 'Photo'], 'x': ['Video', 'Photo'], 'pinterest': ['Video', 'Photo'],
        'reddit': ['Video', 'Photo'], 'vimeo': ['Video'], 'dailymotion': ['Video'],
        'wikimedia': ['Photo', 'Video'], 'imgur': ['Photo', 'Video'], 'flickr': ['Photo'],
    }
    names = {
        'youtube': 'YouTube', 'instagram': 'Instagram', 'tiktok': 'TikTok',
        'facebook': 'Facebook', 'x': 'X', 'pinterest': 'Pinterest', 'reddit': 'Reddit',
        'vimeo': 'Vimeo', 'dailymotion': 'Dailymotion', 'wikimedia': 'Wikimedia',
        'imgur': 'Imgur', 'flickr': 'Flickr',
    }
    cards = []
    for key in order:
        cards.append(plat(names[key], data['plats'][key], kinds[key], loc(lang, slugs[key]), open_label=data['open_label']))
    related_items = ''.join(
        f'<li><a href="{loc(lang, slugs[key])}">{names[key]}</a></li>' for key in order
    )
    related_items += f'<li><a href="{loc(lang, "/mp3-downloader/")}">MP3</a></li>'
    related_items += f'<li><a href="{loc(lang, "/how-to/youtube/")}">{data["more_guides"]}</a></li>'
    body = f'''
<section class="hero">
  <h1>{data["h1"]}</h1>
  <p class="lead">{data["lead"]}</p>
  {tool}
</section>
<p class="small">{free}</p>
<h2>{data["how_h"]}</h2>
<ol class="steps">{steps}</ol>{how_img}
{limits}
<div class="prose">
{''.join(sections)}
</div>
<h2 id="platforms">{data["platforms_h"]}</h2>
<p>{data["platforms_p"]}</p>
<div class="platforms">
{''.join(cards)}
</div>
<h2>{data["related_h"]}</h2>
<ul class="related">{related_items}</ul>
'''
    return prefix_links(lang, body, pages)


def wire_alternates(PAGES, DOMAIN, locale_url):
    """Attach hreflang only for translations that actually exist."""
    for english_slug in LOCALIZED_SLUGS:
        if english_slug not in PAGES:
            continue
        alts = {'en': DOMAIN + english_slug, 'x-default': DOMAIN + english_slug}
        present = []
        for lang in SHIPPED_LANGS:
            loc_slug = locale_url(lang, english_slug)
            if loc_slug in PAGES:
                alts[lang] = DOMAIN + loc_slug
                present.append(loc_slug)
        PAGES[english_slug]['alternates'] = alts
        PAGES[english_slug]['english_slug'] = english_slug
        for loc_slug in present:
            PAGES[loc_slug]['alternates'] = alts
            PAGES[loc_slug]['english_slug'] = english_slug


def register(ctx):
    import locale_catalog
    page = ctx['page']
    DOMAIN = ctx['DOMAIN']
    TOOL = ctx['TOOL']
    PAGES = ctx['PAGES']
    STRINGS = ctx['STRINGS']
    plat = ctx['plat']
    locale_url = ctx['locale_url']

    for lang, bag in UI_NEW.items():
        STRINGS[lang] = bag

    try:
        import site_locales
        existing_limits = site_locales.LIMITS
    except Exception:
        existing_limits = {}

    for lang in SHIPPED_LANGS:
        lim = limits_html(lang, existing_limits)
        for slug in LOCALIZED_SLUGS:
            loc_slug = loc(lang, slug)
            data = locale_catalog.get(lang, slug)
            if data is None:
                # Wave 1 pages may already exist; otherwise skip until a pack is added.
                continue
            if loc_slug in PAGES and slug in (
                '/', '/instagram-downloader/', '/tiktok-downloader/',
                '/youtube-downloader/', '/facebook-downloader/', '/twitter-downloader/',
            ) and lang in ('es', 'pt', 'fr', 'de', 'it', 'id', 'tr', 'ru'):
                # Keep the hand-tuned wave 1 pages.
                continue
            tool_flag = data.get('tool', True)
            if slug == '/':
                body = render_home(lang, data, TOOL, plat, lim, PAGES)
            else:
                body = render_tool_page(lang, data, TOOL, lim, PAGES)
            page(
                loc_slug,
                data['title'], data['desc'], data['h1'],
                body,
                faq=data.get('faq') or [],
                crumb=data.get('crumb'),
                howto=data.get('howto'),
                tool=tool_flag,
                lang=lang, prefix=f'/{lang}', english_slug=slug,
            )
    wire_alternates(PAGES, DOMAIN, locale_url)
