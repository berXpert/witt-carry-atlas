#!/bin/sh
set -eu
here=research/chapter14/family9
out=$(mktemp)
trap 'rm -f "$out"' EXIT
"${1:-gp}" -fq -s 512M < "$here/check.gp" > "$out" 2>&1 || { cat "$out"; exit 1; }
cat research/signed/retention/replay.txt "$here/replay.txt" | diff -u - "$out"
echo "Verified five forced-mark supports and all opposite-side omissions."
