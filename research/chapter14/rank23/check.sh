#!/bin/sh
set -eu
here=research/chapter14/rank23
out=$(mktemp)
trap 'rm -f "$out"' EXIT
"${1:-gp}" -fq -s 512M < "$here/lines.gp" > "$out" 2>&1 || { cat "$out"; exit 1; }
cat research/signed/retention/replay.txt "$here/panel.txt" "$here/repeated.txt" | diff -u - "$out"
python3 -B "$here/count.py" "$here/panel.txt" > "$out"
diff -u "$here/report.txt" "$out"
