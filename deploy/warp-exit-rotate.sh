#!/bin/sh
# Renew one extra anonymous WARP registration (a wireproxy exit made by warp-exits.sh), within strict limits.
# A registration is a new device (no account, no sign-in). After renewing, YouTube exits are verified with two
# YouTube lookups over IPv4 through the exit (run inside the API container), and renewed again, up to
# WARP_REREG_TRIES times, if they are still bot-checked or landed on an IPv4 address YouTube already flagged. Instagram exits are only checked for traffic.
# Limits, so it can never loop: one exit at most every WARP_REREG_MIN_SECONDS, all extra exits together at most
# WARP_REREG_MAX_PER_HOUR registrations per hour, and after 3 sessions in a row without a clean exit this exit is
# left alone for WARP_REREG_FAIL_PAUSE seconds (the API then uses the other exits and the paid proxy).
# Usage: warp-exit-rotate.sh <exit name, e.g. yt3 or ig2> <request-id> <reason>
#   Writes $WARP_STATE_DIR/state-<port>.json and lines to warp.log.
set -u
NAME=${1:?exit name}; ID=${2:-manual}; REASON=${3:-manual}
DIR=${WARP_STATE_DIR:-/data/warp}
LOG=${LOG_DIR:-/data/logs}/warp.log
DATA=/data/warp-multi/$NAME
BIN=/opt/warp-multi/bin
MIN=${WARP_REREG_MIN_SECONDS:-120}
MAX=${WARP_REREG_MAX_PER_HOUR:-12}
TRIES=${WARP_REREG_TRIES:-3}
PAUSE=${WARP_REREG_FAIL_PAUSE:-1800}
CONTAINER=${WARP_CANARY_CONTAINER:-deploy-server-1}
case "$NAME" in
  yt[1-9]*) PORT=$((40000 + ${NAME#yt})); KIND=youtube;;
  ig[1-9]*) PORT=$((40100 + ${NAME#ig})); KIND=instagram;;
  *) echo "unknown exit $NAME"; exit 1;;
esac
S=$DIR/exit-$NAME   # per exit counters
mkdir -p "$DIR" "$(dirname "$LOG")" "$S"
now=$(date +%s)
num() { [ -s "$S/$1" ] && cat "$S/$1" || echo 0; }
gen=$(num gen); fails=$(num fails); pause_until=$(num pause_until)
say() { echo "$(date '+%Y-%m-%d %H:%M:%S') warp-exit-rotate exit=$NAME id=$ID reason=$REASON $*" >> "$LOG"; }
exit_ip() { curl -s -m 12 -x "socks5://127.0.0.1:$PORT" https://api.ipify.org 2>/dev/null; }
# An IPv4 address YouTube just bot-checked (written by the API as "ip until"). Instagram ignores this list.
ip_flagged() {
  [ "$KIND" = youtube ] && [ -n "$1" ] && [ -s "$DIR/flagged-ips" ] || return 1
  awk -v ip="$1" -v now="$(date +%s)" '$1==ip && $2+0>now {found=1} END{exit !found}' "$DIR/flagged-ips"
}
state() { # busy result ip
  printf '{"gen":%s,"busy":%s,"result":"%s","answered":"%s","ip":"%s","fails":%s,"pause_until":%s}\n' \
    "$gen" "$1" "$2" "$ID" "$3" "$fails" "$pause_until" > "$DIR/state-$PORT.json.tmp" && mv "$DIR/state-$PORT.json.tmp" "$DIR/state-$PORT.json"
}
canary() {
  [ "$KIND" = youtube ] || return 0
  docker exec "$CONTAINER" true >/dev/null 2>&1 || return 0
  for v in jNQXAC9IVRw 9bZkp7q19f0; do
    docker exec "$CONTAINER" timeout 45 yt-dlp -4 --proxy "socks5://127.0.0.1:$PORT" --skip-download --print id \
      "https://www.youtube.com/watch?v=$v" >/dev/null 2>&1 || return 1
  done
}
if [ "$pause_until" -gt "$now" ]; then say "skipped: paused until $(date -d @"$pause_until" '+%H:%M:%S')"; state false paused ""; exit 0; fi
last=$(num last)
if [ $((now - last)) -lt "$MIN" ]; then say "skipped: renewed $((now - last))s ago (minimum ${MIN}s)"; state false rate_limited ""; exit 0; fi
# the hourly budget is shared by all extra exits (one lock keeps two renewals from racing)
exec 9>"$DIR/exits.lock"; flock 9
touch "$DIR/history-exits"
awk -v c=$((now - 3600)) '$1 > c' "$DIR/history-exits" > "$DIR/history-exits.tmp" && mv "$DIR/history-exits.tmp" "$DIR/history-exits"
if [ "$(wc -l < "$DIR/history-exits")" -ge "$MAX" ]; then say "skipped: already $MAX registrations in the last hour"; state false rate_limited ""; exit 0; fi
echo "$now" > "$S/last"
old=$(exit_ip)
state true running "$old"
result=failed; new=""; try=0
while [ $try -lt "$TRIES" ]; do
  try=$((try + 1))
  if [ "$(wc -l < "$DIR/history-exits")" -ge "$MAX" ]; then say "stopped: hourly limit of $MAX registrations reached"; break; fi
  echo "$(date +%s)" >> "$DIR/history-exits"
  # Register into a scratch folder first. Only a successful new registration replaces the old one, so a refusal
  # (Cloudflare's rate limit) never leaves this exit stopped: the old registration keeps running.
  NEWD="$DATA.new"; rm -rf "$NEWD"; mkdir -p "$NEWD"; chmod 700 "$NEWD"
  if ! (cd "$NEWD" && "$BIN/wgcf" register --accept-tos >/dev/null 2>&1 && "$BIN/wgcf" generate >/dev/null 2>&1) \
     || [ ! -s "$NEWD/wgcf-profile.conf" ]; then
    rm -rf "$NEWD"
    say "try $try: registration refused by Cloudflare; old registration kept"
    if [ -s "$DATA/wgcf-profile.conf" ]; then systemctl start "bmd-wireproxy@$NAME" >/dev/null 2>&1; fi
    sleep 15; continue
  fi
  systemctl stop "bmd-wireproxy@$NAME" >/dev/null 2>&1
  mv -f "$NEWD/wgcf-account.toml" "$DATA/wgcf-account.toml"
  mv -f "$NEWD/wgcf-profile.conf" "$DATA/wgcf-profile.conf"
  rm -rf "$NEWD"
  chmod 600 "$DATA"/* 2>/dev/null
  printf 'WGConfig = %s/wgcf-profile.conf\n\n[Socks5]\nBindAddress = 127.0.0.1:%s\n' "$DATA" "$PORT" > "$DATA/wireproxy.conf"
  systemctl start "bmd-wireproxy@$NAME" >/dev/null 2>&1
  new=""; i=0
  while [ $i -lt 8 ]; do sleep 2; i=$((i + 1)); new=$(exit_ip); [ -n "$new" ] && break; done
  if [ -z "$new" ]; then say "try $try: started but no traffic"; continue; fi
  gen=$((gen + 1)); echo "$gen" > "$S/gen"
  if ip_flagged "$new"; then
    result=no_clean_exit; say "try $try: new anonymous registration, exit $old -> $new, address is flagged; trying again"
    sleep 8; continue
  fi
  if canary; then result=ok; say "try $try: new anonymous registration, exit $old -> $new, check passed (generation $gen)"; break; fi
  result=no_clean_exit; say "try $try: new anonymous registration, exit $new, YouTube still bot-checked"
  sleep 8
done
if [ "$result" = ok ]; then fails=0; else
  fails=$((fails + 1))
  if [ "$fails" -ge 3 ]; then pause_until=$(( $(date +%s) + PAUSE )); echo "$pause_until" > "$S/pause_until"; say "paused ${PAUSE}s after $fails sessions without a clean exit"; fi
fi
# Never leave the exit stopped, whatever happened above.
if [ -s "$DATA/wgcf-profile.conf" ] && ! systemctl is-active --quiet "bmd-wireproxy@$NAME"; then
  systemctl start "bmd-wireproxy@$NAME" >/dev/null 2>&1; say "exit was stopped; started again"
fi
echo "$fails" > "$S/fails"
say "session result=$result tries=$try"
state false "$result" "$new"
