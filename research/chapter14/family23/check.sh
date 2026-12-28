#!/bin/sh
set -eu
d=research/chapter14/family23
tmp=$(mktemp -d)
trap 'rm -f "$tmp/panel" "$tmp/report" "$tmp/planes"; rmdir "$tmp"' EXIT
"${1:-gp}" -fq -s 512M < "$d/panel.gp" > "$tmp/panel" 2>&1
cat research/signed/retention/replay.txt "$d/panel.txt" | diff -u - "$tmp/panel"
python3 -B "$d/check.py" > "$tmp/report"
diff -u "$d/report.txt" "$tmp/report"
"${1:-gp}" -fq -s 512M < "$d/planes.gp" > "$tmp/planes" 2>&1
cat research/signed/retention/replay.txt "$d/planes.txt" | diff -u - "$tmp/planes"
echo 'Verified all eligible inputs, tail scores and order-four planes.'
