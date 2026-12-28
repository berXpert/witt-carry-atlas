#!/bin/sh
set -eu
d=research/chapter14/family22
tmp=$(mktemp -d)
trap 'rm -f "$tmp/panel" "$tmp/report" "$tmp/bounds"; rmdir "$tmp"' EXIT
python3 -B research/chapter14/family10/bound.py > "$tmp/bounds"
diff -u "$d/bounds.txt" "$tmp/bounds"
"${1:-gp}" -fq -s 512M < "$d/panel.gp" > "$tmp/panel" 2>&1
cat research/signed/retention/replay.txt "$d/panel.txt" | diff -u - "$tmp/panel"
python3 -B "$d/check.py" > "$tmp/report"
diff -u "$d/report.txt" "$tmp/report"
echo 'Verified threshold, all eligible inputs and tail scores.'
