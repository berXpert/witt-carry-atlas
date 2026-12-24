#!/bin/sh
set -eu
d=research/signed/generaltransport
gp=${1:-gp}
tmp=$(mktemp)
trap 'rm -f "$tmp"' EXIT
"$gp" -fq "$d/examples.gp" >"$tmp" 2>&1
python3 -B "$d/verify.py" >>"$tmp"
diff -u "$d/replay.txt" "$tmp"
cat "$tmp"
