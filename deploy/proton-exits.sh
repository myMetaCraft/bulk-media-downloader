#!/bin/sh
# Paid Proton VPN WireGuard configs as local SOCKS5 exits, one port each on 127.0.0.1 (wireproxy, userspace WireGuard,
# no kernel route, so SSH and every other site keep their normal path; only the downloader traffic that asks for an exit
# uses it). Nothing is bought here: the configs are ones the owner generated in their own Proton account.
#
# Put each config on the server only, mode 600, as /data/proton/wg1.conf, wg2.conf, ... (never in git, never in logs).
#   proton exit N  ->  127.0.0.1:(40200 + N)      systemd unit bmd-wireproxy@protonN
# Then list the ports in deploy/.env:   PROTON_EXITS=socks5://127.0.0.1:40201,socks5://127.0.0.1:40202
# Safe to run again: it rewrites the small wireproxy config and restarts a unit only when its config changed.
# Off switch: empty PROTON_EXITS in .env and restart the API (the units can stay or be stopped: systemctl stop 'bmd-wireproxy@proton*').
set -u
[ "$(id -u)" = "0" ] || { echo "run as root"; exit 0; }
SRC=/data/proton; BIN=/opt/warp-multi/bin; DATA=/data/warp-multi
[ -d "$SRC" ] || { echo "no $SRC: no Proton exits"; exit 0; }
[ -x "$BIN/wireproxy" ] || { echo "wireproxy missing (run warp-exits.sh first)"; exit 0; }
chmod 700 "$SRC"
for src in "$SRC"/wg[0-9]*.conf; do
  [ -f "$src" ] || continue
  n=$(basename "$src" .conf | sed 's/^wg//')
  name="proton$n"; d="$DATA/$name"; port=$((40200 + n))
  mkdir -p "$d"; chmod 700 "$d"
  chmod 600 "$src"
  new=$(mktemp -p "$d")
  # proton-yt.py may have moved this exit to another Proton server (same key) that passed the YouTube test:
  # that copy wins; the owner's own wgN.conf is never changed.
  use="$src"; [ -s "/data/proton-yt/active/wg$n.conf" ] && use="/data/proton-yt/active/wg$n.conf"
  cp "$use" "$new"
  printf 'WGConfig = %s/wg.conf\n\n[Socks5]\nBindAddress = 127.0.0.1:%s\n' "$d" "$port" > "$d/wireproxy.conf.new"
  changed=0
  cmp -s "$new" "$d/wg.conf" 2>/dev/null || changed=1
  mv "$new" "$d/wg.conf"; chmod 600 "$d/wg.conf"
  mv "$d/wireproxy.conf.new" "$d/wireproxy.conf"; chmod 600 "$d/wireproxy.conf"
  systemctl enable "bmd-wireproxy@$name" >/dev/null 2>&1
  if [ "$changed" = 1 ] || ! systemctl is-active -q "bmd-wireproxy@$name"; then
    systemctl restart "bmd-wireproxy@$name" >/dev/null 2>&1 || echo "proton exit $n failed to start"
  fi
  echo "proton exit $n on 127.0.0.1:$port"
done
