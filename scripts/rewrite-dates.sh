#!/usr/bin/env bash
# Helper to rewrite reminder times. Not used in CI.
set -euo pipefail
FILE=${1:-data/reminders.json}
[ -f "$FILE" ] || exit 0
tmp=$(mktemp)
python - <<PY "$FILE" > "$tmp"
import json,sys
from datetime import datetime, timedelta, timezone
path=sys.argv[1]
data=json.load(open(path))
base=datetime.now(timezone.utc)+timedelta(minutes=5)
for r in data.get('reminders', []):
    base+=timedelta(minutes=1)
    r['when']=base.strftime('%Y-%m-%dT%H:%M:%S%z')
json.dump(data, open(sys.stdout.fileno(), 'w'), indent=2)
PY
mv "$tmp" "$FILE"

