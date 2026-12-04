#!/bin/sh
# Print download stats from /data/logs on the API host.
# Usage: sh job-stats.sh [days]
#        sh job-stats.sh --weekly
#        sh job-stats.sh --start 2026-11-27 --end 2026-12-04 --weekly
set -eu
LOG_DIR=${LOG_DIR:-/data/logs}
SCRIPT_DIR=$(CDPATH= cd -- "$(dirname "$0")" && pwd)
if [ "${1:-}" = "--weekly" ] || [ "${1:-}" = "--json" ] || [ "${1:-}" = "--start" ] || [ "${1:-}" = "--end" ] || [ "${1:-}" = "--days" ]; then
  exec python3 "$SCRIPT_DIR/../server/stats.py" --log-dir "$LOG_DIR" "$@"
fi
DAYS=${1:-14}
exec python3 "$SCRIPT_DIR/../server/stats.py" --log-dir "$LOG_DIR" --days "$DAYS"
