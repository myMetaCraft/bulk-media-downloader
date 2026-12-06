#!/bin/sh
# One fresh anonymous WARP registration (a new device and usually a new exit address), with limits so it
# can never loop: at least WARP_REREG_MIN_SECONDS between two registrations, at most WARP_REREG_MAX_PER_HOUR
# per hour, and after three failures in a row WARP is left alone for WARP_REREG_FAIL_PAUSE seconds.
# Usage: warp-rotate.sh <request-id> <reason>      Writes $WARP_STATE_DIR/state.json and one line to warp.log.
# No account is ever used. The device keys stay inside the WARP client; nothing is printed.
set -u
DIR=${WARP_STATE_DIR:-/data/warp}
LOG=${LOG_DIR:-/data/logs}/warp.log
MIN=${WARP_REREG_MIN_SECONDS:-120}
MAX=${WARP_REREG_MAX_PER_HOUR:-6}
PAUSE=${WARP_REREG_FAIL_PAUSE:-1800}
PORT=${WARP_PORT:-40000}
ID=${1:-manual}
REASON=${2:-manual}
mkdir -p "$DIR" "$(dirname "$LOG")"
now=$(date +%s)
num() { [ -s "$DIR/$1" ] && cat "$DIR/$1" || echo 0; }
gen=$(num gen); fails=$(num fails); pause_until=$(num pause_until)
exit_ip() { curl -s -m 12 -x "socks5://127.0.0.1:$PORT" https://1.1.1.1/cdn-cgi/trace 2>/dev/null | sed -n 's/^ip=//p'; }
state() { # busy result ip
  printf '{"gen":%s,"busy":%s,"result":"%s","answered":"%s","ip":"%s","last":%s,"fails":%s,"pause_until":%s}\n' \
    "$gen" "$1" "$2" "$ID" "$3" "$(num last)" "$fails" "$pause_until" > "$DIR/state.json.tmp" && mv "$DIR/state.json.tmp" "$DIR/state.json"
}
say() { echo "$(date '+%Y-%m-%d %H:%M:%S') warp-rotate id=$ID reason=$REASON $*" >> "$LOG"; }

if [ "$pause_until" -gt "$now" ]; then
  say "skipped: paused after repeated failures until $(date -d @"$pause_until" '+%H:%M:%S')"; state false paused ""; exit 0
fi
last=$(num last)
if [ $((now - last)) -lt "$MIN" ]; then
  say "skipped: last registration was $((now - last))s ago (minimum ${MIN}s)"; state false rate_limited ""; exit 0
fi
touch "$DIR/history"
awk -v c=$((now - 3600)) '$1 > c' "$DIR/history" > "$DIR/history.tmp" && mv "$DIR/history.tmp" "$DIR/history"
if [ "$(wc -l < "$DIR/history")" -ge "$MAX" ]; then
  say "skipped: already $MAX registrations in the last hour"; state false rate_limited ""; exit 0
fi
echo "$now" >> "$DIR/history"; echo "$now" > "$DIR/last"
old=$(exit_ip)
state true running "$old"
warp-cli --accept-tos disconnect >/dev/null 2>&1
warp-cli --accept-tos registration delete >/dev/null 2>&1
sleep 2
ok=0
if warp-cli --accept-tos registration new >/dev/null 2>&1; then
  warp-cli --accept-tos mode proxy >/dev/null 2>&1
  warp-cli --accept-tos proxy port "$PORT" >/dev/null 2>&1
  warp-cli --accept-tos connect >/dev/null 2>&1
  i=0; new=""
  while [ $i -lt 12 ]; do
    sleep 2; i=$((i + 1))
    new=$(exit_ip)
    [ -n "$new" ] && { ok=1; break; }
  done
fi
if [ "$ok" = 1 ]; then
  gen=$((gen + 1)); echo "$gen" > "$DIR/gen"; fails=0; echo 0 > "$DIR/fails"
  say "ok: new anonymous registration, exit $old -> $new (generation $gen)"
  state false ok "$new"
else
  fails=$((fails + 1)); echo "$fails" > "$DIR/fails"
  if [ "$fails" -ge 3 ]; then pause_until=$((now + PAUSE)); echo "$pause_until" > "$DIR/pause_until"; fi
  say "FAILED ($fails in a row)$([ "$fails" -ge 3 ] && echo "; paused ${PAUSE}s")"
  state false failed ""
fi
