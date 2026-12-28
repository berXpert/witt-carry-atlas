#!/bin/sh
set -eu
here=research/chapter14/rank24
out=$(mktemp)
trap 'rm -f "$out"' EXIT
"${1:-gp}" -fq -s 512M < "$here/correct.gp" > "$out" 2>&1 || { cat "$out"; exit 1; }
cat research/signed/retention/replay.txt "$here/matrices.txt" | diff -u - "$out"
python3 -B "$here/planes.py" "$here/matrices.txt" > "$out"
diff -u "$here/report.txt" "$out"
