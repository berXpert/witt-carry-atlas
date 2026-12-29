#!/bin/sh
set -eu
here=research/chapter14/rank25
out=$(mktemp)
trap 'rm -f "$out"' EXIT
for p in 23 24; do
  python3 -B "$here/sharp.py" research/chapter14/family24/entries.txt "$p" --integer >> "$out"
done
diff -u "$here/report.txt" "$out"
