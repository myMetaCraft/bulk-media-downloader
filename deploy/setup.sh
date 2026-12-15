#!/bin/sh
# One command on a fresh Ubuntu VPS: install Docker if needed, then build and start.
# Does not buy a server or create an account. Run from the deploy directory.
set -eu
cd "$(dirname "$0")"

if ! command -v docker >/dev/null 2>&1; then
  curl -fsSL https://get.docker.com | sh
fi

if [ ! -f .env ]; then
  cp .env.example .env
  echo "Wrote deploy/.env from the example. Edit it, then run this script again."
  exit 0
fi

mkdir -p /data/work /data/logs/caddy /data/geo /data/warp
# Cookies must stay owner-readable only, including after a deploy replaces the file.
if [ -f /data/cookies.txt ]; then
  chmod 600 /data/cookies.txt
fi

# YouTube source rotation over the server's own IPv6 /64 (free with the server). A systemd unit runs
# the same script at every boot, so it survives reboots and deploys.
if [ "$(id -u)" = "0" ] && command -v systemctl >/dev/null 2>&1; then
  sed "s#/opt/bmd/deploy#$(pwd)#" bmd-ipv6-anyip.service > /etc/systemd/system/bmd-ipv6-anyip.service
  systemctl daemon-reload
  systemctl enable bmd-ipv6-anyip.service >/dev/null 2>&1 || true
  systemctl restart bmd-ipv6-anyip.service || echo 'IPv6 any-address setup failed; YouTube uses the default address'
fi

# Free Cloudflare WARP exits (anonymous, proxy mode only). The official client runs when .env sets WARP_PROXY_URL;
# extra anonymous registrations (one local SOCKS port each) run when .env lists WARP_EXITS_YOUTUBE / WARP_EXITS_INSTAGRAM.
exits_in() { grep -E "^$1=.+" .env | head -1 | cut -d= -f2- | tr ',' '\n' | grep -c . || true; }
YT_EXITS=$(exits_in WARP_EXITS_YOUTUBE); IG_EXITS=$(exits_in WARP_EXITS_INSTAGRAM)
if [ "$(id -u)" = "0" ] && command -v systemctl >/dev/null 2>&1 && { grep -Eq '^WARP_PROXY_URL=.+' .env || [ "${YT_EXITS:-0}" -gt 0 ] || [ "${IG_EXITS:-0}" -gt 0 ]; }; then
  if grep -Eq '^WARP_PROXY_URL=.+' .env; then
    sh ./warp-install.sh || echo 'WARP setup failed; YouTube keeps using the other ways'
  fi
  if [ "${YT_EXITS:-0}" -gt 0 ] || [ "${IG_EXITS:-0}" -gt 0 ]; then
    cp 'bmd-wireproxy@.service' /etc/systemd/system/'bmd-wireproxy@.service'
    systemctl daemon-reload
    WARP_EXITS_YOUTUBE=${YT_EXITS:-0} WARP_EXITS_INSTAGRAM=${IG_EXITS:-0} sh ./warp-exits.sh || echo 'extra WARP exits failed; the other exits and ways keep working'
  fi
  sed "s#/opt/bmd/deploy#$(pwd)#" bmd-warp-watch.service > /etc/systemd/system/bmd-warp-watch.service
  systemctl daemon-reload
  systemctl enable bmd-warp-watch.service >/dev/null 2>&1 || true
  systemctl restart bmd-warp-watch.service || true
fi

# Paid Proton VPN exits (the owner's own WireGuard configs in /data/proton/wgN.conf, never in git). Needs the wireproxy
# binary that warp-exits.sh installs. Skipped when no config is there.
if [ "$(id -u)" = "0" ] && command -v systemctl >/dev/null 2>&1 && ls /data/proton/wg[0-9]*.conf >/dev/null 2>&1; then
  cp 'bmd-wireproxy@.service' /etc/systemd/system/'bmd-wireproxy@.service'
  systemctl daemon-reload
  sh ./proton-exits.sh || echo 'Proton exits failed; the other exits and ways keep working'
fi

docker compose up -d --build
docker compose ps

# YouTube test gate for the Proton exits (deploy/proton-yt.py): only exits that saved a real YouTube video are used for
# YouTube, and a bot-checked exit is moved to another tested Proton server. Starts after the API container, whose
# yt-dlp runs the test. Needs PROTON_YT_ROTATION_FILE=/data/proton-yt/rotation.json in .env to take effect in the API.
if [ "$(id -u)" = "0" ] && command -v systemctl >/dev/null 2>&1 && ls /data/proton/wg[0-9]*.conf >/dev/null 2>&1; then
  sed "s#/opt/bmd/deploy#$(pwd)#" bmd-proton-yt.service > /etc/systemd/system/bmd-proton-yt.service
  systemctl daemon-reload
  systemctl enable bmd-proton-yt.service >/dev/null 2>&1 || true
  systemctl restart bmd-proton-yt.service || echo 'Proton YouTube check failed to start; YouTube keeps the other ways'
fi

if command -v ufw >/dev/null 2>&1; then
  ufw allow OpenSSH >/dev/null || true
  ufw allow 80/tcp >/dev/null || true
  ufw allow 443/tcp >/dev/null || true
  ufw --force enable >/dev/null || true
fi

echo "API should answer on https://${SITE_ADDRESS:-api.bulkmediadownloader.com}/healthz once DNS points here."
