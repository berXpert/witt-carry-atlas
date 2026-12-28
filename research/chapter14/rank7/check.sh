#!/bin/sh
set -eu
here=research/chapter14/rank7
out=$(mktemp)
trap 'rm -f "$out"' EXIT
"${1:-gp}" -fq -s 512M < "$here/covers.gp" > "$out" 2>&1 || { cat "$out"; exit 1; }
cat research/chapter14/rank4/replay.txt research/chapter14/rank5/replay.txt research/chapter14/rank6/replay.txt "$here/replay.txt" | diff -u - "$out"
echo 'Verified local controls, nine quartic maps and both pairing bounds.'
