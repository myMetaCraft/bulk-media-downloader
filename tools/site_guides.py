"""Extra English pages and unique how-to articles. Imported by make_site.py."""


def register(ctx):
    page = ctx['page']
    platform_page = ctx['platform_page']
    TOOL = ctx['TOOL']
    _add_landers(page, platform_page, TOOL)
    LIMITS_TABLE = ctx.get('LIMITS_TABLE') or ''
    import site_types
    site_types.register(page, TOOL, LIMITS_TABLE)
    _add_guides(page, TOOL, LIMITS_TABLE, hide_soundcloud=ctx.get('HIDE_SOUNDCLOUD_UNTIL_ADSENSE'))
    _rewrite_howtos(ctx)


def _add_landers(page, platform_page, TOOL):
    platform_page(
        '/imgur-downloader/', 'Imgur downloader',
        'Imgur Downloader: Save Public Images in Bulk',
        'Download many public Imgur images, albums, and videos at once. Paste up to 33 links and save one ZIP. No Imgur login.',
        'Imgur downloader for <span class="m">many public files at once</span>',
        'Paste a list of public Imgur links — single images, albums, or videos — and save them in one ZIP, next to YouTube or Instagram links if you want.',
        'On Imgur, open the image, album, or video and copy the address from the bar, or use Share if Imgur shows it.',
        '\n<h2>Bulk Imgur downloads, not one file at a time</h2>\n<p>This page is a bulk Imgur downloader. You can paste up to 33 public Imgur links in one go, or mix Imgur addresses with YouTube, Instagram, TikTok, and the other sites this downloader reads, and still get one ZIP. A failed Imgur row is written into failures.txt; the rest of the list finishes.</p>\n<p>An album becomes one file per image. A video that Imgur shows without a login is saved as MP4. Auto mode keeps pictures as pictures. Choose Video (MP4) only when you want a video file, or Audio (MP3) when you want the sound from a video and not the picture.</p>\n<h2>What this page will not do</h2>\n<p>The site never logs in to Imgur, so private or unpublished images are skipped. If Imgur rate-limits the request, that row shows the reason; wait a few minutes and retry that link. Download only files you created or have the right to keep.</p>\n<p>The limits are the same as on the home page: 33 links at once, video up to 720p (360p over 10 minutes) and up to 60 minutes, about 120 links per hour from one address.</p>\n<p>Related: <a href="/flickr-downloader/">Flickr</a>, <a href="/wikimedia-downloader/">Wikimedia</a>, <a href="/how-to/imgur/">how to download Imgur files in bulk</a>, <a href="/bulk-download-guide/">bulk download guide</a>.</p>\n',
        [
            ('Can I mix Imgur links with YouTube or Instagram?', 'Yes. One batch can include public links from every supported site, up to 33 on this page, and they still land in one ZIP.'),
            ('Does an album become one file?', 'No. Each image in a public album is saved as its own file, in order, inside the ZIP.'),
            ('Do I need an Imgur account?', 'No. Only public Imgur pages that open without a login can be saved.'),
            ('What if Imgur blocks the download?', 'That row shows the reason and is listed in failures.txt. Wait a few minutes and retry that link. The other rows still finish.'),
        ],
    )

    platform_page(
        '/flickr-downloader/', 'Flickr downloader',
        'Flickr Downloader: Save Flickr Photos in Bulk (Free)',
        'Flickr downloader for many photos at once: paste up to 33 public Flickr photo links or flic.kr short links and save one ZIP. Free, no login, no install.',
        'Flickr Photo Downloader: <span class="m">many photos in one ZIP</span>',
        'Download Flickr photos in bulk. Paste up to 33 public photo links, including flic.kr short links, and save them in one ZIP. Free, with no Flickr login and nothing to install.',
        'On Flickr, open one public photo and copy flickr.com/photos/user/id from the address bar, or a flic.kr short link to that photo. Do not copy an album, photostream, group, or search page.',
        '\n<h2>How to download Flickr photos</h2>\n<p>This Flickr downloader works from the link of each public photo, so there is nothing to install and no account to connect. Open the photo on Flickr and copy the address. A photo page looks like flickr.com/photos/&lt;user&gt;/&lt;id&gt;. A short flic.kr link works when it points at that same public photo. On a phone, use Share if Flickr offers Copy link, then paste it here.</p>\n<p>Add each photo on its own row, or paste a whole list: several links pasted into one field are split into rows. Then press Download all (ZIP) once and the browser saves a single ZIP with every picture that worked.</p>\n<h2>Flickr image download: what size you get</h2>\n<p>Auto mode saves the largest size Flickr offers to a visitor who is not logged in. The file is the picture itself, saved as Flickr serves it (usually a JPG), not a screenshot of the photo page and not a re-compressed copy. If the photographer has not made a larger file public, you get the public size, not a hidden original. The site never logs in to Flickr.</p>\n<h2>Download many Flickr photos at once</h2>\n<p>Most Flickr tools take one photo address at a time. This page takes a list of up to 33 photos per batch. A private, deleted, or login-only photo is skipped, with the reason on that row and in failures.txt, and the rest of the batch still finishes. Choosing Audio (MP3) skips still photos, so leave Auto selected for a photo list.</p>\n<h2>Albums, photostreams and "download all photos"</h2>\n<p>This page does not open a photostream, an album, a group, or a search page and turn it into files. Those addresses are collections, not one photo. To save several pictures from an album, open each public photo and paste its link, up to 33 per batch.</p>\n<p>For a whole album or for all of your own photos, Flickr has its own tools. An album page shows a Download button when the owner allows downloads, and the account settings let you request an export of your own Flickr data. Use this page when you want a handpicked set of public photos, or photos from several photographers, in one ZIP.</p>\n<h2>Mix Flickr with other sites</h2>\n<p>You can put Flickr photos in the same batch as YouTube videos, Instagram posts, or Reddit images. Auto keeps photos as pictures and videos as MP4, so a mixed list still produces one ZIP. A video in that batch is up to 720p (360p over 10 minutes) and up to 60 minutes.</p>\n<h2>Licences and reuse</h2>\n<p>Many Flickr photos use Creative Commons or another stated licence, and many are all rights reserved. A public photo is not automatically yours to reuse. Download only photos you made or have the right to keep, and follow the licence on the photo page.</p>\n<p>Limits: 33 links, about 120 links per hour from one address. Ads are currently off.</p>\n<p>Related: <a href="/imgur-downloader/">Imgur</a>, <a href="/wikimedia-downloader/">Wikimedia</a>, <a href="/instagram-photo-downloader/">Instagram photos</a>, <a href="/facebook-photo-downloader/">Facebook photos</a>, <a href="/how-to/flickr/">how to download Flickr photos in bulk</a>.</p>\n',
        [
            ('How do I download Flickr photos?', 'Open a public photo on Flickr, copy its address (or the flic.kr short link), paste it into the box on this page, and press Download all (ZIP). Add up to 33 photos per batch.'),
            ('Can I download a whole Flickr album in one link?', 'No. Paste a link to each public photo you want. A photostream, group, or search page is not expanded either. A batch can hold up to 33 links on this page.'),
            ('Can I download all photos from a Flickr account?', 'Not with one link. For your own photos, use the export in your Flickr account settings. For other people\'s public photos, paste the links of the ones you want, up to 33 at a time.'),
            ('Are private Flickr photos supported?', 'No. The site never logs in, so only photos that open without a Flickr account are saved.'),
            ('What size is the photo?', 'The largest size Flickr offers to a visitor who is not logged in. If a larger original is not public, you get the public size. This page does not sign in to fetch a hidden file.'),
            ('Which Flickr link should I copy?', 'Copy flickr.com/photos/user/id for one public photo, or a flic.kr short link to that photo. An album, photostream, group, or search page is not a list of files.'),
            ('Is this Flickr downloader free?', 'Yes. There is no account and nothing to install. The limits are 33 links per batch and about 120 links per hour from one address.'),
            ('Does it work on iPhone and Android?', 'Yes, in the phone browser. Use Share, then Copy link on the Flickr photo, paste it here, and open the ZIP from the Files app (iPhone) or the Downloads folder (Android).'),
            ('Can I add YouTube links in the same list?', 'Yes. Mixed lists are the point of this downloader. Auto keeps photos as pictures and videos as MP4, in one ZIP.'),
            ('Do short flic.kr links work?', 'Yes, when they point at a public photo.'),
            ('Do I have the right to reuse the photo?', 'Only if you already have that right. Many photos are Creative Commons and many are all rights reserved. Follow the licence on the photo page. See the terms.'),
        ],
    )

    platform_page(
        '/wikimedia-downloader/', 'Wikimedia downloader',
        'Wikimedia Downloader: Save Public Files in Bulk',
        'Download many public Wikimedia Commons or Wikipedia files at once. Paste up to 33 page links and save the current files in one ZIP.',
        'Wikimedia downloader for <span class="m">many public files at once</span>',
        'Paste public Wikimedia Commons or Wikipedia file-page links and save the current files — not old revisions — in one ZIP, up to 33 links at once.',
        'On Wikimedia Commons or Wikipedia, open the file page (the page that describes the file) and copy that link, not a random thumbnail URL.',
        '\n<h2>Current files only, in a batch</h2>\n<p>This downloader saves the current file on a public Wikimedia or Wikipedia file page. It does not pack every old revision from the history. If you need an earlier upload, you would have to get it from Wikimedia itself; this site only returns the file that is current now.</p>\n<p>You can paste up to 33 file-page links in one batch, and you can mix them with Instagram, YouTube, or Imgur links. Auto saves a still image as a picture and a video file as video. Download only files whose licence allows you to keep a copy.</p>\n<h2>Which link to copy</h2>\n<p>Copy the file page, for example a Commons page under File: or a Wikipedia file description page. A direct upload.wikimedia.org link to the current file can work, but an /archive/ address for an old revision is ignored. A link to an article, rather than to a file, is not a file download.</p>\n<p>Ads are currently off for every visitor.</p>\n<p>Related: <a href="/imgur-downloader/">Imgur</a>, <a href="/flickr-downloader/">Flickr</a>, <a href="/how-to/wikimedia/">how to download Wikimedia files in bulk</a>, <a href="/terms/">terms</a>.</p>\n',
        [
            ('Does this download a whole Wikipedia article?', 'No. Paste links to file pages (images or video files), not article pages.'),
            ('Are old versions of a Commons file included?', 'No. Only the current file is saved, not earlier uploads from the archive.'),
            ('Can I mix Commons files with YouTube videos?', 'Yes. Up to 33 links on this page, from any mix of supported sites, in one ZIP.'),
            ('What about licences?', 'Many Commons files are freely licensed, but you are still responsible for using a file only as its licence allows. See the terms.'),
        ],
    )


def _add_guides(page, TOOL, LIMITS_TABLE="", hide_soundcloud=False):
    page('/mp3-downloader/', 'MP3 Downloader: Sound From Many Videos at Once',
         'Extract MP3 from many public videos at once. Mix YouTube, TikTok, Instagram and more, up to 33 links, in one ZIP.',
         'MP3 downloader for <span class="m">many links at once</span>',
         f"""
<h1>MP3 downloader for many videos at once</h1>
<p class="lead">Choose Audio (MP3) and paste a list of public video links. The sound is saved as MP3, up to 33 links at once, in one ZIP. You can mix YouTube, TikTok, Instagram, Facebook, X, Vimeo, and Dailymotion in the same list.</p>
{TOOL}
<p class="small">On this page, a video longer than 60 minutes is refused. The audio is extracted at 192 kbps MP3. Photo-only posts are skipped when MP3 is selected, so use Auto if the list also has pictures.</p>
<div class="prose">
<h2>Bulk audio, not one conversion at a time</h2>
<p>Single-link “YouTube to MP3” sites make you repeat the same steps for every address. This page is a bulk MP3 downloader: you add many public links, press Download once, and get one ZIP of MP3 files. A link that has no sound, is private, or is longer than the limit allows is listed in failures.txt; the others still finish.</p>
<p>The format control is the same one on the home page. Audio (MP3) tells the server to keep the sound and drop the picture. It works on public videos from the sites above. It does not unlock paid, members-only, or private audio. It does not download podcasts or music stores that need a login.</p>
<h2>When to use Auto instead</h2>
<p>If your list mixes videos and photo posts, leave Auto selected. Auto saves videos as MP4 (or pictures for photo posts). MP3 mode skips still images, so a Flickr or Instagram photo in an MP3 batch will not produce a picture file.</p>
<p>Related: <a href="/youtube-to-mp3/">YouTube to MP3</a>, <a href="/tiktok-to-mp3/">TikTok to MP3</a>, <a href="/limits/">limits</a>, <a href="/">bulk video downloader</a>.</p>
</div>
""",
         tool=True, crumb='MP3 downloader',
         faq=[
             ('Which sites can I use for MP3?', 'Public videos from YouTube, TikTok, Instagram, Facebook, X, Vimeo, Dailymotion, and other sites this downloader can read. Mix them in one list.'),
             ('What quality is the MP3?', 'The server extracts audio as 192 kbps MP3.'),
             ('Can I convert 33 YouTube links at once?', 'Yes, on this page. '),
             ('Why was a photo post skipped?', 'Audio (MP3) keeps sound and skips still pictures. Use Auto if the list includes photos.'),
         ],
         howto=[
             ('Copy the video links', 'Copy public video addresses from YouTube, TikTok, or any other supported site.'),
             ('Choose Audio (MP3)', 'Add each link, or paste a list into one field. Set the format to Audio (MP3).'),
             ('Download one ZIP', 'Press Download. Your browser saves a ZIP of the MP3 files that worked.'),
         ])

    page('/youtube-to-mp3/', 'YouTube to MP3 Converter: Many Videos at Once',
         'YouTube to MP3 converter for lists of videos. Paste up to 33 YouTube links, get 192 kbps MP3 files in one ZIP. No extension, no login.',
         'YouTube to MP3 converter for <span class="m">a whole list at once</span>',
         f"""
<h1>YouTube to MP3 converter for many videos at once</h1>
<p class="lead">Paste a list of public YouTube or Shorts links, choose Audio (MP3), and save one ZIP of sound files. You can add public TikTok or Instagram video links to the same batch.</p>
{TOOL}
<p class="small">Limits: up to 33 links, up to 60 minutes per video (360p over 10 minutes).</p>
<div class="prose">
<h2>How to convert a YouTube link to MP3</h2>
<h3>Copy the video link</h3>
<p>Open the public video on YouTube, press Share, then Copy link. A youtube.com/watch address, a short youtu.be link, and a youtube.com/shorts link all work. Copy as many videos as you need before you come back.</p>
<h3>Paste the links and choose Audio (MP3)</h3>
<p>Press Add link for each address, or paste several links into one field and they split into rows. Open the format menu in the box above and pick Audio (MP3). If you leave it on Auto or Video (MP4), you get the picture too.</p>
<h3>Download one ZIP</h3>
<p>Press Download. The server takes the sound track of each video and saves it as a 192 kbps MP3, named after the video. When the rows finish, your browser saves one ZIP. On a computer or Android it usually lands in Downloads. On an iPhone, open it in Files.</p>
<h2>What you get</h2>
<p>One MP3 file per video, 192 kbps, with the picture left out. A video that fails does not cancel the others. The reason is shown on that row and written to failures.txt in the ZIP. There is no extension to install and no account on this site, so it works the same on a phone and on a computer.</p>
<h2>YouTube video to MP3, Shorts, and music videos</h2>
<p>A normal public video, a Short, and a public music video are all treated the same way: paste the link and get the sound. If you want the vertical clip instead of only its sound, use the <a href="/youtube-shorts-downloader/">YouTube Shorts downloader</a>. If you want the picture, use <a href="/youtube-video-downloader/">YouTube to MP4</a>.</p>
<p>A video longer than 60 minutes is refused on its row, so a very long mix or a full-length set will not convert here. Members-only videos, private videos, purchased films, and age-restricted videos that ask you to sign in cannot be converted, because the site never logs in to YouTube.</p>
<h2>Not just YouTube</h2>
<p>Unlike a YouTube-only converter, this downloader can put TikTok, Instagram, Vimeo, or other public video links in the same MP3 batch. That is the bulk, multi-network design: one list, one ZIP. See the <a href="/mp3-downloader/">MP3 downloader</a> for the other sites, or the <a href="/youtube-downloader/">YouTube video downloader</a> for MP4.</p>
<p>Convert only videos you made, or that you have the right to save, such as your own uploads or music that is licensed for reuse. See the <a href="/terms/">terms</a>.</p>
<p>Related: <a href="/mp3-downloader/">MP3 downloader</a>, <a href="/how-to/youtube/">YouTube bulk guide</a>, {"" if hide_soundcloud else '<a href="/soundcloud-downloader/">SoundCloud to MP3</a>, '}<a href="/troubleshooting/">troubleshooting</a>.</p>
</div>
""",
         tool=True, crumb='YouTube to MP3',
         faq=[
             ('How do I convert a YouTube link to MP3?', 'Copy the link of a public video, paste it in the box, set the format to Audio (MP3), and press Download. You get a 192 kbps MP3 in a ZIP.'),
             ('Does a playlist link convert every video?', 'No. A link to one video in a playlist converts that video only. A playlist page (youtube.com/playlist?list=…), a channel, or a Mix is not downloaded: that row says collections are not supported, so paste each video link separately. Add each video you want, up to 33 on this page.'),
             ('What is the MP3 quality?', '192 kbps. The sound comes from the audio that YouTube already serves for the video, so a low-quality upload stays low quality.'),
             ('Are Shorts supported?', 'Yes. A public Shorts link is treated like any other public YouTube video.'),
             ('How long can the video be?', 'Up to 60 minutes. A video over 10 minutes is saved at 360p (MP3 keeps the full audio). A video over 60 minutes is refused on its row, and the other links still finish.'),
             ('Can I mix TikTok links into a YouTube to MP3 batch?', 'Yes. Every public video this downloader can read can share the same MP3 batch.'),
             ('Do I need an extension or an account?', 'No. It runs in your browser page, with no extension and no login on this site.'),
             ('Is this free?', 'Yes, with the limits above.'),
         ],
         howto=[
             ('Copy the YouTube links', 'Press Share, then Copy link, on each public video or Short.'),
             ('Choose Audio (MP3)', 'Paste up to 33 links into the box and set the format to Audio (MP3).'),
             ('Download one ZIP', 'Press Download. Your browser saves a ZIP of 192 kbps MP3 files.'),
         ])

    page('/tiktok-to-mp3/', 'TikTok to MP3: Sound From Many Videos at Once',
         'Save the sound of many public TikTok videos as MP3 at once. Paste up to 33 links, or mix other sites, in one ZIP.',
         'TikTok to MP3 for <span class="m">many videos at once</span>',
         f"""
<h1>TikTok to MP3 for many videos at once</h1>
<p class="lead">Paste public TikTok video links, choose Audio (MP3), and save the sound in one ZIP. You can add YouTube or Instagram video links to the same list — unlike TikTok-only sites that take one address at a time.</p>
{TOOL}
<p class="small">Photo slideshows have no useful soundtrack for this mode and are skipped. Use Auto on the <a href="/tiktok-downloader/">TikTok downloader</a> if you want the pictures.</p>
<div class="prose">
<h2>Many TikTok links, one ZIP of MP3 files</h2>
<p>On TikTok, open a public video, use Share, then Copy link. A vm.tiktok.com short link is fine when it points at a public video. Add up to 33 links on this page. Set the format to Audio (MP3). The server keeps the sound as 192 kbps MP3 and drops the picture.</p>
<p>Private, friends-only, or login-gated videos cannot be converted. Age or region blocks show on that row. The rest of the batch continues. Stories are not supported, because this site does not log in to TikTok.</p>
<p>Related: <a href="/tiktok-downloader/">TikTok video downloader</a>, <a href="/tiktok-downloader-no-watermark/">TikTok without watermark</a>, <a href="/mp3-downloader/">MP3 downloader</a>, <a href="/tiktok-to-mp4/">TikTok to MP4</a>, <a href="/how-to/tiktok/">TikTok bulk guide</a>, <a href="/compare-downloaders/">how this differs from single-link tools</a>.</p>
</div>
""",
         tool=True, crumb='TikTok to MP3',
         faq=[
             ('Can I convert 33 TikTok videos at once?', 'Yes, on this page, as long as each video is public and within the duration limit.'),
             ('Does this remove the watermark from the video?', 'MP3 mode saves only the sound, so there is no picture and no watermark. For an MP4 without the TikTok watermark, use the <a href="/tiktok-downloader-no-watermark/">TikTok downloader without watermark</a> with Auto or Video (MP4).'),
             ('Can I add YouTube links in the same list?', 'Yes. This is a multi-network bulk downloader, not a TikTok-only tool.'),
             ('What about TikTok photo posts?', 'Use Auto on the TikTok downloader if you want the pictures. MP3 mode skips still slideshows.'),
         ])

    page('/troubleshooting/', 'Troubleshooting Downloads | Bulk Media Downloader',
         'Fix common bulk download errors: private posts, length limits, rate limits, failed rows, and ZIP issues. Accurate to this site.',
         'Troubleshooting bulk downloads',
         f"""
<h1>Troubleshooting bulk downloads</h1>
<p class="lead">When one link in a list fails, the others should still finish. The reason is on that row and in failures.txt inside the ZIP. This page lists the messages this site actually shows.</p>
{TOOL}
<ol class="steps">
 <li><h3>Paste the public links</h3>Add or paste the addresses that failed, or a new list, up to 33 on this page.</li>
 <li><h3>Download again</h3>Press Download and keep the tab open. If you already have most files, retry only the failed rows.</li>
 <li><h3>Read the row and failures.txt</h3>The reason is on that row and in failures.txt inside the ZIP.</li>
</ol>
{LIMITS_TABLE}

<div class="prose">
<h2>Read the row, not just the ZIP</h2>
<p>Each link has its own status. A failed row does not cancel the batch. When the ZIP is ready, failures.txt lists the addresses that did not work. Retry only those links, or wait if the site is rate-limiting you.</p>
<h2>Private, login, or age-restricted posts</h2>
<p>This site never logs in to YouTube, Instagram, TikTok, or the other networks. If a post is private, friends-only, members-only, or shown only after a login, it cannot be saved. Age-restricted YouTube videos that ask you to sign in are skipped for the same reason. Stories and Highlights are not supported. Use a public link that opens in a private browser window without an account.</p>
<h2>Length, quality, and hourly limits</h2>
<p>On this page a video longer than 60 minutes is refused, and quality stops at 720p (720×1280 for a vertical Short). A batch stops at 33 links. From one address you can start about 120 links per hour.</p>
<h2>“The site is limiting downloads right now”</h2>
<p>Instagram, and sometimes other sites, slow down or block data-center addresses. Wait a few minutes and retry only the failed rows. Do not keep resubmitting the whole list or you will hit the hourly cap as well.</p>
<h2>“Nothing to download was found in this post”</h2>
<p>The post may have no public file, the site may have changed the page, or a short YouTube glitch may have occurred. Retry that single link. If it keeps failing, the file is not available to a visitor who is not logged in.</p>
<h2>The ZIP does not appear</h2>
<p>Keep the tab open until the browser saves the file. On a computer it usually lands in Downloads. On iPhone, look in Files. If the ZIP could not be built, the page says so; press Download again. Files the server had to hold are deleted about an hour after the ZIP is ready, so save the ZIP before then.</p>
<p>More detail: <a href="/limits/">limits</a>, <a href="/how-to/youtube/">YouTube</a>, <a href="/how-to/instagram/">Instagram</a>, <a href="/how-to/tiktok/">TikTok</a>, <a href="/faq/">FAQ</a>.</p>
</div>
""",
         howto=[('Paste the public links', 'Add or paste the failed addresses, or a new list, up to 33 on this page.'), ('Download again', 'Press Download and keep the tab open.'), ('Read the row and failures.txt', 'The reason is on that row and in failures.txt inside the ZIP.')],
         tool=True, crumb='Troubleshooting',
         faq=[
             ('Why did only some links fail?', 'Each link is handled on its own. Private, too-long, or blocked posts fail; the rest still go into the ZIP.'),
             ('Can I download Instagram Stories?', 'No. The site does not log in, so Stories and Highlights are skipped.'),
             ('Dailymotion looks low quality', 'Without a Dailymotion login the public file is often 288p. '),
             
         ])

    page('/limits/', 'Download Limits | Bulk Media Downloader',
         'Exact limits on this site: 33 links at once, 720p (360p over 10 minutes), up to 60 minutes per video, about 120 links per hour, about 1 GB per batch.',
         'Download limits on this site',
         f"""
<h1>Download limits on this site</h1>
<p class="lead">These are the limits the server actually enforces. They apply to every supported network, including a mixed list.</p>
{TOOL}
{LIMITS_TABLE}

<div class="prose">
<h2>Free, no account</h2>
<ul>
<li>Up to 33 links in one batch.</li>
<li>Video up to 720p. For a vertical video such as a YouTube Short, that means up to 720×1280 (the cap is on the shorter side).</li>
<li>Up to 60 minutes per video (3600 seconds). A video over 10 minutes is saved at 360p; MP3 keeps the full audio.</li>
<li>About 120 links per hour from one address.</li>
<li>Photos and carousel slides are saved as pictures in Auto mode.</li>
<li>No login to Instagram, YouTube, or the other sites, so private posts and Stories are skipped.</li>
</ul>
<h2>What is not a limit of this site</h2>
<p>A site can still refuse a public request: Instagram rate limits, a deleted post, a region block, or a Dailymotion file that is only 288p without a login. Age-restricted YouTube videos that need a Google login stay unavailable.</p>

</div>
""",
         howto=[('Paste the links', 'Add up to 33 public links.'), ('Check the limits', 'A too-long or too-large video is refused; the other rows still finish.'), ('Download one ZIP', 'Press Download and keep the tab open.')],
         tool=True, crumb='Limits',
         faq=[
             
             ('Is 720p enough for Shorts?', 'A Short is vertical. Up to 720p on this site means up to 720×1280 on this page, not a 360p square.'),
             
         ])

    page('/bulk-download-guide/', 'How to Download Many Videos at Once',
         'How to download many videos at once from YouTube, Instagram, TikTok and more: up to 33 links, mixed sites, one ZIP.',
         'How to download many videos at once',
         f"""
<h1>How to download many videos at once</h1>
<p class="lead">This site is a bulk downloader for several social networks, not a one-link tool and not a TikTok-only page. Paste up to 33 public links, mix the sites, and save one ZIP.</p>
{TOOL}
{LIMITS_TABLE}
<div class="prose">
<h2>Why a list beats one link at a time</h2>
<p>Most downloaders, including well-known TikTok-only sites, take a single address and hand you a single file. If you have twenty Reels, twenty TikToks, and a few YouTube videos, you would repeat the same steps dozens of times. Here the list is the job: add each link, or paste a block of links into one field, and press Download once.</p>
<h2>Mix networks in the same ZIP</h2>
<p>A batch can include YouTube (videos and Shorts), Instagram (Reels, video posts, photos, carousels), TikTok (videos and photo slideshows), Facebook, X, Pinterest, Reddit, Vimeo, Dailymotion, Wikimedia, Imgur, and Flickr. Auto keeps videos as MP4 and photos as pictures. One ZIP arrives in your browser; failed addresses are listed in failures.txt.</p>
<h2>Steps</h2>
<ol>
<li>On each site, open the public post and copy the link (Share, then Copy link, or the address bar).</li>
<li>Paste the first link. Press Add link for the next one, or paste several links at once so they split into rows. This page allows 33 rows.</li>
<li>Leave Auto selected unless you want only MP4 or only MP3.</li>
<li>Press Download and keep the tab open until the browser saves the ZIP.</li>
</ol>
<h2>Limits to keep in mind</h2>
<p>Limits: 720p (360p over 10 minutes), up to 60 minutes per video, 33 links, about 120 links per hour from one address. Private posts, Stories, and login-only videos are skipped.</p>
<p>Per-site guides: <a href="/how-to/youtube/">YouTube</a>, <a href="/how-to/instagram/">Instagram</a>, <a href="/how-to/tiktok/">TikTok</a>, <a href="/how-to/facebook/">Facebook</a>, <a href="/how-to/x/">X</a>. Also <a href="/supported-sites/">supported sites</a>, the <a href="/video-link-downloader/">video link downloader</a> (how to copy a link on a phone or a computer), and <a href="/compare-downloaders/">how this compares to single-link tools</a>.</p>
</div>
""",
         tool=True, crumb='Bulk download guide',
         howto=[
             ('Copy public links', 'Use Share and Copy link, or the address bar, on each site.'),
             ('Build the list', 'Add up to 33 links, from one site or several, in any order.'),
             ('Download one ZIP', 'Press Download. Successful files and failures.txt go into one ZIP.'),
         ],
         faq=[
             ('Can I mix Instagram and YouTube in one job?', 'Yes. That is the main difference from a single-network or single-link downloader.'),
             ('What is in the ZIP?', 'The files that worked, named so you can tell them apart, plus failures.txt for the rows that did not.'),
             ('Do I need an extension?', 'No. The box on this page is the downloader.'),
         ])

    page('/supported-sites/', 'Supported Sites | Bulk Media Downloader',
         'Sites this bulk downloader supports: YouTube, Instagram, TikTok, Facebook, X, Pinterest, Reddit, Vimeo, Dailymotion, Wikimedia, Imgur, Flickr.',
         'Supported sites for bulk download',
         f"""
<h1>Supported sites for bulk download</h1>
<p class="lead">Every site below can share one list, up to 33 links on this page, and land in one ZIP. This is a multi-network bulk downloader, not a TikTok-only page.</p>
{TOOL}
{LIMITS_TABLE}

<div class="prose">
<p>The <a href="/video-link-downloader/">video link downloader</a> uses this same box. It walks through copying a link on a phone or a computer, then pasting one address or up to 33.</p>
<p>The <a href="/mp4-downloader/">MP4 downloader</a> uses this same box when you want the video file, as MP4, from those links.</p>
<h2>Video and photo networks</h2>
<ul>
<li><a href="/youtube-downloader/">YouTube</a> — public videos and Shorts as MP4, or MP3. A playlist link saves that one video, not the whole playlist. Age-restricted videos that need a login are skipped.</li>
<li><a href="/instagram-downloader/">Instagram</a> — public Reels, video posts, photos, and carousel slides. Not Stories, Highlights, or private accounts.</li>
<li><a href="/tiktok-downloader/">TikTok</a> — public videos without the TikTok watermark (see the <a href="/tiktok-downloader-no-watermark/">no-watermark page</a>), and photo slideshows. Not Stories.</li>
<li><a href="/facebook-downloader/">Facebook</a> — public videos (one file, HD when it exists), <a href="/facebook-reels-downloader/">Reels</a>, and public photo posts. facebook.com/reel and fb.watch links work when the Reel is public.</li>
<li><a href="/twitter-downloader/">X (Twitter)</a> — public videos and images, and GIFs saved as looping MP4 (see the <a href="/twitter-gif-downloader/">GIF page</a>).</li>
<li><a href="/pinterest-downloader/">Pinterest</a> — public pins: a <a href="/pinterest-image-downloader/">picture</a>, carousel slides, or <a href="/pinterest-video-downloader/">video</a>.</li>
<li><a href="/reddit-downloader/">Reddit</a> — public videos, <a href="/reddit-image-downloader/">images</a>, and galleries, without a Reddit login.</li>
<li><a href="/vimeo-downloader/">Vimeo</a> — public videos as MP4 or MP3. Login-only Vimeo videos are skipped.</li>
<li><a href="/dailymotion-downloader/">Dailymotion</a> — public videos. Without a Dailymotion login the public file is often only 288p.</li>
<li><a href="/telegram-video-downloader/">Telegram</a> — one public channel post, https://t.me/channel/123. Not the /s web preview, not a private chat or channel, and not a whole channel.</li>
{"" if hide_soundcloud else '<li><a href="/soundcloud-downloader/">SoundCloud</a> — public tracks as MP3, up to 60 minutes. Only for audio you have the right to save.</li>'}
</ul>
<h2>Image libraries</h2>
<ul>
<li><a href="/wikimedia-downloader/">Wikimedia</a> — current public files from Commons or Wikipedia file pages, not old revisions.</li>
<li><a href="/imgur-downloader/">Imgur</a> — public images, albums, and videos.</li>
<li><a href="/flickr-downloader/">Flickr</a> — public photos, including flic.kr short links.</li>
</ul>
<h2>What this site cannot add</h2>
<p>The site does not log in, so private posts, members-only videos, and Stories stay out of reach. Other public links may still work when the downloader can read them, but the list above is what we test and document. Download only what you have the right to save.</p>
<p><a href="/bulk-download-guide/">Bulk download guide</a> · <a href="/limits/">limits</a> · <a href="/how-to/youtube/">per-site guides</a></p>
</div>
""",
         howto=[('Copy a public link', 'Use a link from any supported site in the list on this page.'), ('Paste up to 33 links', 'You can mix networks in one batch.'), ('Download one ZIP', 'Press Download in the box above.')],
         tool=True, crumb='Supported sites')

    page('/compare-downloaders/', 'Bulk vs Single-Link Downloaders',
         'How this multi-network bulk downloader differs from single-link or TikTok-only tools: 33 links, mixed sites, one ZIP, no pop-up ads.',
         'Bulk and multi-network, versus one link at a time',
         f"""
<h1>Bulk and multi-network, versus one link at a time</h1>
<p class="lead">Many popular downloaders take one link from one network. This site is built for a list: up to 33 public links, from several social networks, saved as one ZIP.</p>
{TOOL}
{LIMITS_TABLE}

<div class="prose">
<h2>What this site is for</h2>
<p>If you regularly save many public videos or photos — a folder of Reels, a mix of TikToks and YouTube clips, a set of Reddit or Flickr files — a single-link tool makes you repeat the same paste-and-wait steps for every address. Here you build a list once. Mixed networks are allowed. Failed rows are reported; the rest still finish.</p>
<h2>What a TikTok-only site does well</h2>
<p>A TikTok-only downloader can be a good choice when you have exactly one TikTok address and you only care about that network. This site also saves public TikTok videos (and can take many at once), but it is not limited to TikTok. If you need Instagram, YouTube, Facebook, X, or a mix in the same job, a TikTok-only page will not do that job.</p>
<h2>Honest limits</h2>
<p>This site does not log in, so it cannot save private posts, Stories, or age-restricted YouTube videos that require a Google account. Some single-link sites may appear to handle a login-gated post if they use their own accounts; we do not do that here. Dailymotion often provides only 288p without a login. Quality stops at 720p (360p over 10 minutes) and up to 60 minutes. Those constraints are documented on <a href="/limits/">limits</a> and <a href="/troubleshooting/">troubleshooting</a>.</p>
<h2>Ads and extensions</h2>
<p>Ads are currently off on every page. There is no redirect on load and no full-screen interstitial. You do not install a browser extension. The ZIP is built in your browser.</p>
<p>Open the <a href="/">bulk downloader</a>, read the <a href="/bulk-download-guide/">guide</a>, or go to a network page such as <a href="/tiktok-downloader/">TikTok</a>, <a href="/instagram-downloader/">Instagram</a>, or <a href="/youtube-downloader/">YouTube</a>.</p>
</div>
""",
         howto=[('Paste a list, not one link', 'Add public links from one or more supported sites, up to 33 on this page.'), ('Download one ZIP', 'Press Download. Mixed networks still land in one archive.')],
         tool=True, crumb='Compare downloaders',
         faq=[
             ('Is this only for TikTok?', 'No. TikTok is one of twelve documented sites, and you can mix them in one batch.'),
             ('How many links can I paste?', 'Up to 33, in one ZIP.'),
             ('Do you claim to be faster than every other site?', 'No. Speed depends on the source site and the file. The difference we document is the list: many links, several networks, one ZIP.'),
         ])


def _steps_ol(steps):
    items = ''.join(f'<li><h3>{q}</h3>{a}</li>' for q, a in steps)
    return f'<ol class="steps">{items}</ol>'


def _with_tool(body, tool, table='', steps=None):
    """Put the working paste box (and optional steps/table) under the lead, before the article."""
    import re
    m = re.match(r'(<h1>.*?</h1>\s*<p class="lead">.*?</p>)(.*)', body, re.S)
    extra = tool
    if steps:
        extra += _steps_ol(steps)
    if table:
        extra += table
    if m:
        return m.group(1) + '\n' + extra + m.group(2)
    return body.replace('</h1>', '</h1>\n' + extra, 1)


def _rewrite_howtos(ctx):
    from howto_articles import ARTICLES
    page = ctx['page']
    tool = ctx['TOOL']
    table = ctx.get('LIMITS_TABLE') or ''
    for slug, data in ARTICLES.items():
        body = _with_tool(data['body'], tool, table, data['steps'])
        page(
            f'/how-to/{slug}/',
            data['title'],
            data['desc'],
            data['h1'],
            body,
            crumb=data['crumb'],
            howto=data['steps'],
            faq=data['faq'],
            tool=True,
            canonical=f'https://bulkmediadownloader.com/how-to/{slug}/',
        )


