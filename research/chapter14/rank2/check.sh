#!/bin/sh
set -eu
here=research/chapter14/rank2
out=$(mktemp)
trap 'rm -f "$out"' EXIT
"${1:-gp}" -fq -s 512M < "$here/pairs.gp" > "$out" 2>&1 || { cat "$out"; exit 1; }
cat research/signed/retention/replay.txt "$here/replay.txt" | diff -u - "$out"
echo 'Verified retention and all 162 residual pairs.'
