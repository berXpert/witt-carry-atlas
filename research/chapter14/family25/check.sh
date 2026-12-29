#!/bin/sh
set -eu
d=research/chapter14/family25
tmp=$(mktemp -d)
trap 'rm -f "$tmp/panel" "$tmp/entries" "$tmp/report"; rmdir "$tmp"' EXIT
gp=${1:-gp}
sed 's/n%12!=1/n%12!=5/' research/chapter14/family23/panel.gp | "$gp" -fq -s 512M > "$tmp/panel" 2>&1
cat research/signed/retention/replay.txt "$d/panel.txt" | diff -u - "$tmp/panel"
sed 's/for(id=23,24/for(id=25,25/' research/chapter14/family24/entries.gp | "$gp" -fq -s 512M > "$tmp/entries" 2>&1
cat research/signed/retention/replay.txt "$d/entries.txt" | diff -u - "$tmp/entries"
python3 -B "$d/check.py" > "$tmp/report"
diff -u "$d/report.csv" "$tmp/report"
python3 -B "$d/symmetric.py" > "$tmp/report"
diff -u "$d/symmetric.txt" "$tmp/report"
python3 -B research/chapter14/rank25/sharp.py "$d/entries.txt" 25 --integer > "$tmp/report"
diff -u "$d/sharp.txt" "$tmp/report"
echo 'Verified the independent panel, both frozen margins and exploratory bounds.'
