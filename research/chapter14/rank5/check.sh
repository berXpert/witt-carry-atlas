#!/bin/sh
set -eu
here=research/chapter14/rank5
out=$(mktemp)
trap 'rm -f "$out"' EXIT
"${1:-gp}" -fq -s 512M < "$here/signs.gp" > "$out" 2>&1 || { cat "$out"; exit 1; }
cat research/chapter14/rank4/replay.txt "$here/replay.txt" | diff -u - "$out"
echo 'Verified both signature controls and four local square-class tables.'
