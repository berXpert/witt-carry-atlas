#!/bin/sh
set -eu
here=research/chapter14/rank15
out=$(mktemp)
trap 'rm -f "$out"' EXIT
"${1:-gp}" -fq -s 512M < "$here/twelve.gp" > "$out" 2>&1 || { cat "$out"; exit 1; }
cat research/signed/retention/replay.txt "$here/replay.txt" | diff -u - "$out"
python3 -B "$here/verify.py" "$out"
