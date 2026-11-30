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
    '/pricing/',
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
    'batch', 'quality', 'length', 'hourly', 'monthly', 'ads', 'private',
)


def _limits_table(cells):
    return f'''
<table class="limits">
  <caption>{cells["caption"]}</caption>
  <thead><tr><th></th><th>{cells["free"]}</th><th>{cells["premium"]}</th></tr></thead>
  <tbody>
    <tr><th scope="row">{cells["batch"]}</th><td>33</td><td>100</td></tr>
    <tr><th scope="row">{cells["quality"]}</th><td>{cells["quality_free"]}</td><td>1080p</td></tr>
    <tr><th scope="row">{cells["length"]}</th><td>{cells["length_free"]}</td><td>{cells["length_prem"]}</td></tr>
    <tr><th scope="row">{cells["hourly"]}</th><td>{cells["hourly_free"]}</td><td>{cells["hourly_prem"]}</td></tr>
    <tr><th scope="row">{cells["monthly"]}</th><td>{cells["monthly_free"]}</td><td>{cells["monthly_prem"]}</td></tr>
    <tr><th scope="row">{cells["ads"]}</th><td>{cells["ads_val"]}</td><td>{cells["ads_val"]}</td></tr>
    <tr><th scope="row">{cells["private"]}</th><td>{cells["private_free"]}</td><td>{cells["private_prem"]}</td></tr>
  </tbody>
</table>
'''


LIMIT_CELLS = {
    'hi': dict(
        caption='इस साइट की सीमाएँ', free='मुफ़्त', premium='प्रीमियम',
        batch='एक बैच में लिंक', quality='वीडियो गुणवत्ता',
        quality_free='720p (खड़े Short के लिए 720×1280; सीमा छोटी भुजा पर है)',
        length='वीडियो की लंबाई', length_free='लगभग 10 मिनट', length_prem='लगभग 60 मिनट',
        hourly='प्रति घंटे लिंक', hourly_free='एक पते से लगभग 120',
        hourly_prem='आपका बैच मुफ़्त बैचों से पहले चलता है',
        monthly='मासिक लिंक',
        monthly_free='कोई मासिक ऊपरी सीमा नहीं (बैच और घंटे की सीमाएँ लागू रहती हैं)',
        monthly_prem='साइन-इन खाते के लिए प्रत्येक कैलेंडर माह (UTC) में 500, फिर महीने रीसेट होने तक मुफ़्त सीमाएँ',
        ads='विज्ञापन', ads_val='इस समय बंद',
        private='निजी पोस्ट, Stories, Highlights',
        private_free='समर्थित नहीं (साइट लॉग इन नहीं करती)', private_prem='समर्थित नहीं',
    ),
    'vi': dict(
        caption='Giới hạn trên trang này', free='Miễn phí', premium='Premium',
        batch='Liên kết trong một lô', quality='Chất lượng video',
        quality_free='720p (720×1280 với Short dọc; giới hạn là cạnh ngắn hơn)',
        length='Độ dài video', length_free='Khoảng 10 phút', length_prem='Khoảng 60 phút',
        hourly='Liên kết mỗi giờ', hourly_free='Khoảng 120 từ một địa chỉ',
        hourly_prem='Lô của bạn chạy trước các lô miễn phí',
        monthly='Liên kết hàng tháng',
        monthly_free='Không giới hạn tháng (giới hạn lô và theo giờ vẫn áp dụng)',
        monthly_prem='500 mỗi tháng lịch (UTC) cho tài khoản đã đăng nhập, sau đó giới hạn miễn phí cho đến khi tháng mới',
        ads='Quảng cáo', ads_val='Hiện đang tắt',
        private='Bài riêng tư, Stories, Highlights',
        private_free='Không hỗ trợ (trang không đăng nhập)', private_prem='Không hỗ trợ',
    ),
    'ar': dict(
        caption='حدود هذا الموقع', free='مجاني', premium='مدفوع',
        batch='الروابط في دفعة واحدة', quality='جودة الفيديو',
        quality_free='720p (720×1280 لمقطع Short عمودي؛ الحد هو الضلع الأقصر)',
        length='مدة الفيديو', length_free='نحو 10 دقائق', length_prem='نحو 60 دقيقة',
        hourly='الروابط في الساعة', hourly_free='نحو 120 من عنوان واحد',
        hourly_prem='دفعتك تُنفَّذ قبل الدفعات المجانية',
        monthly='الروابط الشهرية',
        monthly_free='لا حد شهري (حدود الدفعة والساعة ما زالت سارية)',
        monthly_prem='500 في كل شهر ميلادي (UTC) للحساب المسجّل الدخول، ثم الحدود المجانية حتى يبدأ الشهر من جديد',
        ads='الإعلانات', ads_val='متوقفة حالياً',
        private='المنشورات الخاصة وStories وHighlights',
        private_free='غير مدعومة (الموقع لا يسجّل الدخول)', private_prem='غير مدعومة',
    ),
    'ja': dict(
        caption='このサイトの制限', free='無料', premium='Premium',
        batch='1回のリストのリンク数', quality='動画の画質',
        quality_free='720p（縦型Shortは720×1280。上限は短い辺です）',
        length='動画の長さ', length_free='約10分', length_prem='約60分',
        hourly='1時間あたりのリンク', hourly_free='1つのアドレスから約120',
        hourly_prem='無料の処理より先に進みます',
        monthly='月間のリンク',
        monthly_free='月間の上限なし（1回の件数と時間あたりの制限は適用されます）',
        monthly_prem='サインインしたアカウントは暦月（UTC）ごとに500件。その後は月が変わるまで無料の制限',
        ads='広告', ads_val='現在オフ',
        private='非公開投稿、Stories、ハイライト',
        private_free='非対応（このサイトはログインしません）', private_prem='非対応',
    ),
    'ko': dict(
        caption='이 사이트의 한도', free='무료', premium='Premium',
        batch='한 번에 넣는 링크', quality='동영상 화질',
        quality_free='720p (세로 Short는 720×1280, 한도는 짧은 변)',
        length='동영상 길이', length_free='약 10분', length_prem='약 60분',
        hourly='시간당 링크', hourly_free='한 주소에서 약 120개',
        hourly_prem='무료 작업보다 먼저 처리됩니다',
        monthly='월간 링크',
        monthly_free='월간 한도 없음(한 번 용량과 시간당 한도는 그대로 적용)',
        monthly_prem='로그인한 계정은 역월(UTC)마다 500개, 이후에는 달이 바뀔 때까지 무료 한도',
        ads='광고', ads_val='현재 꺼짐',
        private='비공개 게시물, 스토리, 하이라이트',
        private_free='지원하지 않음(이 사이트는 로그인하지 않음)', private_prem='지원하지 않음',
    ),
    'pl': dict(
        caption='Limity na tej stronie', free='Darmowe', premium='Premium',
        batch='Linki w jednej paczce', quality='Jakość wideo',
        quality_free='720p (720×1280 dla pionowego Shorta; limit to krótszy bok)',
        length='Długość filmu', length_free='Około 10 minut', length_prem='Około 60 minut',
        hourly='Linki na godzinę', hourly_free='Około 120 z jednego adresu',
        hourly_prem='Twoja paczka jest realizowana przed darmowymi',
        monthly='Linki w miesiącu',
        monthly_free='Bez limitu miesięcznego (limity paczki i godzinowe nadal obowiązują)',
        monthly_prem='500 w każdym miesiącu kalendarzowym (UTC) dla konta zalogowanego, potem limity darmowe do resetu miesiąca',
        ads='Reklamy', ads_val='Obecnie wyłączone',
        private='Prywatne posty, Stories, Highlights',
        private_free='Nieobsługiwane (strona się nie loguje)', private_prem='Nieobsługiwane',
    ),
    'nl': dict(
        caption='Limieten op deze site', free='Gratis', premium='Premium',
        batch='Links in één batch', quality='Videokwaliteit',
        quality_free='720p (720×1280 voor een verticale Short; de limiet is de korte zijde)',
        length='Videolengte', length_free='Ongeveer 10 minuten', length_prem='Ongeveer 60 minuten',
        hourly='Links per uur', hourly_free='Ongeveer 120 vanaf één adres',
        hourly_prem='Jouw batch gaat voor op gratis batches',
        monthly='Links per maand',
        monthly_free='Geen maandelijks maximum (batch- en uurlimieten blijven gelden)',
        monthly_prem='500 per kalendermaand (UTC) voor het ingelogde account, daarna gratis limieten tot de maand opnieuw begint',
        ads='Advertenties', ads_val='Momenteel uit',
        private='Privéberichten, Stories, Highlights',
        private_free='Niet ondersteund (de site logt niet in)', private_prem='Niet ondersteund',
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


def render_pricing(lang, data, pages=None):
    def ul(items):
        return '<ul>' + ''.join(f'<li>{i}</li>' for i in items) + '</ul>'

    home = loc(lang, '/')
    body = f'''
<h1>{data["h1"]}</h1>
<p class="lead">{data["lead"]}</p>
<div class="plans">
  <div class="plan">
    <h2>{data["free_h"]}</h2>
    <p class="price">$0</p>
    {ul(data["free_items"])}
    <p><a class="btn" href="{home}">{data["free_cta"]}</a></p>
  </div>
  <div class="plan">
    <h2>{data["prem_m_h"]}</h2>
    <p class="price">$28<span class="small">{data["per_month"]}</span></p>
    {ul(data["monthly_items"])}
    <p><button type="button" id="buy-monthly" disabled>{data["coming"]}</button></p>
  </div>
  <div class="plan featured">
    <h2>{data["prem_y_h"]} <span class="save">{data["save"]}</span></h2>
    <p class="price">$120<span class="small">{data["per_year"]}</span></p>
    <p class="small">{data["yearly_note"]}</p>
    {ul(data["yearly_items"])}
    <p><button type="button" id="buy-yearly" disabled>{data["coming"]}</button></p>
  </div>
</div>
<div class="prose">
<h2>{data["already_h"]}</h2>
<p>{data["already_p"]}</p>
<p id="license-note" class="small" role="status"></p>
</div>
'''
    return prefix_links(lang, body, pages)


def render_home(lang, data, tool, plat, limits, pages=None):
    prefix = f'/{lang}'
    pricing_href = f'{prefix}/pricing/'
    free = data['free_note'].replace('{pricing}', f'<a href="{pricing_href}">{data["pricing_word"]}</a>')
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
<ol class="steps">{steps}</ol>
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
                '/', '/pricing/', '/instagram-downloader/', '/tiktok-downloader/',
                '/youtube-downloader/', '/facebook-downloader/', '/twitter-downloader/',
            ) and lang in ('es', 'pt', 'fr', 'de', 'it', 'id', 'tr', 'ru'):
                # Keep the hand-tuned wave 1 pages.
                continue
            tool_flag = data.get('tool', slug != '/pricing/')
            if slug == '/':
                body = render_home(lang, data, TOOL, plat, lim, PAGES)
            elif slug == '/pricing/':
                body = render_pricing(lang, data, PAGES)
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
