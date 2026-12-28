#!/bin/sh
set -eu
d=research/chapter14/family11
out=$(mktemp)
trap 'rm -f "$out"' EXIT
python3 -B research/chapter14/family10/bound.py
"${1:-gp}" -fq -s 512M < "$d/check.gp" > "$out" 2>&1 || { cat "$out"; exit 1; }
diff -u "$d/replay.txt" "$out"
echo 'Verified 1,528 sign comparisons and eight local determinants.'
