#!/bin/sh
set -eu
gp=${1:-gp}
py=${FLINT_PYTHON:-python3}
d=research/cyclotomic/hilbert
tmp=$(mktemp -d)
trap 'rm -f "$tmp/run" "$tmp/rows" "$tmp/log"; rmdir "$tmp"' EXIT
"$py" -B "$d/tame.py" "$gp"
for n in 1 2 3; do
    "$py" -B "$d/norm.py" "$gp" "$n" >"$tmp/run"
    sed -n '1,3p' "$tmp/run" >>"$tmp/log"
    sed -n '4,$p' "$tmp/run" >"$tmp/rows"
    diff -u "$d/norm$n.json" "$tmp/rows"
done
diff -u "$d/replay.txt" "$tmp/log"
cat "$tmp/log"
