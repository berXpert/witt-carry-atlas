#!/bin/sh
set -eu
d=research/signed/at89
gp=${1:-gp}
tmp=$(mktemp)
trap 'rm -f "$tmp"' EXIT
python3 -B "$d/check.py" > "$tmp"
diff -u "$d/replay.txt" "$tmp"
"$gp" -fq -s 1024M "$d/branch.gp" > "$tmp" 2>&1
diff -u "$d/replay.txt" "$tmp"
