#!/bin/sh
set -eu
d=research/chapter14/family14
gp=${1:-gp}
sh research/chapter14/family13/check.sh "$gp"
out=$(mktemp)
trap 'rm -f "$out"' EXIT
"$gp" -fq < "$d/check.gp" > "$out" 2>&1 || { cat "$out"; exit 1; }
diff -u "$d/replay.txt" "$out"
echo 'Verified six box values and the synthetic short gap.'
