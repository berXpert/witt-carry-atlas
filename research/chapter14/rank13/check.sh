#!/bin/sh
set -eu
here=research/chapter14/rank13
out=$(mktemp)
trap 'rm -f "$out"' EXIT
python3 -B "$here/query.py" > "$out"
diff -u "$here/replay.txt" "$out"
echo 'Verified the minimax costs and eight archived control comparisons.'
