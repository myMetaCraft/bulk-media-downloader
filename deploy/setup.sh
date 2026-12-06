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

mkdir -p /data/work /data/logs/caddy /data/geo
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

docker compose up -d --build
docker compose ps

if command -v ufw >/dev/null 2>&1; then
  ufw allow OpenSSH >/dev/null || true
  ufw allow 80/tcp >/dev/null || true
  ufw allow 443/tcp >/dev/null || true
  ufw --force enable >/dev/null || true
fi

echo "API should answer on https://${SITE_ADDRESS:-api.bulkmediadownloader.com}/healthz once DNS points here."
