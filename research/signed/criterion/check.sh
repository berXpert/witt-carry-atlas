#!/bin/sh
set -eu
cd "$(dirname "$0")"
tmp=$(mktemp)
trap 'rm -f "$tmp"' EXIT
python3 -B criterion.py > "$tmp"
diff -u replay.csv "$tmp"
echo "38 raw quartic predictions, eight finite splits and precision checks passed."
