#!/bin/sh
set -eu
d=research/chapter14/family26
tmp=$(mktemp -d)
trap 'rm -f "$tmp/panel" "$tmp/entries" "$tmp/report"; rmdir "$tmp"' EXIT
gp=${1:-gp}
sed 's/n%12!=1/n%12!=11/' research/chapter14/family23/panel.gp | "$gp" -fq -s 512M > "$tmp/panel" 2>&1
cat research/signed/retention/replay.txt "$d/panel.txt" | diff -u - "$tmp/panel"
sed 's/for(id=23,24/for(id=26,26/' research/chapter14/family24/entries.gp | "$gp" -fq -s 512M > "$tmp/entries" 2>&1
cat research/signed/retention/replay.txt "$d/entries.txt" | diff -u - "$tmp/entries"
python3 -B research/chapter14/family25/check.py --cycle26 > "$tmp/report"
diff -u "$d/report.csv" "$tmp/report"
python3 -B research/chapter14/rank25/sharp.py "$d/entries.txt" 26 --integer > "$tmp/report"
diff -u "$d/sharp.txt" "$tmp/report"
echo 'Verified the independent panel, the frozen symmetric test and exploratory bounds.'
python3 -B "$d/diagnostic.py" > "$tmp/report"
diff -u "$d/diagnostic.txt" "$tmp/report"
sed 's/for(id=23,25/for(id=26,26/' research/chapter14/comparison26/support.gp | "$gp" -fq -s 512M > "$tmp/entries" 2>&1
cat research/signed/retention/replay.txt "$d/support.txt" | diff -u - "$tmp/entries"
python3 -B research/chapter14/comparison26/check.py 26 > "$tmp/report"
diff -u "$d/graph.txt" "$tmp/report"
echo 'Verified the witness radius and the six-coordinate comparison.'
