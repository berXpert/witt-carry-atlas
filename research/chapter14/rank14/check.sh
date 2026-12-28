#!/bin/sh
set -eu
here=research/chapter14/rank14
out=$(mktemp)
trap 'rm -f "$out"' EXIT
python3 -B "$here/gap.py" > "$out"
cat research/chapter14/rank13/replay.txt "$here/replay.txt" | diff -u - "$out"
echo 'Verified the gap tests and mixed controls.'
