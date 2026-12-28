#!/bin/sh
set -eu
d=research/chapter14/family24
tmp=$(mktemp -d)
trap 'rm -f "$tmp/panel" "$tmp/entries" "$tmp/report" "$tmp/sparse"; rmdir "$tmp"' EXIT
gp=${1:-gp}
sed 's/n%12!=1/n%12!=7/' research/chapter14/family23/panel.gp | "$gp" -fq -s 512M > "$tmp/panel" 2>&1
cat research/signed/retention/replay.txt "$d/panel.txt" | diff -u - "$tmp/panel"
"$gp" -fq -s 512M < "$d/entries.gp" > "$tmp/entries" 2>&1
cat research/signed/retention/replay.txt "$d/entries.txt" | diff -u - "$tmp/entries"
python3 -B "$d/check.py" > "$tmp/report"
diff -u "$d/report.csv" "$tmp/report"
echo 'Verified the extension and both sets of plane counts.'
python3 -B "$d/sparse.py" > "$tmp/sparse"
diff -u "$d/sparse.txt" "$tmp/sparse"
