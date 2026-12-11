#!/bin/sh
# Runs as a systemd service. Two jobs, both cheap:
#  1. When the API writes $WARP_STATE_DIR/request (a link was bot-checked on WARP), run warp-rotate.sh once;
#     request.<port> does the same for an extra exit (warp-exit-rotate.sh).
#  2. About once a minute, reconnect WARP if it dropped. If its registration is gone, ask for a new one;
#     warp-rotate.sh applies the same limits, so this cannot loop.
set -u
DIR=${WARP_STATE_DIR:-/data/warp}
HERE=$(CDPATH= cd -- "$(dirname "$0")" && pwd)
PORT=${WARP_PORT:-40000}
mkdir -p "$DIR"
# Queue at most one renewal for a YouTube exit whose recorded IPv4 address is still flagged.
# Official client first, then the extra exits. Does nothing when no address is flagged, or a request is already pending.
sweep_flagged() {
  [ -s "$DIR/flagged-ips" ] || return 0
  now=$(date +%s)
  awk -v now="$now" '$2+0>now {n++} END{exit !n}' "$DIR/flagged-ips" || return 0
  ip_of() { sed -n 's/.*"ip":"\([^"]*\)".*/\1/p' "$1" 2>/dev/null | head -1; }
  is_flagged() { awk -v ip="$1" -v now="$now" '$1==ip && $2+0>now {found=1} END{exit !found}' "$DIR/flagged-ips"; }
  queue() { # path reason
    [ -s "$1" ] && return 1
    printf 'sweep\n%s\n' "$2" > "$1.tmp" && mv "$1.tmp" "$1"
  }
  if [ -s "$DIR/state.json" ]; then
    ip=$(ip_of "$DIR/state.json")
    if [ -n "$ip" ] && is_flagged "$ip"; then
      queue "$DIR/request" "flagged address $ip" && return 0
    fi
  fi
  for f in "$DIR"/state-4000[0-9].json "$DIR"/state-4000[0-9][0-9].json; do
    [ -s "$f" ] || continue
    port=${f##*state-}; port=${port%.json}
    case "$port" in *[!0-9]*) continue;; esac
    [ "$port" -ge 40100 ] && continue
    ip=$(ip_of "$f")
    if [ -n "$ip" ] && is_flagged "$ip"; then
      queue "$DIR/request.$port" "flagged address $ip" && return 0
    fi
  done
}

# Watchdog: start any wireproxy exit (yt*, ig*, proton*) that is enabled but not running, about once a minute.
# An exit without a profile (its registration is gone) is queued for a new registration within the usual limits.
watchdog() {
  for d in /data/warp-multi/*/; do
    [ -d "$d" ] || continue
    name=$(basename "$d")
    case "$name" in *.new) continue;; esac
    unit="bmd-wireproxy@$name"
    systemctl is-enabled --quiet "$unit" 2>/dev/null || continue
    systemctl is-active --quiet "$unit" && continue
    if [ -s "$d/wireproxy.conf" ] && { [ -s "$d/wgcf-profile.conf" ] || ! grep -q wgcf-profile "$d/wireproxy.conf"; }; then
      systemctl start "$unit" >/dev/null 2>&1
      echo "$(date '+%Y-%m-%d %H:%M:%S') warp-watch watchdog: $name was stopped; started again" >> "${LOG_DIR:-/data/logs}/warp.log"
    else
      case "$name" in
        yt[1-9]*) port=$((40000 + ${name#yt}));;
        ig[1-9]*) port=$((40100 + ${name#ig}));;
        *) continue;;
      esac
      [ -s "$DIR/request.$port" ] || printf 'watchdog\nregistration missing\n' > "$DIR/request.$port"
    fi
  done
}

tick=0
while true; do
  if [ -s "$DIR/request" ]; then
    id=$(sed -n 1p "$DIR/request"); reason=$(sed -n 2p "$DIR/request")
    rm -f "$DIR/request"
    sh "$HERE/warp-rotate.sh" "${id:-req}" "${reason:-bot check}"
  fi
  # extra exits: request.<port> -> warp-exit-rotate.sh (port 4000N is yt<N>, 4010N is ig<N>)
  for f in "$DIR"/request.[0-9]*; do
    [ -s "$f" ] || continue
    port=${f##*request.}; id=$(sed -n 1p "$f"); reason=$(sed -n 2p "$f")
    rm -f "$f"
    if [ "$port" -ge 40100 ] 2>/dev/null; then name=ig$((port - 40100)); else name=yt$((port - 40000)); fi
    sh "$HERE/warp-exit-rotate.sh" "$name" "${id:-req}" "${reason:-bot check}"
  done
  tick=$((tick + 1))
  if [ $((tick % 30)) -eq 0 ]; then
    sweep_flagged
    watchdog
  fi
  if [ $((tick % 30)) -eq 0 ] && command -v warp-cli >/dev/null 2>&1; then
    if ! warp-cli --accept-tos status 2>&1 | grep -q Connected; then
      if warp-cli --accept-tos registration show >/dev/null 2>&1; then
        warp-cli --accept-tos connect >/dev/null 2>&1
      else
        sh "$HERE/warp-rotate.sh" health "registration missing"
      fi
    fi
  fi
  sleep 2
done
