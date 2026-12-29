#!/bin/sh
set -eu
d=research/chapter14/family29
prev=research/chapter14/comparison28
out=$(mktemp -d)
trap 'rm -f "$out/switch" "$out/grid" "$out/audit"; rmdir "$out"' EXIT
python3 -B "$d/switch.py" > "$out/switch"
diff -u "$d/report.txt" "$out/switch"
python3 -B "$prev/check.py" > "$out/grid"
python3 -B "$prev/check.py" 24000 >> "$out/grid"
diff -u "$prev/report.txt" "$out/grid"
python3 -B "$d/audit.py" > "$out/audit"
diff -u "$d/slack.txt" "$out/audit"
cat "$out/switch" "$out/audit"
