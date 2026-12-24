#!/bin/sh
set -eu
d=research/signed/unbounded
tmp=$(mktemp)
trap 'rm -f "$tmp"' EXIT
python3 -B "$d/finite.py" > "$tmp"
diff -u "$d/replay.txt" "$tmp"
cat "$tmp"
