#!/bin/sh
set -eu
cd "$(dirname "$0")"
tmp=$(mktemp)
trap 'rm -f "$tmp"' EXIT
"${1:-gp}" -fq examples.gp >"$tmp" 2>&1 || { cat "$tmp"; exit 1; }
diff -u replay.txt "$tmp"
cat "$tmp"
