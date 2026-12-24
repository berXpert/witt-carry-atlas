#!/bin/sh
set -eu
cd "$(dirname "$0")"
tmp=$(mktemp)
trap 'rm -f "$tmp"' EXIT
python3 -B check.py > "$tmp"
diff -u replay.txt "$tmp"
"${1:-gp}" -fq branch.gp > "$tmp"
diff -u replay.txt "$tmp"
cat "$tmp"
