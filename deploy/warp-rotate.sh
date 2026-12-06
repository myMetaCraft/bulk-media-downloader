#!/bin/sh
# Renew the anonymous WARP registration until it gets a clean YouTube exit, within strict limits.
# A registration is a new device (no account, no sign-in) and usually a new exit address. YouTube bot-checks
# some WARP exits and not others, so each new registration is verified with two YouTube lookups through the
# local WARP proxy (run inside the API container) and renewed again, up to WARP_REREG_TRIES times, if they fail or land on an IPv4 address YouTube already flagged.
# Limits, so it can never loop: sessions at least WARP_REREG_MIN_SECONDS apart, at most WARP_REREG_MAX_PER_HOUR
# registrations per hour, and after 3 sessions in a row without a clean exit WARP is left alone for
# WARP_REREG_FAIL_PAUSE seconds (the API then goes on to the next way).
# Usage: warp-rotate.sh <request-id> <reason>      Writes $WARP_STATE_DIR/state.json and lines to warp.log.
set -u
DIR=${WARP_STATE_DIR:-/data/warp}
LOG=${LOG_DIR:-/data/logs}/warp.log
MIN=${WARP_REREG_MIN_SECONDS:-120}
MAX=${WARP_REREG_MAX_PER_HOUR:-12}
TRIES=${WARP_REREG_TRIES:-4}
PAUSE=${WARP_REREG_FAIL_PAUSE:-1800}
PORT=${WARP_PORT:-40000}
CONTAINER=${WARP_CANARY_CONTAINER:-deploy-server-1}
ID=${1:-manual}
REASON=${2:-manual}
mkdir -p "$DIR" "$(dirname "$LOG")"
now=$(date +%s)
num() { [ -s "$DIR/$1" ] && cat "$DIR/$1" || echo 0; }
gen=$(num gen); fails=$(num fails); pause_until=$(num pause_until)
exit_ip() { curl -s -m 12 -x "socks5://127.0.0.1:$PORT" https://api.ipify.org 2>/dev/null; }
ip_flagged() {
  [ -n "$1" ] && [ -s "$DIR/flagged-ips" ] || return 1
  awk -v ip="$1" -v now="$(date +%s)" '$1==ip && $2+0>now {found=1} END{exit !found}' "$DIR/flagged-ips"
}
state() { # busy result ip
  printf '{"gen":%s,"busy":%s,"result":"%s","answered":"%s","ip":"%s","last":%s,"fails":%s,"pause_until":%s}\n' \
    "$gen" "$1" "$2" "$ID" "$3" "$(num last)" "$fails" "$pause_until" > "$DIR/state.json.tmp" && mv "$DIR/state.json.tmp" "$DIR/state.json"
}
say() { echo "$(date '+%Y-%m-%d %H:%M:%S') warp-rotate id=$ID reason=$REASON $*" >> "$LOG"; }
# Two YouTube lookups through WARP, from inside the API container. No container or no yt-dlp: nothing to check.
canary() {
  docker exec "$CONTAINER" true >/dev/null 2>&1 || return 0
  for v in jNQXAC9IVRw 9bZkp7q19f0; do
    docker exec "$CONTAINER" timeout 45 yt-dlp -4 --proxy "socks5://127.0.0.1:$PORT" --skip-download --print id \
      "https://www.youtube.com/watch?v=$v" >/dev/null 2>&1 || return 1
  done
}

if [ "$pause_until" -gt "$now" ]; then
  say "skipped: paused after repeated failures until $(date -d @"$pause_until" '+%H:%M:%S')"; state false paused ""; exit 0
fi
last=$(num last)
if [ $((now - last)) -lt "$MIN" ]; then
  say "skipped: last renewal was $((now - last))s ago (minimum ${MIN}s)"; state false rate_limited ""; exit 0
fi
touch "$DIR/history"
awk -v c=$((now - 3600)) '$1 > c' "$DIR/history" > "$DIR/history.tmp" && mv "$DIR/history.tmp" "$DIR/history"
if [ "$(wc -l < "$DIR/history")" -ge "$MAX" ]; then
  say "skipped: already $MAX registrations in the last hour"; state false rate_limited ""; exit 0
fi
echo "$now" > "$DIR/last"
old=$(exit_ip)
state true running "$old"
result=failed; new=""; try=0
while [ $try -lt "$TRIES" ]; do
  try=$((try + 1))
  if [ "$(wc -l < "$DIR/history")" -ge "$MAX" ]; then say "stopped: hourly limit of $MAX registrations reached"; break; fi
  echo "$(date +%s)" >> "$DIR/history"
  warp-cli --accept-tos disconnect >/dev/null 2>&1
  warp-cli --accept-tos registration delete >/dev/null 2>&1
  sleep 2
  if ! warp-cli --accept-tos registration new >/dev/null 2>&1; then
    say "try $try: registration refused by Cloudflare"; sleep 15; continue
  fi
  warp-cli --accept-tos mode proxy >/dev/null 2>&1
  warp-cli --accept-tos proxy port "$PORT" >/dev/null 2>&1
  warp-cli --accept-tos connect >/dev/null 2>&1
  new=""; i=0
  while [ $i -lt 10 ]; do sleep 2; i=$((i + 1)); new=$(exit_ip); [ -n "$new" ] && break; done
  if [ -z "$new" ]; then say "try $try: connected but no traffic"; continue; fi
  gen=$((gen + 1)); echo "$gen" > "$DIR/gen"
  if ip_flagged "$new"; then
    result=no_clean_exit; say "try $try: new anonymous registration, exit $old -> $new, address is flagged; trying again"
    sleep 8; continue
  fi
  if canary; then
    result=ok; say "try $try: new anonymous registration, exit $old -> $new, YouTube check passed (generation $gen)"; break
  fi
  result=no_clean_exit; say "try $try: new anonymous registration, exit $new, YouTube still bot-checked"
  sleep 8
done
if [ "$result" = ok ]; then
  fails=0
else
  fails=$((fails + 1))
  if [ "$fails" -ge 3 ]; then pause_until=$(( $(date +%s) + PAUSE )); echo "$pause_until" > "$DIR/pause_until"; say "paused ${PAUSE}s after $fails sessions without a clean exit"; fi
fi
echo "$fails" > "$DIR/fails"
say "session result=$result tries=$try"
state false "$result" "$new"
