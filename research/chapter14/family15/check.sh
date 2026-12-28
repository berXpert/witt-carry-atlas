#!/bin/sh
set -eu
d=research/chapter14/family15
sh research/chapter14/family14/check.sh "${1:-gp}"
out=$(mktemp)
trap 'rm -f "$out"' EXIT
python3 -B "$d/check.py" > "$out"
diff -u "$d/replay.txt" "$out"
echo 'Verified determinant, quadratic and Fourier controls.'
