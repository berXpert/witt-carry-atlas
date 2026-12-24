#!/bin/sh
set -eu
cd "$(dirname "$0")"
out=$(mktemp)
trap 'rm -f "$out"' EXIT
"$1" -fq inputs.gp > "$out"
python3 -B blocks.py >> "$out"
diff -u replay.txt "$out"
cat "$out"
