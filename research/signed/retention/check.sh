#!/bin/sh
set -eu
here=$(dirname "$0")
out=$(mktemp)
trap 'rm -f "$out"' EXIT
"${1:-gp}" -fq -s 512M < "$here/retention.gp" > "$out" 2>&1
diff -u "$here/replay.txt" "$out"
echo "Verified Hesse retention for k=1..12."
