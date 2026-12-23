#!/bin/sh
set -eu
c=research/cyclotomic
gp=${1:-gp}
py=${FLINT_PYTHON:-python3}
tmp=$(mktemp -d)
trap 'rm -f "$tmp/gp" "$tmp/err" "$tmp/local" "$tmp/compare" "$tmp/norm"; rmdir "$tmp"' EXIT
"$gp" -fq -s 256M "$c/artin/unit.gp" >"$tmp/gp" 2>"$tmp/err" || {
    cat "$tmp/err" "$tmp/gp" >&2
    exit 1
}
if [ -s "$tmp/err" ]; then cat "$tmp/err" >&2; exit 1; fi
diff -u "$c/artin/replay.txt" "$tmp/gp"
echo "Wiles trace passed"
for n in 1 2 3; do
    "$py" -B "$c/local/local.py" "$gp" "$n"
done > "$tmp/local"
diff -u "$c/local/replay.txt" "$tmp/local"
python3 -B "$c/local/compare.py" "$tmp/local" "$tmp/gp" >"$tmp/compare"
diff -u "$c/local/comparison.txt" "$tmp/compare"
cat "$tmp/compare"
python3 -B "$c/norm/check.py" >"$tmp/norm"
diff -u "$c/norm/replay.txt" "$tmp/norm"
echo "Auxiliary determinant replay passed"
(cd lean && lean -DwarningAsError=true ../research/cyclotomic/derivative/Artin.lean)
