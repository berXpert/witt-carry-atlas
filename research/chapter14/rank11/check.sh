#!/bin/sh
set -eu
here=research/chapter14/rank11
out=$(mktemp)
trap 'rm -f "$out"' EXIT
"${1:-gp}" -fq -s 512M < "$here/missing.gp" > "$out" 2>&1 || { cat "$out"; exit 1; }
cat research/signed/retention/replay.txt "$here/replay.txt" | diff -u - "$out"
echo "Verified four supports, 146 missing pairs and 729 completions."
