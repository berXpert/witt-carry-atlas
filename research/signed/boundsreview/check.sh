#!/bin/sh
set -eu
tmp=$(mktemp)
trap 'rm -f "$tmp"' EXIT
dir=$(dirname "$0")
python3 -B "$dir/verify.py" "${1:-gp}" > "$tmp"
diff -u "$dir/replay.txt" "$tmp"
cat "$tmp"
