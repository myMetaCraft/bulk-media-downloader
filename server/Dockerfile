# Bulk Media Downloader web server (Railway: root directory /server, port 8080).
# engine.py is the download core, kept in step with app/engine.py.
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
COPY engine.py photos.py extract.py extractcache.py proxycount.py tiers.py fastspring.py stripepay.py auth.py mailer.py web.py updater.py ./
ENV PYTHONUNBUFFERED=1
CMD ["python", "web.py"]
