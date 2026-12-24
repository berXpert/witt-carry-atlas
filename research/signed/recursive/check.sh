#!/bin/sh
set -eu
d=research/signed/recursive
gp=${1:-gp}
tmp=$(mktemp)
trap 'rm -f "$tmp"' EXIT
"$gp" -fq -s 512M "$d/rank.gp" > "$tmp" 2>&1
python3 -B "$d/check.py" >> "$tmp"
diff -u "$d/replay.txt" "$tmp"
cat "$tmp"
