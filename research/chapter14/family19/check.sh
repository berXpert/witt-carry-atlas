#!/bin/sh
set -eu
d=research/chapter14/family19
tmp=$(mktemp -d)
trap 'rm -f "$tmp/events" "$tmp/results"; rmdir "$tmp"' EXIT
"${1:-gp}" -fq -s 512M < research/chapter14/family18/events.gp > "$tmp/events"
python3 -B "$d/check.py" "$tmp/events" > "$tmp/results"
diff -u "$d/replay.txt" "$tmp/results"
echo 'Verified eight intercept and dilation controls.'
