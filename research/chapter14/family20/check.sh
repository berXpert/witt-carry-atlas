#!/bin/sh
set -eu
d=research/chapter14/family20
tmp=$(mktemp -d)
trap 'rm -f "$tmp/events" "$tmp/results"; rmdir "$tmp"' EXIT
"${1:-gp}" -fq -s 512M < "$d/roots.gp" > "$tmp/events"
python3 -B "$d/check.py" "$tmp/events" > "$tmp/results"
diff -u "$d/replay.txt" "$tmp/results"
echo 'Verified lifted roots and ordered spacings.'
