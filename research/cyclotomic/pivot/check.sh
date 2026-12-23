#!/bin/sh
set -eu
c=research/cyclotomic
gp=${1:-gp}
py=${FLINT_PYTHON:-python3}
tmp=$(mktemp -d)
trap 'rm -f "$tmp/distribution" "$tmp/witt" "$tmp/pivot" "$tmp/compare"; rmdir "$tmp"' EXIT
(
for n in 2 3; do
    "$py" -B "$c/distribution/check.py" "$gp" "$n"
done >"$tmp/distribution"
diff -u "$c/distribution/replay.txt" "$tmp/distribution"
echo "Robert distribution checks passed"
) & distribution=$!
(
for n in 1 2 3; do
    "$py" -B "$c/witt/check.py" "$gp" "$n"
done >"$tmp/witt"
diff -u "$c/witt/replay.txt" "$tmp/witt"
echo "Witt coordinates and transfer checks passed"
) & witt=$!
(
for n in 1 2 3 4; do
    "$py" -B "$c/pivot/pivot.py" "$gp" "$n"
done >"$tmp/pivot"
diff -u "$c/pivot/replay.txt" "$tmp/pivot"
python3 -B "$c/pivot/compare.py" "$tmp/pivot" >"$tmp/compare"
diff -u "$c/pivot/comparison.txt" "$tmp/compare"
cat "$tmp/compare"
) & pivot=$!
failed=0
for job in "$distribution" "$witt" "$pivot"; do
    wait "$job" || failed=1
done
[ "$failed" = 0 ]
(cd lean && lean -DwarningAsError=true ../research/cyclotomic/lifting/Lift.lean)
