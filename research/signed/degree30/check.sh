#!/bin/sh
set -eu
d=research/signed/degree30
gp=${1:-gp}
tmp=$(mktemp)
trap 'rm -f "$tmp"' EXIT
"$gp" -fq "$d/rank.gp" > "$tmp" 2>&1
python3 -B "$d/transfer.py" >> "$tmp"
diff -u "$d/replay.txt" "$tmp"
cat "$tmp"
