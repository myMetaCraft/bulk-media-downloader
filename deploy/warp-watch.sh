#!/bin/sh
# Runs as a systemd service. Two jobs, both cheap:
#  1. When the API writes $WARP_STATE_DIR/request (a link was bot-checked on WARP), run warp-rotate.sh once.
#  2. About once a minute, reconnect WARP if it dropped. If its registration is gone, ask for a new one;
#     warp-rotate.sh applies the same limits, so this cannot loop.
set -u
DIR=${WARP_STATE_DIR:-/data/warp}
HERE=$(CDPATH= cd -- "$(dirname "$0")" && pwd)
PORT=${WARP_PORT:-40000}
mkdir -p "$DIR"
tick=0
while true; do
  if [ -s "$DIR/request" ]; then
    id=$(sed -n 1p "$DIR/request"); reason=$(sed -n 2p "$DIR/request")
    rm -f "$DIR/request"
    sh "$HERE/warp-rotate.sh" "${id:-req}" "${reason:-bot check}"
  fi
  tick=$((tick + 1))
  if [ $((tick % 30)) -eq 0 ]; then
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
