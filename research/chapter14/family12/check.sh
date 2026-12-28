#!/bin/sh
set -eu
d=research/chapter14/family12
gp=${1:-gp}
sh research/chapter14/family11/check.sh "$gp"
out=$(mktemp)
trap 'rm -f "$out"' EXIT
"$gp" -fq < "$d/check.gp" > "$out" 2>&1 || { cat "$out"; exit 1; }
diff -u "$d/replay.txt" "$out"
echo 'Verified ten combined determinant divisors.'
