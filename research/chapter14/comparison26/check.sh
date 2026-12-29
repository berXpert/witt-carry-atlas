#!/bin/sh
set -eu
d=research/chapter14/comparison26
tmp=$(mktemp -d)
trap 'rm -f "$tmp/raw" "$tmp/report"; rmdir "$tmp"' EXIT
gp=${1:-gp}
"$gp" -fq -s 512M "$d/support.gp" > "$tmp/raw" 2>&1
cat research/signed/retention/replay.txt "$d/support.txt" | diff -u - "$tmp/raw"
python3 -B "$d/check.py" > "$tmp/report"
diff -u "$d/report.txt" "$tmp/report"
cat "$tmp/report"
