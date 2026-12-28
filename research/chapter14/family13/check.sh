#!/bin/sh
set -eu
d=research/chapter14/family13
gp=${1:-gp}
sh research/chapter14/family12/check.sh "$gp"
out=$(mktemp)
trap 'rm -f "$out"' EXIT
"$gp" -fq < "$d/check.gp" > "$out" 2>&1 || { cat "$out"; exit 1; }
diff -u "$d/replay.txt" "$out"
echo 'Verified 166 local primes and three large-cofactor hits.'
