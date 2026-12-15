# Bulk Media Downloader web server (Railway: root directory /server, port 8080).
# engine.py is the download core.
# yt-dlp is installed at build (latest on PyPI that day) and checked again when the
# container starts, unless YTDLP_UPDATE=0. Deno is the JavaScript runtime yt-dlp uses for YouTube.
FROM python:3.13-slim
RUN apt-get update && apt-get install -y --no-install-recommends ffmpeg curl unzip ca-certificates && rm -rf /var/lib/apt/lists/* \
 && case "$(uname -m)" in aarch64|arm64) DENO_ARCH=aarch64;; *) DENO_ARCH=x86_64;; esac \
 && curl -fsSL -o /tmp/deno.zip "https://github.com/denoland/deno/releases/latest/download/deno-${DENO_ARCH}-unknown-linux-gnu.zip" \
 && unzip /tmp/deno.zip -d /usr/local/bin && rm /tmp/deno.zip && deno --version
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
# Free local PO-token helper (bgutil). The plugin is the pip package above.
# Deno is already in this image. If the helper's install step fails, YouTube still runs.
RUN curl -fsSL -o /tmp/bgutil.tar.gz https://github.com/Brainicism/bgutil-ytdlp-pot-provider/archive/refs/tags/2.0.2.tar.gz \
 && mkdir -p /opt/bgutil-ytdlp-pot-provider \
 && tar -xzf /tmp/bgutil.tar.gz -C /opt/bgutil-ytdlp-pot-provider --strip-components=1 \
 && rm /tmp/bgutil.tar.gz \
 && (cd /opt/bgutil-ytdlp-pot-provider/server && deno install --allow-scripts=npm:canvas --frozen \
     || echo 'PO token helper was not installed; YouTube extraction continues without it')
COPY engine.py photos.py extract.py extractcache.py hikerapi.py proxycount.py ipv6pool.py warp.py proton.py potserver.py proton_yt_test.py tiers.py fastspring.py stripepay.py auth.py mailer.py web.py updater.py geo.py meta.py stats.py visitors.py dashboard.py ./
ENV PYTHONUNBUFFERED=1
CMD ["python", "web.py"]
