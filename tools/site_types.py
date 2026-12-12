"""Accurate per-network content-type pages (only for formats the downloader really saves)."""


def register(page, TOOL, LIMITS_TABLE):
    def add(slug, title, desc, h1, lead, crumb, body, faq, howto):
        html = (
            '<section class="hero">\n'
            f'<h1>{h1}</h1>\n'
            f'<p class="lead">{lead}</p>\n'
            f'{TOOL}\n'
            '</section>\n'
            f'{LIMITS_TABLE}\n'
            '<div class="prose">\n'
            f'{body}\n'
            '</div>\n'
        )
        page(slug, title, desc, h1, html, faq=faq, crumb=crumb, howto=howto, tool=True)

    add(
        '/instagram-carousel-downloader/',
        'Instagram Carousel Downloader: Every Slide in a ZIP',
        'Download every slide of a public Instagram carousel, photo or video, from many posts at once, in one ZIP.',
        'Instagram carousel downloader for <span class="m">every slide</span>',
        'Paste public Instagram carousel links and save each slide as its own file, numbered in order, in one ZIP. Mix them with Reels or other sites in the same list.',
        'Instagram carousels',
        """
<h2>One file per slide, in the original order</h2>
<p>A public Instagram carousel is a post with more than one slide. This page saves every slide: a photo stays a picture, and a video slide is saved as MP4. The files are numbered in the order they appear in the post, so you can keep the sequence after you unzip the archive.</p>
<p>The box at the top is the same bulk tool as on the <a href="/instagram-downloader/">Instagram downloader</a>. Paste up to 33 carousel links, or mix carousels with Reels, single photos, YouTube, or TikTok. Auto mode is the right choice, because Audio (MP3) skips still images and would drop photo slides.</p>
<h2>How to copy a carousel link</h2>
<p>Open the public post in Instagram, tap the paper plane or the three dots, then Copy link. Use the post address itself, not a profile or a hashtag page. Stories and Highlights are not supported, even if they contain several frames. Private accounts, and posts that Instagram only shows after a login, cannot be saved.</p>
<h2>What this page will not do</h2>
<p>It does not log in to Instagram. It does not download Stories or Highlights. It does not turn a profile into a list of every carousel the account ever posted; you paste the posts you want, one link per row. If a carousel is unavailable, that row shows the reason and is listed in failures.txt; the rest of the batch still finishes.</p>
<p>Related: <a href="/instagram-photo-downloader/">Instagram photos</a>, <a href="/instagram-reels-downloader/">Reels</a>, <a href="/instagram-to-mp3/">Instagram to MP3</a>, <a href="/instagram-to-mp4/">Instagram to MP4</a>, <a href="/how-to/instagram/">bulk Instagram guide</a>.</p>
""",
        [
            ('Does every slide become its own file?', 'Yes. Photos stay pictures and video slides become MP4, numbered in the same order as the post.'),
            ('Can I mix carousels with Reels in one ZIP?', 'Yes. Paste both in the same list, up to 33 links on this page, and leave Auto selected.'),
            ('Do Stories work here?', 'No. This site does not download Instagram Stories or Highlights.'),
            ('Do I need an Instagram account?', 'No. Only public carousels that open without a login can be saved.'),
        ],
        [
            ('Copy each carousel link', 'Open the public post, then Copy link. Profiles and hashtag pages are not enough.'),
            ('Paste the list', 'Add up to 33 links, or mix them with Reels and other sites. Leave Auto selected.'),
            ('Download the ZIP', 'Each slide is saved as its own file, in order, inside one ZIP.'),
        ],
    )

    add(
        '/facebook-photo-downloader/',
        'Facebook Photo Downloader: Public Pictures in Bulk',
        'Download public Facebook photo posts in bulk. Paste up to 33 links and save the pictures in one ZIP, with no Facebook login.',
        'Facebook photo downloader for <span class="m">public pictures</span>',
        'Save pictures from public Facebook photo posts. Paste up to 33 links, alone or mixed with public videos, and download one ZIP.',
        'Facebook photos',
        """
<h2>Public photo posts, one ZIP</h2>
<p>This page is for public Facebook photo posts. Each picture in a public post is saved as its own image file. If a post also has a video, Auto mode keeps both the pictures and the MP4. Leave Auto selected; Audio (MP3) would skip the photos.</p>
<p>The box is the same bulk tool as the <a href="/facebook-downloader/">Facebook downloader</a>. You can mix photo links with public Facebook videos, or with YouTube and Instagram links, in one list of up to 33 addresses on this page.</p>
<h2>How to copy the link</h2>
<p>Open a photo post that anyone can see without logging in. Use Share, then Copy link. Friends-only posts, private groups, and posts that Facebook only shows after a login cannot be saved, because this site never logs in to Facebook.</p>
<h2>What this page will not do</h2>
<p>It does not download Facebook Stories. It does not open friends-only albums. Facebook often refuses visitors from a data-center address; when that happens the row shows the reason and the rest of the batch continues. A failed address is listed in failures.txt.</p>
<p>Related: <a href="/facebook-downloader/">Facebook videos</a>, <a href="/facebook-reels-downloader/">Facebook Reels</a>, <a href="/facebook-to-mp3/">Facebook to MP3</a>, <a href="/how-to/facebook/">bulk Facebook guide</a>.</p>
""",
        [
            ('Can I save photos from a private post?', 'No. Only photo posts that open without a Facebook login can be saved.'),
            ('What if a post has several pictures?', 'Each public picture is saved as its own file in the ZIP.'),
            ('Can I mix photos and videos?', 'Yes. Leave Auto selected so pictures stay pictures and videos become MP4.'),
            ('Does it download Facebook Stories?', 'No. Stories are not supported.'),
        ],
        [
            ('Copy a public photo link', 'Use Share on a post anyone can open, then Copy link.'),
            ('Add up to 33 links', 'Photo posts can share a batch with videos or other sites.'),
            ('Download the ZIP', 'Leave Auto selected so every public picture is kept.'),
        ],
    )

    add(
        '/reddit-image-downloader/',
        'Reddit Image Downloader: Posts and Galleries',
        'Download public Reddit images and gallery slides in bulk. Paste up to 33 post links and save the pictures in one ZIP.',
        'Reddit image downloader for <span class="m">posts and galleries</span>',
        'Save pictures from public Reddit image posts and galleries. Paste up to 33 links and get every slide in one ZIP.',
        'Reddit images',
        """
<h2>Images and galleries, not text posts</h2>
<p>This page saves pictures from public Reddit posts: a single image, or every slide of a gallery, in the order they appear. A text-only post has nothing to save and is listed as a failure. If a post also has a hosted video, Auto mode keeps the MP4 as well; Audio (MP3) skips still images, so leave Auto selected for picture posts.</p>
<p>Use a reddit.com, redd.it, or v.redd.it link that opens without logging in. Cross-posts can work when the underlying file is public. The box is the same tool as the <a href="/reddit-downloader/">Reddit downloader</a>, so you can mix image posts with Reddit videos or with links from other supported sites.</p>
<h2>What this page will not do</h2>
<p>It does not log in to Reddit. It does not save comments, the post title as a document, or a whole subreddit. A post marked NSFW that Reddit hides until you sign in cannot be saved here. If a row fails, the reason is shown and written to failures.txt; the other rows still finish.</p>
<p>Related: <a href="/reddit-downloader/">Reddit videos</a>, <a href="/imgur-downloader/">Imgur</a>, <a href="/how-to/reddit/">bulk Reddit guide</a>.</p>
""",
        [
            ('Are gallery slides saved separately?', 'Yes. Each public slide becomes its own picture, in the original order.'),
            ('What happens to a text-only post?', 'Nothing is saved for that row. It is listed in failures.txt, and the rest of the batch continues.'),
            ('Do I need a Reddit account?', 'No. Only posts that open without a login can be saved.'),
            ('Can I mix Reddit images with YouTube links?', 'Yes. One list can include every supported site, up to 33 links on this page.'),
        ],
        [
            ('Copy each public post', 'Use a reddit.com, redd.it, or v.redd.it link that opens without logging in.'),
            ('Paste the list', 'Add up to 33 links, mixed with videos or other sites if you want.'),
            ('Download the ZIP', 'Leave Auto selected so gallery slides are kept as pictures.'),
        ],
    )

    add(
        '/pinterest-video-downloader/',
        'Pinterest Video Downloader: Public Video Pins',
        'Download public Pinterest video pins in bulk. Paste up to 33 pin links and save the videos as MP4 in one ZIP.',
        'Pinterest video downloader for <span class="m">public video pins</span>',
        'Paste public Pinterest video pin links and save each pin as MP4, up to 33 at once, in one ZIP. Image pins stay pictures if you leave Auto on.',
        'Pinterest videos',
        """
<h2>Video pins, not a whole board</h2>
<p>This page is for public Pinterest pins that have a video. Each pin is saved as MP4, up to 720p on this page when Pinterest offers that size. Paste the pin address itself. A board, a profile, or a search page is not a single file and will not download the whole board for you; copy each pin you want.</p>
<p>The box is the same bulk tool as the <a href="/pinterest-downloader/">Pinterest downloader</a>. You can mix video pins with image pins, or with YouTube and Instagram links, in one list. Leave Auto selected if the list also contains still images. Choose Audio (MP3) only when you want the sound of a video pin at 192 kbps. Still photos and carousels are covered on the <a href="/pinterest-image-downloader/">Pinterest image downloader</a>.</p>
<h2>What this page will not do</h2>
<p>It does not log in to Pinterest. Secret pins and boards you can only see when signed in cannot be saved. It does not crawl a board and invent a list of every pin. If a pin is unavailable, that row shows the reason and is listed in failures.txt.</p>
<p>Related: <a href="/pinterest-downloader/">Pinterest downloader</a>, <a href="/pinterest-image-downloader/">Pinterest images</a>, <a href="/how-to/pinterest/">bulk Pinterest guide</a>, <a href="/mp3-downloader/">MP3 downloader</a>.</p>
""",
        [
            ('Can I paste a board link and get every pin?', 'No. Copy each public pin you want. A board link is not a list of files.'),
            ('Are image pins saved too?', 'Yes, if you leave Auto selected. Audio (MP3) skips pictures.'),
            ('Do I need a Pinterest account?', 'No. Only public pins that open without a login can be saved.'),
            ('What quality is the video?', 'Up to 720p on this page when Pinterest offers that size. '),
        ],
        [
            ('Copy each video pin', 'Open the public pin and copy the pin link, not a board or a profile.'),
            ('Paste up to 33 links', 'Video pins can share a batch with image pins or other sites.'),
            ('Download the ZIP', 'Video pins become MP4. Leave Auto on if the list also has pictures.'),
        ],
    )

    add(
        '/pinterest-image-downloader/',
        'Pinterest Image Downloader - Save Pin Photos in Bulk',
        'Save public pin photos in bulk. Paste up to 33 links and download one ZIP of pictures. Free, no install.',
        'Pinterest Image Downloader',
        'Paste public Pinterest pin links and save the still photos in one ZIP. A carousel keeps every slide. Up to 33 links, free, with no Pinterest account.',
        'Pinterest images',
        """
<h2>Copy a pin, not a board</h2>
<p>Open the public pin and copy its link. A pin address looks like pinterest.com/pin/&lt;id&gt;. A short pin.it link works when it points at that one pin. On a phone, use Share, then Copy link.</p>
<p>This Pinterest image downloader saves the pins you paste. It does not open a board, a profile, or a search page and download every pin on it. Add each pin link separately, up to 33.</p>
<h2>Still images, carousels, and video pins</h2>
<p>Leave Auto selected. A still pin is saved as a picture: the largest image Pinterest serves publicly for that pin, which is the originals file when the pin lists one. A carousel, or any single pin that holds several photos, saves every slide as its own file. A video pin becomes an MP4, up to 720p (360p over 10 minutes) and up to 60 minutes. Notes for video pins are on the <a href="/pinterest-video-downloader/">Pinterest video downloader</a>. It uses the same box.</p>
<p>The same list works as a Pinterest photo downloader or a Pinterest picture downloader. To download Pinterest images, paste the pin links and press Download once. You get one ZIP.</p>
<h2>Mix pins with other sites</h2>
<p>The box is the same bulk tool as the <a href="/pinterest-downloader/">Pinterest downloader</a>. You can mix pin links with YouTube, Instagram, Flickr, or other supported sites, up to 33, and still get one ZIP. There is no extension and no app. Ads are currently off.</p>
<h2>What fails</h2>
<p>The site never logs in to Pinterest. A pin that only appears after you sign in cannot be saved. A shop pin or an article pin with no public image has nothing to download, and that row says so. A removed pin fails the same way. The reason is on that row and in failures.txt. The other links still finish.</p>
<p>A public pin is not automatically yours to reuse. Download only images you created or have the right to keep. See the <a href="/terms/">terms</a>.</p>
<p>Related: <a href="/pinterest-downloader/">Pinterest downloader</a>, <a href="/pinterest-video-downloader/">Pinterest videos</a>, <a href="/how-to/pinterest/">bulk Pinterest guide</a>.</p>
""",
        [
            ('How do I download Pinterest images?', 'Copy a public pin link, pinterest.com/pin/id or a pin.it link to that pin, paste up to 33, and press Download. Auto saves the still image.'),
            ('Does a carousel save every photo?', 'Yes. A carousel, or one pin with several photos, saves each public slide as its own file in the ZIP.'),
            ('What size is the picture?', 'The largest image Pinterest serves publicly for that pin. When the pin lists an originals file, that is the one saved.'),
            ('Can I paste a board or a profile?', 'No. Add each pin link separately. Boards, profiles, and search pages are not expanded.'),
            ('What if the pin is a video, a shop pin, or login-only?', 'A public video pin is saved as MP4, up to 720p. A shop or article pin with no public image, a removed pin, and a pin that needs a login cannot be saved.'),
        ],
        [
            ('Copy each pin link', 'Copy pinterest.com/pin/id or a pin.it link to one public pin. A board or profile is not enough.'),
            ('Paste up to 33 links', 'Add each pin, or paste a list into one field. Other sites can share the batch.'),
            ('Download one ZIP', 'Leave Auto selected. Still pins and carousel slides are saved as pictures.'),
        ],
    )

    add(
        '/twitter-photo-downloader/',
        'Twitter Photo Downloader: Images From Public X Posts',
        'Download images from public X (Twitter) posts in bulk. Paste up to 33 post links and save the pictures in one ZIP.',
        'Twitter photo downloader for <span class="m">public X posts</span>',
        'Save pictures from public posts on X, formerly Twitter. Paste up to 33 post links and download every image in one ZIP.',
        'X photos',
        """
<h2>Pictures from public posts</h2>
<p>This page saves images attached to public posts on X (twitter.com and x.com links both work). If a post has several pictures, each one is saved as its own file. If the same post also has a video, Auto mode keeps the MP4 as well. A text-only post has nothing to save.</p>
<p>The box is the same tool as the <a href="/twitter-downloader/">Twitter video downloader</a>. You can mix image posts with video posts, or with links from other supported sites, up to 33 at once on this page. Leave Auto selected so pictures are kept; Audio (MP3) skips still images.</p>
<h2>What this page will not do</h2>
<p>It does not log in to X. Protected accounts and posts that only appear when you are signed in cannot be saved. It does not crawl a profile or a whole thread for you; paste the post links you want. Failed rows are listed in failures.txt, and the rest of the batch finishes.</p>
<p>Related: <a href="/twitter-downloader/">X videos</a>, <a href="/how-to/x/">bulk X guide</a>, <a href="/instagram-photo-downloader/">Instagram photos</a>.</p>
""",
        [
            ('Do x.com and twitter.com links both work?', 'Yes. Either form of a public post link is accepted.'),
            ('What if a post has several images?', 'Each public image is saved as its own file in the ZIP.'),
            ('Can I save images from a protected account?', 'No. This site never logs in.'),
            ('Does a profile link download every picture?', 'No. Paste each post you want. A profile is not a list of files.'),
        ],
        [
            ('Copy each public post', 'Tap Share on the X post, then Copy link. x.com and twitter.com both work.'),
            ('Paste up to 33 links', 'Image posts can share a batch with videos or other sites.'),
            ('Download the ZIP', 'Leave Auto selected so every public picture is kept.'),
        ],
    )

    add(
        '/tiktok-photo-downloader/',
        'TikTok Photo Downloader: Public Photo Slideshows',
        'Download public TikTok photo slideshows in bulk. Paste up to 33 links and save every picture in one ZIP.',
        'TikTok photo downloader for <span class="m">public slideshows</span>',
        'Save every picture in a public TikTok photo post. Paste up to 33 links and get the slides in one ZIP, alone or mixed with videos.',
        'TikTok photos',
        """
<h2>Photo posts, slide by slide</h2>
<p>Some public TikTok posts are photo slideshows, not videos. This page saves each picture as its own file, in the order of the slideshow, when TikTok shows the post without a login. Leave Auto selected. Audio (MP3) skips still images, so it is the wrong format for a photo post.</p>
<p>The box is the same bulk tool as the <a href="/tiktok-downloader/">TikTok downloader</a>. You can mix photo posts with regular TikTok videos, or with Instagram and YouTube links, up to 33 on this page. Short vm.tiktok.com links work the same way as full addresses.</p>
<h2>What this page will not do</h2>
<p>It does not log in to TikTok. Private posts and deleted posts are skipped. It does not download a whole profile. If TikTok hides a slideshow until you sign in, that row shows the reason and is listed in failures.txt; the other rows still finish.</p>
<p>Related: <a href="/tiktok-downloader/">TikTok videos</a>, <a href="/tiktok-downloader-no-watermark/">TikTok without watermark</a>, <a href="/tiktok-to-mp3/">TikTok to MP3</a>, <a href="/tiktok-to-mp4/">TikTok to MP4</a>, <a href="/how-to/tiktok/">bulk TikTok guide</a>.</p>
""",
        [
            ('Are slideshow pictures saved separately?', 'Yes. Each public slide becomes its own file, in order.'),
            ('Can I mix photo posts with regular TikTok videos?', 'Yes. Leave Auto selected so pictures stay pictures and videos become MP4.'),
            ('Do short vm.tiktok.com links work?', 'Yes. Short links and full links are both accepted.'),
            ('Can I use Audio (MP3) on a photo post?', 'No. MP3 mode skips still images. Use Auto for photo slideshows.'),
        ],
        [
            ('Copy each photo post', 'Tap Share, then Copy link. Short vm.tiktok.com links work.'),
            ('Paste up to 33 links', 'Photo posts can share a batch with TikTok videos or other sites.'),
            ('Download the ZIP', 'Leave Auto selected so every public slide is kept as a picture.'),
        ],
    )

    add(
        '/vimeo-to-mp3/',
        'Vimeo to MP3: Sound From Many Videos at Once',
        'Convert public Vimeo videos to MP3 at 192 kbps. Paste up to 33 links and save the sound files in one ZIP.',
        'Vimeo to MP3 for <span class="m">a list of public videos</span>',
        'Paste public Vimeo links, choose Audio (MP3), and save the sound of many videos at once, at 192 kbps, in one ZIP.',
        'Vimeo to MP3',
        '\n<h2>Sound only, from public Vimeo videos</h2>\n<p>Choose Audio (MP3) in the box at the top before you press Download. Each public Vimeo video becomes an MP3 at 192 kbps. Password-protected videos, private videos, and Vimeo pages that only open after a login cannot be saved, because this site never logs in to Vimeo.</p>\n<p>You can paste up to 33 links, or mix Vimeo addresses with YouTube or other supported links in the same MP3 batch. The box is the same tool as the <a href="/vimeo-downloader/">Vimeo downloader</a> and the general <a href="/mp3-downloader/">MP3 downloader</a>. If you want the picture as well, use Video (MP4) or Auto instead, and see the Vimeo video page.</p>\n<h2>Limits and failures</h2>\n<p>This page still caps a video at 60 minutes; a longer public video is refused on that row. A failed row is listed in failures.txt, and the rest of the list finishes. Server copies of the files are deleted after about an hour, so keep the ZIP on your device.</p>\n<p>Related: <a href="/vimeo-downloader/">Vimeo videos</a>, <a href="/youtube-to-mp3/">YouTube to MP3</a>, <a href="/mp3-downloader/">MP3 downloader</a>, <a href="/how-to/vimeo/">bulk Vimeo guide</a>.</p>\n',
        [
            ('What bitrate is the MP3?', '192 kbps, from the public sound track Vimeo serves.'),
            ('Do password-protected Vimeo videos work?', 'No. This site never enters a Vimeo password or a login.'),
            ('Can I mix Vimeo and YouTube in one MP3 ZIP?', 'Yes. Paste both in the same list and choose Audio (MP3).'),
            ('What if I want the video as well?', 'Use Auto or Video (MP4) on the Vimeo downloader instead of this MP3 page.'),
        ],
        [
            ('Copy public Vimeo links', 'Open each public video and copy the vimeo.com address. Password pages will not work.'),
            ('Choose Audio (MP3)', 'Paste up to 33 links, or mix them with other sites, then set the format to MP3.'),
            ('Download the ZIP', 'Each public video becomes a 192 kbps MP3 in one archive.'),
        ],
    )

    add(
        '/instagram-to-mp3/',
        'Instagram to MP3: Sound From Reels and Videos',
        'Save the sound of public Instagram Reels and videos as MP3 at 192 kbps. Paste up to 33 links and download one ZIP.',
        'Instagram to MP3 for <span class="m">public Reels and videos</span>',
        'Paste public Instagram Reels or video posts, choose Audio (MP3), and save the sound at 192 kbps in one ZIP.',
        'Instagram to MP3',
        """
<h2>Sound from public Reels and video posts</h2>
<p>Choose Audio (MP3) before you press Download. Each public Reel or video post becomes an MP3 at 192 kbps. Photo posts and photo slides in a carousel are skipped in MP3 mode, because there is no sound track to save. For pictures, use Auto on the <a href="/instagram-photo-downloader/">photo</a> or <a href="/instagram-carousel-downloader/">carousel</a> page instead.</p>
<p>The box is the same bulk tool as the <a href="/instagram-downloader/">Instagram downloader</a>. Paste up to 33 links, or mix Instagram videos with TikTok or YouTube links in one MP3 batch. Only public posts that open without a login can be saved. Stories and Highlights are not supported.</p>
<h2>Limits and failures</h2>
<p>This page caps each item at 60 minutes and 33 links per batch. A Reel that Instagram only shows after a login is skipped, with the reason on that row and in failures.txt. The rest of the list still finishes. Keep the ZIP; server copies are deleted after about an hour.</p>
<p>Related: <a href="/instagram-reels-downloader/">Reels</a>, <a href="/tiktok-to-mp3/">TikTok to MP3</a>, <a href="/mp3-downloader/">MP3 downloader</a>, <a href="/instagram-to-mp4/">Instagram to MP4</a>, <a href="/how-to/instagram/">bulk Instagram guide</a>.</p>
""",
        [
            ('What bitrate is the MP3?', '192 kbps, from the public sound of the Reel or video post.'),
            ('Will a photo post become an MP3?', 'No. MP3 mode skips pictures. Use Auto if the list also contains photos.'),
            ('Do Stories work?', 'No. Instagram Stories and Highlights are not supported.'),
            ('Can I mix Instagram and YouTube in one MP3 ZIP?', 'Yes. Paste both and choose Audio (MP3).'),
        ],
        [
            ('Copy public Reel or video links', 'Open the public post, then Copy link. Photo-only posts have no sound.'),
            ('Choose Audio (MP3)', 'Paste up to 33 links, mixed with other sites if you want, and set MP3.'),
            ('Download the ZIP', 'Each public video becomes a 192 kbps MP3 in one archive.'),
        ],
    )

    add(
        '/facebook-to-mp3/',
        'Facebook to MP3: Sound From Public Videos',
        'Save the sound of public Facebook videos as MP3 at 192 kbps. Paste up to 33 links and download one ZIP. No login.',
        'Facebook to MP3 for <span class="m">public videos</span>',
        'Paste public Facebook video links, choose Audio (MP3), and save the sound at 192 kbps in one ZIP, with no Facebook login.',
        'Facebook to MP3',
        '\n<h2>Sound from public Facebook videos</h2>\n<p>Choose Audio (MP3) before you press Download. Each public Facebook video becomes an MP3 at 192 kbps. Photo posts have no sound track and are skipped in this mode; use Auto on the <a href="/facebook-photo-downloader/">Facebook photo downloader</a> if you want pictures.</p>\n<p>The box is the same tool as the <a href="/facebook-downloader/">Facebook downloader</a>. You can mix Facebook video links with YouTube or other supported sites in one MP3 batch, up to 33 links on this page. The site never logs in to Facebook, so friends-only videos, private groups, and posts that only appear after a login cannot be saved.</p>\n<h2>Limits and failures</h2>\n<p>Facebook often refuses visitors from a data-center address. When that happens the row shows the reason, the address is listed in failures.txt, and the rest of the batch continues. This page caps each video at 60 minutes. Keep the ZIP; server copies are deleted after about an hour.</p>\n<p>Related: <a href="/facebook-downloader/">Facebook videos</a>, <a href="/facebook-reels-downloader/">Facebook Reels</a>, <a href="/facebook-photo-downloader/">Facebook photos</a>, <a href="/mp3-downloader/">MP3 downloader</a>, <a href="/how-to/facebook/">bulk Facebook guide</a>.</p>\n',
        [
            ('What bitrate is the MP3?', '192 kbps, from the public sound track of the video.'),
            ('Can I convert a private Facebook video?', 'No. There is no private-video mode and no Facebook login.'),
            ('What about photo posts?', 'MP3 mode skips pictures. Use Auto on the Facebook photo page instead.'),
            ('Can I mix Facebook and YouTube in one MP3 ZIP?', 'Yes. Paste both and choose Audio (MP3).'),
        ],
        [
            ('Copy public video links', 'Use Share on a video anyone can open, then Copy link.'),
            ('Choose Audio (MP3)', 'Paste up to 33 links, mixed with other sites if you want, and set MP3.'),
            ('Download the ZIP', 'Each public video becomes a 192 kbps MP3 in one archive.'),
        ],
    )

    add(
        '/video-link-downloader/',
        'Video Link Downloader - Download Video via Link',
        'Online video downloader. Download video via link or from a URL. Paste up to 33, pick MP4, MP3, or photos, get one ZIP. Free.',
        'Video Link Downloader',
        'Paste a public video link, or up to 33 links, and download the file. Pick MP4, MP3, or photos. You get one ZIP. Free, in the browser, with no account.',
        'Video link downloader',
        """
<h2>Copy the link on a phone</h2>
<p>Open the public post so you can see the video or the photos without signing in. Use Share, then Copy link. On YouTube, Share is under the video. On Instagram, use the paper plane or the three dots. On TikTok, Facebook, X, and Pinterest, Share is the usual path. If the only share action is to send the post to someone else, open that same post in the phone browser and copy the address from the bar.</p>
<h2>Copy the link on a computer</h2>
<p>Open the post and copy the address from the bar, or use Share and then Copy link. A short link is fine when it points at one public post: youtu.be, vm.tiktok.com, fb.watch, pin.it, or x.com. Copy the post itself. A profile, a channel, a playlist, a board, or an album is not one file.</p>
<h2>Paste one link, or up to 33</h2>
<p>To download a video using a link, paste that one address and press Download. To download a video through several links, press Add link for each one, or paste a block of links into one field and they split into rows. The counter stops at 33. YouTube, Instagram, TikTok, and the other sites below can share that list.</p>
<h2>MP4, MP3, or photos, then one ZIP</h2>
<p>Leave Auto selected when the list mixes videos and photos. Auto saves a video as MP4 and a photo post as pictures. Choose Video (MP4) when you want a video file. Choose Audio (MP3) when you want only the sound; that choice skips still photos. Press Download. Your browser saves one ZIP, usually in Downloads. On an iPhone it opens through Files. A link that fails is listed in failures.txt, and the other links still finish.</p>
<h2>Which sites' links work</h2>
<p>This online video downloader reads public links from the sites we document. It is not a downloader for every website. To download a video from a URL, the URL has to be a public post the tool can read:</p>
<ul>
<li><a href="/youtube-downloader/">YouTube</a> and the <a href="/youtube-video-downloader/">YouTube to MP4</a> page — one public video or Short. A playlist link saves only that one video.</li>
<li><a href="/instagram-downloader/">Instagram</a> — public Reels, video posts, photos, and carousel slides. Not Stories.</li>
<li><a href="/tiktok-downloader/">TikTok</a> — public videos without the TikTok watermark, and photo slideshows. Not Stories.</li>
<li><a href="/facebook-downloader/">Facebook</a> — public videos, Reels, and photo posts.</li>
<li><a href="/twitter-downloader/">X (Twitter)</a> — public videos, images, and GIFs saved as looping MP4.</li>
<li><a href="/pinterest-downloader/">Pinterest</a> — a public pin with a picture, a carousel, or a video.</li>
<li><a href="/reddit-downloader/">Reddit</a> — public videos, images, and galleries.</li>
<li><a href="/vimeo-downloader/">Vimeo</a> — public videos as MP4 or MP3.</li>
<li><a href="/dailymotion-downloader/">Dailymotion</a> — public videos. Without a login the file is often only 288p.</li>
<li><a href="/telegram-video-downloader/">Telegram</a> — one public channel post at https://t.me/channel/123. A /s web-preview link does not work. Private chats and whole channels are not saved.</li>
</ul>
<p>Public photos from <a href="/imgur-downloader/">Imgur</a>, <a href="/flickr-downloader/">Flickr</a>, and <a href="/wikimedia-downloader/">Wikimedia</a> can sit in the same batch when you leave Auto selected. The full list, and the cases we do not cover, is on <a href="/supported-sites/">supported sites</a>. The <a href="/bulk-download-guide/">bulk download guide</a> is the longer version of the paste-and-ZIP steps.</p>
<h2>What a link will not do</h2>
<p>Private posts, members-only videos, and anything that only appears after a login cannot be saved, because this site never logs in. Stories are not supported. A playlist, a profile, a channel, a board, or an album is not expanded into every file it contains. Paste each post you want. If a playlist address also points at one video, only that video is saved.</p>
<h2>Quality and length</h2>
<p>Video on this page is up to 720p. A video longer than 10 minutes is saved at 360p, and a video longer than 60 minutes is refused. There is no 1080p or 4K choice. Photos are the size the site shows to someone who is not logged in, not a hidden original. About 120 links per hour are allowed from one address. The same numbers are on <a href="/limits/">limits</a>.</p>
<p>Download only what you made or have the right to save. See the <a href="/terms/">terms</a>.</p>
<p>Related: <a href="/mp4-downloader/">MP4 downloader</a>, <a href="/youtube-downloader/">YouTube</a>, <a href="/instagram-downloader/">Instagram</a>, <a href="/tiktok-downloader/">TikTok</a>, <a href="/twitter-downloader/">X</a>, <a href="/supported-sites/">supported sites</a>.</p>
""",
        [
            ('How do I download a video via a link?', 'Copy the link of a public post, paste it in the box, and press Download. You get an MP4, an MP3, or pictures inside one ZIP, depending on the format you picked.'),
            ('Can I download a video from a URL on my phone?', 'Yes. Copy the link in the phone browser or with Share, then paste it on this page in Chrome, Safari, Firefox, or Edge. Nothing to install.'),
            ('How many links can I paste?', 'Up to 33 in one batch, and about 120 links per hour from one address. You get one ZIP.'),
            ('Which sites work?', 'Public links from YouTube, Instagram, TikTok, Facebook, X, Pinterest, Reddit, Vimeo, Dailymotion, and the photo libraries on the supported sites page. This is not a downloader for every website.'),
            ('Will a playlist, profile, or channel link download everything?', 'No. Those links are not expanded. A playlist link that points at one video saves only that video. Paste each post yourself.'),
            ('Can I get 1080p or 4K?', 'No. Video stops at 720p. A video over 10 minutes is saved at 360p, and a video over 60 minutes is refused.'),
            ('Are private posts and Stories supported?', 'No. This site does not log in, so private posts, login-only videos, and Stories are skipped.'),
            ('Where is the ZIP saved?', 'Your browser saves it, usually in Downloads. On an iPhone it opens through Files.'),
        ],
        [
            ('Copy the link', 'On a phone, use Share and Copy link. On a computer, copy the address of one public post.'),
            ('Paste up to 33 links', 'Add each link, or paste a list into one field. Leave Auto on for a mix of video and photos.'),
            ('Download one ZIP', 'MP4 keeps the video, MP3 keeps the sound, and Auto also keeps photos.'),
        ],
    )

    add(
        '/mp4-downloader/',
        'MP4 Downloader - Download Videos as MP4 from a Link',
        'Video downloader MP4. Paste a link to MP4 or a URL to MP4. Up to 33 public videos, one ZIP. YouTube up to 720p. Free, no login. Not a local file converter.',
        'MP4 Downloader',
        'Paste a public video link, or up to 33 links, choose Video (MP4), and save the files in one ZIP. Free, in the browser, with no account.',
        'MP4 downloader',
        """
<h2>What this MP4 downloader does</h2>
<p>Paste the address of a public video and the page saves an MP4. This is a video downloader MP4 for one link or for up to 33: one Download click builds one ZIP. YouTube, Instagram, TikTok, Facebook, X, and the other sites below can share that list.</p>
<p>A link to MP4 here means the address of a post, not a file already on your phone or computer. A URL to MP4 is the same job: the URL has to be a public post this downloader can read. It does not convert a local MKV, MOV, or AVI file into MP4. The box reads links. It does not open a file from your device.</p>
<h2>On a phone</h2>
<p>Open the public post on your phone, so you can see the video without signing in. Use Share, then Copy link. On YouTube, Share is under the video. On Instagram, use the paper plane or the three dots. On TikTok, Facebook, and X, Share is the usual path. If the only share action is to send the post to someone else, open that same post in the phone browser and copy the address from the bar.</p>
<p>Come back to this page and paste the link. Press Add link for each extra address, up to 33. Set the format to Video (MP4). Press Download. On an iPhone the ZIP opens through Files. On Android it lands in the browser's Downloads folder. Nothing to install, and no account on this site.</p>
<h2>On a computer</h2>
<p>Open the post and copy the address from the bar, or use Share and then Copy link. A short link is fine when it points at one public post: youtu.be, vm.tiktok.com, fb.watch, or x.com. Copy the post itself. A profile, a channel, a playlist, a board, or an album is not one video.</p>
<p>Paste the first link. Press Add link for the next one, or paste a block of links into one field and they split into rows. The counter stops at 33. Set Video (MP4). The quality menu offers up to 720p, or 480p or 360p for a smaller file. Press Download. The browser saves one ZIP, usually in Downloads. A link that fails is listed in failures.txt, and the other links still finish.</p>
<h2>Which links come back as MP4</h2>
<p>Choose Video (MP4) when every row is a video. Auto also saves a video as MP4, and it keeps photos when a post is a picture, so leave Auto on if the list mixes both. Video (MP4) asks for a video file. A photo-only post has nothing to save in that mode. This is not a downloader for every website. The full list, and the cases we do not cover, is on <a href="/supported-sites/">supported sites</a>.</p>
<ul>
<li><a href="/youtube-video-downloader/">YouTube videos</a> — one public video as MP4. A playlist link is not expanded. The <a href="/youtube-shorts-downloader/">YouTube Shorts to MP4</a> page covers a public Short.</li>
<li><a href="/instagram-downloader/">Instagram to MP4</a> — public Reels and video posts. Not Stories or Highlights.</li>
<li><a href="/tiktok-downloader/">TikTok to MP4</a> — public videos, saved without the TikTok watermark. Not Stories. A photo slideshow stays pictures when you leave Auto selected.</li>
<li><a href="/facebook-downloader/">Facebook to MP4</a> — public videos and <a href="/facebook-reels-downloader/">Reels</a>, one MP4 per video.</li>
<li><a href="/twitter-downloader/">Twitter to MP4</a> — public videos, and GIFs saved as a short looping MP4. Images stay pictures when Auto is selected.</li>
<li><a href="/pinterest-video-downloader/">Pinterest</a> — a public video pin. A picture pin is not an MP4.</li>
<li><a href="/reddit-downloader/">Reddit</a> — a public video. Galleries of images stay pictures in Auto.</li>
<li><a href="/vimeo-downloader/">Vimeo</a> — a public video. Password-protected and login-only videos are skipped.</li>
<li><a href="/dailymotion-downloader/">Dailymotion</a> — a public video. Without a login the file is often only 288p.</li>
</ul>
<h2>Quality, by site</h2>
<p>The cap on this page is 720p. There is no 1080p and no 4K. A video longer than 10 minutes is saved at 360p, and a video longer than 60 minutes is refused. You can pick 480p or 360p in the menu when you want a smaller file. The same numbers are on <a href="/limits/">limits</a>.</p>
<p>YouTube follows that cap: up to 720p, 360p when the video is over 10 minutes, and nothing over 60 minutes. Instagram, TikTok, Facebook, X, Pinterest, Reddit, and Vimeo use the same ceiling. Facebook saves one file, the public HD copy when Facebook offers one that fits the cap, otherwise the smaller public file. TikTok's MP4 is the copy without the TikTok watermark. Dailymotion is the exception on height: without a Dailymotion login the public file is often only 288p, which is below 720p, and this site does not log in to fetch a taller one.</p>
<h2>What does not work</h2>
<p>Private posts, members-only videos, and anything that only appears after a login cannot be saved, because this site never logs in. Stories are not supported on Instagram, TikTok, or Facebook. A playlist, a profile, a channel, a board, or an album is not expanded into every file it contains. Paste each post you want. If a playlist address also points at one video, only that video is saved.</p>
<p>This page will not convert a file you already have. An MKV, MOV, or AVI sitting in your downloads folder is not a link. Pasting a file path, or dropping the file onto the page, does not turn it into MP4.</p>
<h2>MP4 or MP3</h2>
<p>Video (MP4) keeps the picture and the sound in one file that plays in a normal player. When a site stores them apart, the server joins them before the ZIP is built. Audio (MP3) keeps only the sound, at 192 kbps, and skips still photos. For a sound-only batch, use the <a href="/mp3-downloader/">MP3 downloader</a>.</p>
<p>Keep the ZIP. Files the server has to hold are deleted after about an hour. About 120 links per hour are allowed from one address. Download only what you made or have the right to save. See the <a href="/terms/">terms</a>. If you want the steps for copying a link, the <a href="/video-link-downloader/">video link downloader</a> walks through that. This page is about the MP4 you get back.</p>
<p>Related: <a href="/facebook-downloader/">Facebook to MP4</a>, <a href="/instagram-downloader/">Instagram to MP4</a>, <a href="/instagram-to-mp4/">Instagram to MP4 converter</a>, <a href="/tiktok-downloader/">TikTok to MP4</a>, <a href="/tiktok-to-mp4/">TikTok to MP4 converter</a>, <a href="/twitter-downloader/">Twitter to MP4</a>, <a href="/youtube-shorts-downloader/">YouTube Shorts to MP4</a>, <a href="/supported-sites/">supported sites</a>.</p>
""",
        [
            ('How do I download a video as MP4 from a link?', 'Copy the link of one public video, paste it in the box, set Video (MP4), and press Download. You get an MP4 inside one ZIP.'),
            ('Can I turn a URL into MP4?', 'Yes, when the URL is a public post on a site this downloader reads. A URL to a private post, a playlist, or a file on your computer does not become an MP4.'),
            ('Will it convert an MKV, MOV, or AVI file on my computer?', 'No. This is a link downloader. It does not convert local files to MP4.'),
            ('How many videos can I save at once?', 'Up to 33 links in one batch, and about 120 links per hour from one address. Successful files share one ZIP.'),
            ('Which sites return an MP4?', 'Public videos from YouTube, Instagram, TikTok, Facebook, X, Pinterest, Reddit, Vimeo, and Dailymotion. Photo posts are not MP4. This is not a downloader for every website. See supported sites.'),
            ('Can I get 1080p or 4K?', 'No. Video stops at 720p. A video over 10 minutes is saved at 360p, and a video over 60 minutes is refused. Dailymotion without a login is often only 288p.'),
            ('Are playlists, profiles, and Stories supported?', 'No. Playlists, profiles, channels, and albums are not expanded. Stories, private posts, and login-only videos are skipped.'),
            ('What is the difference between MP4 and MP3?', 'MP4 keeps the picture and the sound. MP3 keeps only the sound, at 192 kbps. Use the MP3 downloader for a sound-only batch.'),
        ],
        [
            ('Copy a public video link', 'On a phone, use Share and Copy link. On a computer, copy the address of one public post.'),
            ('Choose Video (MP4)', 'Paste up to 33 links. Set Video (MP4), or leave Auto on if the list also has photos.'),
            ('Download one ZIP', 'Your browser saves one ZIP of the MP4 files that worked.'),
        ],
    )

    add(
        '/telegram-video-downloader/',
        'Telegram Video Downloader - Save Videos from t.me Links',
        'Paste a public t.me post to download Telegram video as MP4. Up to 33 links, one ZIP, no sign-up. Remove /s from web-preview links.',
        'Telegram Video Downloader',
        'Paste a public Telegram channel post, or up to 33 links, and save each video as MP4 in one ZIP. No sign-up. The file comes from Telegram\'s CDN.',
        'Telegram video downloader',
        """
<h2>How to download a Telegram video by link</h2>
<p>Copy the link of one public channel post, paste it in the box, and press Download. You get that post's MP4 inside one ZIP. This page is a Telegram downloader for the post link. It is not an app to install, and you do not sign up.</p>
<ol class="steps">
<li><h3>Copy the post link</h3>In the Telegram app on iPhone or Android, long-press the post, then tap Copy Link. On Telegram Desktop or Telegram Web, right-click the post and choose Copy Post Link.</li>
<li><h3>Paste up to 33 links</h3>One post per line. Press Add link for the next address, or paste a block of links into one field and they split into rows. A Telegram link download uses that post address, not the channel name on its own. You can mix other sites in the same list.</li>
<li><h3>Download one ZIP</h3>Press Download once. Your browser saves one ZIP. On an iPhone it opens through Files. On Android and on a computer it lands in Downloads.</li>
</ol>
<p>A link that fails is listed in failures.txt, and the other links still finish.</p>
<h2>Which links work</h2>
<p>The link that works is one post in a public channel. The address is https://t.me/, then the channel name, then a slash, then the post number. https://t.me/telegram/295 is that kind of link, and the file saved from it is the post's MP4. The file is delivered straight from Telegram's CDN.</p>
<p>The web-preview form does not work. An address with /s/ in it, such as https://t.me/s/telegram/295, returns nothing to download. Delete the /s so the link is https://t.me/telegram/295, then paste it again.</p>
<ul>
<li>Works: https://t.me/channel/123, a public channel and one post number.</li>
<li>Does not work: https://t.me/s/channel/123. Remove /s.</li>
<li>Does not work: a channel with no post number, such as https://t.me/channel. That address is the whole channel.</li>
<li>Does not work: a private chat, a private group, a private channel, a secret chat, or an invite link.</li>
</ul>
<h2>Many videos at once</h2>
<p>This is the same box as every other page. Paste up to 33 links, one per line. The list can mix a Telegram post with YouTube, Instagram, TikTok, or another site this downloader reads. One Download click builds one ZIP. There is no sign-up and nothing to install.</p>
<p>A whole channel is not a batch. Collections are not supported, so a channel link is not opened and turned into every post. Copy each post you want and paste those links separately.</p>
<h2>Quality and the MP4</h2>
<p>A public channel post that has a video is saved as MP4. The quality menu offers up to 720p, or 480p or 360p when you want a smaller file. A video longer than 10 minutes is saved at 360p, and a video longer than 60 minutes is refused. There is no 1080p and no 4K. The same numbers are on <a href="/limits/">limits</a>.</p>
<p>The MP4 is the public file for that post, delivered straight from Telegram's CDN. Choose Video (MP4) when every row is a video, or leave Auto selected. Audio (MP3) keeps only the sound, at 192 kbps. A post with no public video has nothing to save, and that row is listed in failures.txt.</p>
<h2>Private channels and limits</h2>
<p>This site never logs in to Telegram. A private chat, a private group, a private channel, a secret chat, and an invite link cannot be saved. Anything that only appears after you sign in is skipped. There is no private-video mode.</p>
<p>About 120 links per hour are allowed from one address. One batch stops at 33 links and about 1 GB. Files the server has to hold are deleted after about an hour, so keep the ZIP on your device. The other rows still finish when one post fails.</p>
<h2>On a phone and on a computer</h2>
<p>On iPhone or Android, open the public channel in the Telegram app, long-press the post, and tap Copy Link. Come back to this page in Chrome, Safari, Firefox, or Edge and paste it.</p>
<p>On Telegram Desktop or Telegram Web, right-click the post and choose Copy Post Link. You can also copy a t.me address from the browser bar when it already has the channel name and the post number, and when it does not contain /s/.</p>
<p>On a computer the ZIP usually lands in Downloads. On an iPhone it opens through Files. Android saves it to the browser's Downloads folder.</p>
<p>Download only a video you made or have the right to save. A public link is not permission to keep someone else's work. See the <a href="/terms/">terms</a>.</p>
<p>Related: <a href="/video-link-downloader/">video link downloader</a>, <a href="/mp4-downloader/">MP4 downloader</a>, <a href="/twitter-downloader/">X</a>, <a href="/supported-sites/">supported sites</a>.</p>
""",
        [
            ('How do I download a Telegram video from a t.me link?', 'Copy the post link, paste it in the box, and press Download. A public channel post such as https://t.me/telegram/295 comes back as that post\'s MP4 inside one ZIP.'),
            ('Which Telegram link format works?', 'One post in a public channel: https://t.me/channel/123, with the channel name and the post number. Copy Link on a phone and Copy Post Link on Desktop or Web produce that address.'),
            ('Why does a t.me/s link say nothing to download?', 'https://t.me/s/channel/123 is the web-preview address. Remove /s so the link is https://t.me/channel/123, then paste it again.'),
            ('Can I save a private chat, group, channel, or secret chat?', 'No. This site does not log in to Telegram. Private chats, private groups, private channels, secret chats, and invite links cannot be saved.'),
            ('Can I download a whole Telegram channel?', 'No. Collections are not supported. A channel address without a post number does not become every video in that channel. Paste each post link on its own line.'),
            ('How many Telegram videos can I save at once?', 'Up to 33 links in one batch, one per line, and about 120 links per hour from one address. One Download click builds one ZIP. You can mix Telegram posts with links from other sites. No sign-up.'),
            ('What file do I get, and at what quality?', 'An MP4, delivered straight from Telegram\'s CDN. The menu offers up to 720p, or 480p or 360p for a smaller file. A video over 10 minutes is saved at 360p. A video over 60 minutes is refused. There is no 1080p or 4K.'),
            ('Do I need to install a Telegram downloader?', 'No. Nothing to install, and no account on this site. Paste the link in your browser. A post that only opens after a Telegram login cannot be saved.'),
        ],
        [
            ('Copy the post link', 'On iPhone or Android, long-press the post and tap Copy Link. On Telegram Desktop or Web, right-click the post and choose Copy Post Link.'),
            ('Paste up to 33 links', 'One public post per line, as https://t.me/channel/123. Remove /s from a web-preview link. Other sites can share the list.'),
            ('Download one ZIP', 'Press Download once. Your browser saves one ZIP of the MP4 files that worked.'),
        ],
    )

    add(
        '/instagram-to-mp4/',
        'Instagram to MP4 Converter - Download Videos as MP4',
        'Instagram to MP4 converter. Paste public Reels or video links, up to 33, and save Reels to MP4 in one ZIP. Up to 720p, no login.',
        'Instagram to MP4',
        'Paste a public Instagram Reel or video post, or up to 33 links, choose Video (MP4), and save the files in one ZIP.',
        'Instagram to MP4',
        """
<h2>How to save an Instagram video as MP4</h2>
<p>Copy the link of one public Reel or video post, paste it in the box, set the format to Video (MP4), and press Download. You get that post's MP4 inside one ZIP. This page is an Instagram to MP4 converter for the video file. It is not an app to install, and you do not sign up.</p>
<ol class="steps">
<li><h3>Copy the post link</h3>In the Instagram app, open the Reel or the video post, tap the paper plane or the three dots, then Copy link. On a computer, copy the address from the bar. A reel link, a /p/ post link, and a short instagr.am link to that one public post all work.</li>
<li><h3>Paste one link, or up to 33</h3>Press Add link for each extra address, or paste a block of links into one field and they split into rows. The counter stops at 33. An Instagram link to MP4 is that post address. A username, a profile, or a hashtag page is not a file.</li>
<li><h3>Choose Video (MP4) and download one ZIP</h3>Set the format to Video (MP4). Press Download once. Your browser saves one ZIP. On an iPhone it opens through Files. On Android and on a computer it lands in Downloads.</li>
</ol>
<p>A link that fails is listed in failures.txt, and the other links still finish.</p>
<h2>The MP4 you get</h2>
<p>A public Reel or a public video post becomes one MP4. Instagram often stores the picture and the sound apart. When that happens, the server joins them into one file before the ZIP is built, so it plays in a normal player. A Reel stays vertical, in the same shape as on Instagram.</p>
<p>The Instagram MP4 is the public copy Instagram shows to someone who is not logged in. It is not a hidden original, and this page does not turn it into 1080p or 4K. This Instagram MP4 downloader reads the post you paste. The <a href="/instagram-downloader/">Instagram downloader</a> is the same box when the list also has photos. This page is about the video file.</p>
<h2>Reels and video posts</h2>
<p>An Instagram Reel to MP4 is the same job as a video post: copy the link and paste it here. Instagram Reels to MP4 works as a list too. Paste several Reel links, up to 33, and they share one ZIP. Notes for a Reel-only list are on the <a href="/instagram-reels-downloader/">Instagram Reels downloader</a>. It uses the same box.</p>
<p>To convert an Instagram video to MP4, the address has to be one public post. Copy each Reel or video you want. An Instagram video download as MP4 starts from that link, not from the account name.</p>
<h2>Quality</h2>
<p>The cap on this page is 720p. The quality menu also offers 480p and 360p when you want a smaller file. A video longer than 10 minutes is saved at 360p, and a video longer than 60 minutes is refused. There is no 1080p and no 4K. If Instagram only offers a shorter public file, that is the file you get. The same numbers are on <a href="/limits/">limits</a>.</p>
<h2>One link or many, one ZIP</h2>
<p>Paste one link when you have one post. Paste up to 33 when you have a list. One Download click builds one ZIP. Instagram is read one post at a time, so a long list can take a few minutes. If Instagram starts refusing requests, wait and retry the rows that failed. The other rows still finish.</p>
<p>About 120 links per hour are allowed from one address. One batch stops at about 1 GB. Files the server has to hold are deleted after about an hour, so keep the ZIP on your device. You can mix a public Instagram video with another site this downloader reads, in the same list.</p>
<h2>Carousel videos</h2>
<p>A carousel can mix photos and video slides. Each video slide is saved as its own MP4. The slides are not joined into one long video. A photo slide is not an MP4, so Video (MP4) does not keep it. If you also want the pictures, leave Auto selected on the <a href="/instagram-carousel-downloader/">Instagram carousel downloader</a>. That page saves photo slides as pictures and video slides as separate MP4s.</p>
<h2>Stories, Highlights, and private accounts</h2>
<p>This site does not log in to Instagram. Stories and Highlights are not supported. A private account, and a post that only appears after you sign in, cannot be saved. There is no private-video mode. If you cannot open the post without logging in, this page cannot open it either. A photo-only post has no video file in Video (MP4) mode, and that row is listed in failures.txt.</p>
<h2>The video file, or only the sound</h2>
<p>Video (MP4) keeps the picture and the sound in one file. Audio (MP3) keeps only the sound, at 192 kbps, and skips photos. For a sound-only batch, use <a href="/instagram-to-mp3/">Instagram to MP3</a>. The <a href="/mp4-downloader/">MP4 downloader</a> is the same box for videos from other sites.</p>
<p>Download only a video you made or have the right to save. A public link is not permission to keep someone else's work. See the <a href="/terms/">terms</a>. The longer steps for a mixed Instagram list are on the <a href="/how-to/instagram/">bulk Instagram guide</a>.</p>
<p>Related: <a href="/instagram-downloader/">Instagram downloader</a>, <a href="/instagram-reels-downloader/">Reels</a>, <a href="/instagram-to-mp3/">Instagram to MP3</a>, <a href="/mp4-downloader/">MP4 downloader</a>, <a href="/instagram-carousel-downloader/">Instagram carousels</a>, <a href="/how-to/instagram/">bulk Instagram guide</a>.</p>
""",
        [
            ('How do I convert an Instagram video to MP4?', 'Copy the link of a public Reel or video post, paste it in the box, set Video (MP4), and press Download. You get an MP4 inside one ZIP.'),
            ('Can I save an Instagram Reel as MP4?', 'Yes. A public Reel is saved as one vertical MP4, up to 720p. Paste several Reel links, up to 33, and they share one ZIP.'),
            ('What does an Instagram link have to look like?', 'One public post: a reel link, a /p/ post link, or a short instagr.am link to that post. A profile, a hashtag, or an explore page is not a file.'),
            ('What quality is the MP4?', 'Up to 720p. You can pick 480p or 360p for a smaller file. A video over 10 minutes is saved at 360p. A video over 60 minutes is refused. There is no 1080p or 4K. If Instagram only offers a shorter public file, that is what you get.'),
            ('Does a carousel become one MP4?', 'No. Each video slide is its own MP4. Photo slides are not videos. To keep the pictures as well, use Auto on the Instagram carousel downloader.'),
            ('Can I download Stories, Highlights, or a private account?', 'No. This site does not log in to Instagram, so Stories, Highlights, private accounts, and posts that only appear after a login are skipped.'),
            ('Can I keep only the sound?', 'Yes. Choose Audio (MP3), or use the Instagram to MP3 page. That saves the sound at 192 kbps and skips photos.'),
        ],
        [
            ('Copy the post link', 'Open a public Reel or video post, then Copy link. A profile or a hashtag page is not enough.'),
            ('Paste up to 33 links', 'Add each post, or paste a list into one field. Other sites can share the batch.'),
            ('Choose Video (MP4)', 'Press Download once. Your browser saves one ZIP of the MP4 files that worked.'),
        ],
    )

    add(
        '/tiktok-to-mp4/',
        'TikTok to MP4 - Download TikTok Videos as MP4 (No Watermark)',
        'TikTok to MP4 converter. Paste public video links, up to 33, and save them with this TikTok MP4 downloader. No watermark, up to 720p.',
        'TikTok to MP4 Converter',
        'Paste a public TikTok video, or up to 33 links, choose Video (MP4), and save the files in one ZIP.',
        'TikTok to MP4',
        """
<h2>How to save a TikTok video as MP4</h2>
<p>Copy the link of one public video, paste it in the box, set the format to Video (MP4), and press Download. You get that video's MP4 inside one ZIP. This page is a TikTok to MP4 converter for the video file. It is not an app to install, and you do not sign up.</p>
<ol class="steps">
<li><h3>Copy the video link on a phone or a computer</h3>On a phone, open the public video in the TikTok app, tap Share, then Copy link. A full tiktok.com/@name/video/… address works, and so does a short vm.tiktok.com or vt.tiktok.com link when it points at that one video. On a computer, open the same public video on tiktok.com and copy the address from the bar. A username, a profile, a sound page, or a search page is not a file.</li>
<li><h3>Paste one link, or up to 33</h3>Press Add link for each extra address, or paste a block of links into one field and they split into rows. The counter stops at 33. A TikTok link to MP4 is that video address. You do not paste a username, and you do not connect a TikTok account.</li>
<li><h3>Choose Video (MP4) and download one ZIP</h3>Set the format to Video (MP4). Press Download once. Your browser saves one ZIP. On an iPhone it opens through Files. On Android and on a computer it lands in Downloads.</li>
</ol>
<p>A link that fails is listed in failures.txt, and the other links still finish.</p>
<h2>The MP4, without the TikTok watermark</h2>
<p>A public TikTok video becomes one MP4, with the picture and the sound in the same file, so it plays in a normal player. Every TikTok video this site saves is the clean file TikTok serves to its own player. That file does not carry the TikTok logo or the @username the app draws on the picture. This site never saves the copy TikTok marks with that logo. If a post only has the marked copy, that row shows an error and nothing is saved, so a watermarked file does not end up in the ZIP. Nothing is painted over, cropped, or edited. A logo or line of text the creator put into the video stays, because it is part of the video.</p>
<p>The MP4 is that public file, up to the cap on this page. This TikTok MP4 downloader does not invent 1080p or 4K. The <a href="/tiktok-downloader/">TikTok downloader</a> is the same box when the list also has photo posts. The <a href="/tiktok-downloader-no-watermark/">TikTok downloader without watermark</a> is the same box, with the notes for that clean file. This page is about saving the video as MP4.</p>
<h2>Quality</h2>
<p>The cap on this page is 720p. The quality menu also offers 480p and 360p when you want a smaller file. A video longer than 10 minutes is saved at 360p, and a video longer than 60 minutes is refused. There is no 1080p and no 4K. The same numbers are on <a href="/limits/">limits</a>.</p>
<h2>One link or many, one ZIP</h2>
<p>Paste one link when you have one video. Paste up to 33 when you have a list. To convert a TikTok to MP4, the address has to be one public video. A TikTok download as MP4 starts from that link, not from the account name. One Download click builds one ZIP. You can mix a public TikTok with another site this downloader reads, in the same list.</p>
<p>About 120 links per hour are allowed from one address. One batch stops at about 1 GB. Files the server has to hold are deleted after about an hour, so keep the ZIP on your device. When TikTok includes a creator name and a caption, the MP4 is named from those, so a batch of ten videos is not ten files all called video.mp4.</p>
<h2>Photo slideshows</h2>
<p>Some public TikTok posts are photos in a row, not a video. The slides are not joined into one MP4. Video (MP4) asks for a video file, so a photo-only post has nothing to save in that mode, and that row is listed in failures.txt. Leave Auto selected on the <a href="/tiktok-photo-downloader/">TikTok photo downloader</a> when you want each slide as its own picture, in the order of the slideshow. That works when TikTok shows the post without a login.</p>
<h2>Stories and private accounts</h2>
<p>This site does not log in to TikTok. Stories are not supported. A private account, a friends-only video, and a post that only appears after you sign in cannot be saved. There is no private-video mode. If TikTok asks you to log in before the video plays, this page cannot open it either. It does not open a whole profile from one link. You paste each video you want.</p>
<h2>The video file, or only the sound</h2>
<p>Video (MP4) keeps the picture and the sound in one file, without the TikTok watermark. Audio (MP3) keeps only the sound, at 192 kbps, and skips photo slideshows. For a sound-only batch, use <a href="/tiktok-to-mp3/">TikTok to MP3</a>. The <a href="/mp4-downloader/">MP4 downloader</a> is the same box for videos from other sites. <a href="/instagram-to-mp4/">Instagram to MP4</a> is the same kind of page for a public Reel or video post.</p>
<p>Download only a video you made or have the right to save. A public link is not permission to keep someone else's work. See the <a href="/terms/">terms</a>. The longer steps for a mixed TikTok list are on the <a href="/how-to/tiktok/">bulk TikTok guide</a>.</p>
<p>Related: <a href="/tiktok-downloader/">TikTok downloader</a>, <a href="/tiktok-downloader-no-watermark/">TikTok without watermark</a>, <a href="/tiktok-to-mp3/">TikTok to MP3</a>, <a href="/mp4-downloader/">MP4 downloader</a>, <a href="/instagram-to-mp4/">Instagram to MP4</a>, <a href="/tiktok-photo-downloader/">TikTok photos</a>, <a href="/how-to/tiktok/">bulk TikTok guide</a>.</p>
""",
        [
            ('How do I convert a TikTok to MP4?', 'Copy the link of a public video, paste it in the box, set Video (MP4), and press Download. You get an MP4 inside one ZIP, without the TikTok watermark.'),
            ('Is the MP4 without the TikTok watermark?', 'Yes. The saved file is the clean copy TikTok serves to its player, without the TikTok logo or the @username. If TikTok only offers the marked copy, that link shows an error and nothing is saved.'),
            ('How do I copy a TikTok link on a phone or a computer?', 'On a phone, open the public video, tap Share, then Copy link. On a computer, copy the address from the bar on tiktok.com. Short vm.tiktok.com and vt.tiktok.com links work when they point at one public video.'),
            ('What does a TikTok link have to look like?', 'One public video: tiktok.com/@name/video/…, or a short vm.tiktok.com or vt.tiktok.com link to that video. A profile, a sound page, or a search page is not a file.'),
            ('What quality is the MP4?', 'Up to 720p. You can pick 480p or 360p for a smaller file. A video over 10 minutes is saved at 360p. A video over 60 minutes is refused. There is no 1080p or 4K.'),
            ('Does a photo slideshow become an MP4?', 'No. The slides stay pictures. Video (MP4) does not keep them. To save the pictures, leave Auto selected on the TikTok photo downloader.'),
            ('Can I download Stories or a private account?', 'No. This site does not log in to TikTok, so Stories, private accounts, and videos that only appear after a login are skipped.'),
            ('Can I keep only the sound?', 'Yes. Choose Audio (MP3), or use the TikTok to MP3 page. That saves the sound at 192 kbps and skips photo slideshows.'),
        ],
        [
            ('Copy the video link', 'On a phone, tap Share, then Copy link. On a computer, copy the address of one public video.'),
            ('Paste up to 33 links', 'Add each video, or paste a list into one field. Other sites can share the batch.'),
            ('Choose Video (MP4)', 'Press Download once. Your browser saves one ZIP of the MP4 files that worked.'),
        ],
    )
