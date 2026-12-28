#!/bin/sh
set -eu
d=research/chapter14/family16
sh research/chapter14/family15/check.sh "${1:-gp}"
out=$(mktemp)
trap 'rm -f "$out"' EXIT
python3 -B "$d/check.py" > "$out"
diff -u "$d/replay.txt" "$out"
echo 'Verified disjoint interval and energy controls.'
