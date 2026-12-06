#!/bin/sh
# Extra anonymous Cloudflare WARP exits, each its own local SOCKS5 port on 127.0.0.1 (wireproxy, userspace
# WireGuard, no kernel route, so SSH and every other site keep their normal path). Nothing is signed in and
# nothing is paid: each exit is a separate anonymous device registration made with wgcf.
#   youtube exits: 127.0.0.1:40001 .. 4000N      instagram exits: 127.0.0.1:40101 .. 4010N
# Usage: WARP_EXITS_YOUTUBE=8 WARP_EXITS_INSTAGRAM=8 sh warp-exits.sh      Safe to run again: it only fills gaps.
set -u
[ "$(id -u)" = "0" ] || { echo "run as root"; exit 0; }
YT=${WARP_EXITS_YOUTUBE:-0}; IG=${WARP_EXITS_INSTAGRAM:-0}
BIN=/opt/warp-multi/bin; DATA=/data/warp-multi
WGCF_VERSION=2.3.1; WIREPROXY_VERSION=1.1.3
mkdir -p "$BIN" "$DATA" /data/warp
case "$(uname -m)" in aarch64|arm64) ARCH=arm64;; x86_64|amd64) ARCH=amd64;; *) echo "unsupported CPU"; exit 0;; esac
if [ ! -x "$BIN/wgcf" ]; then
  curl -fsSL -o "$BIN/wgcf" "https://github.com/ViRb3/wgcf/releases/download/v$WGCF_VERSION/wgcf_${WGCF_VERSION}_linux_$ARCH" && chmod +x "$BIN/wgcf" || { echo "wgcf download failed"; exit 0; }
fi
if [ ! -x "$BIN/wireproxy" ]; then
  tmp=$(mktemp -d)
  curl -fsSL -o "$tmp/w.tgz" "https://github.com/windtf/wireproxy/releases/download/v$WIREPROXY_VERSION/wireproxy_linux_$ARCH.tar.gz" \
    && tar -xzf "$tmp/w.tgz" -C "$tmp" wireproxy && mv "$tmp/wireproxy" "$BIN/wireproxy" && chmod +x "$BIN/wireproxy" \
    || { echo "wireproxy download failed"; rm -rf "$tmp"; exit 0; }
  rm -rf "$tmp"
fi
make_exit() { # name port
  d="$DATA/$1"; mkdir -p "$d"; chmod 700 "$d"
  if [ ! -s "$d/wgcf-profile.conf" ]; then
    for try in 1 2 3; do
      rm -f "$d/wgcf-account.toml"
      if (cd "$d" && "$BIN/wgcf" register --accept-tos >/dev/null 2>&1 && "$BIN/wgcf" generate >/dev/null 2>&1); then break; fi
      sleep 10
    done
    sleep 4
  fi
  [ -s "$d/wgcf-profile.conf" ] || { echo "exit $1: registration refused for now (run again later)"; return; }
  chmod 600 "$d"/* 2>/dev/null
  printf 'WGConfig = %s/wgcf-profile.conf\n\n[Socks5]\nBindAddress = 127.0.0.1:%s\n' "$d" "$2" > "$d/wireproxy.conf"
  systemctl enable "bmd-wireproxy@$1" >/dev/null 2>&1
  systemctl start "bmd-wireproxy@$1" >/dev/null 2>&1 || true
}
n=1; while [ "$n" -le "$YT" ]; do make_exit "yt$n" $((40000 + n)); n=$((n + 1)); done
n=1; while [ "$n" -le "$IG" ]; do make_exit "ig$n" $((40100 + n)); n=$((n + 1)); done
echo "WARP exits ready: youtube=$YT instagram=$IG"
