#!/bin/sh
set -eu
gp=${1:-gp}
cd "$(dirname "$0")"
tmp=$(mktemp)
trap 'rm -f "$tmp"' EXIT
"$gp" -fq family.gp > "$tmp" 2>&1
"$gp" -fq hesse.gp >> "$tmp" 2>&1
python3 -B symbols.py >> "$tmp"
diff -u replay.txt "$tmp"
cat "$tmp"
