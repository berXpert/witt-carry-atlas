#!/bin/sh
set -eu
here=research/chapter14/rank3
out=$(mktemp)
trap 'rm -f "$out"' EXIT
"${1:-gp}" -fq -s 512M < "$here/frozen.gp" > "$out" 2>&1 || { cat "$out"; exit 1; }
cat research/signed/retention/replay.txt "$here/replay.txt" | diff -u - "$out"
echo 'Verified retention, eight cross entries and 16 supports on the six-prime progression.'
