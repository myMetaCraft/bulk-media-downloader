#!/bin/sh
# Free Cloudflare WARP as a local SOCKS5 exit (127.0.0.1:40000) for YouTube. Anonymous: no Cloudflare
# account, no sign-in, nothing paid. Proxy mode only touches programs that ask for it, so it never
# changes the server's routes (SSH and every other site keep their normal path). Safe to run again.
set -eu
[ "$(id -u)" = "0" ] || { echo "run as root"; exit 0; }
if ! command -v warp-cli >/dev/null 2>&1; then
  . /etc/os-release
  ARCH=$(dpkg --print-architecture)
  curl -fsSL https://pkg.cloudflareclient.com/pubkey.gpg | gpg --yes --dearmor -o /usr/share/keyrings/cloudflare-warp-archive-keyring.gpg
  echo "deb [arch=$ARCH signed-by=/usr/share/keyrings/cloudflare-warp-archive-keyring.gpg] https://pkg.cloudflareclient.com/ ${VERSION_CODENAME} main" > /etc/apt/sources.list.d/cloudflare-client.list
  apt-get update -qq
  DEBIAN_FRONTEND=noninteractive apt-get install -y -qq cloudflare-warp
fi
systemctl enable --now warp-svc >/dev/null 2>&1 || true
sleep 2
# Order matters: proxy mode first, so connecting never builds a tunnel for the whole machine.
if ! warp-cli --accept-tos registration show >/dev/null 2>&1; then
  warp-cli --accept-tos registration new
fi
warp-cli --accept-tos mode proxy
warp-cli --accept-tos proxy port 40000
warp-cli --accept-tos connect
mkdir -p /data/warp /data/logs
echo "WARP proxy mode ready on 127.0.0.1:40000"
