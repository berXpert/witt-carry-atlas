#!/bin/sh
# Rebuild both kinds of finite-field tests, the divisor check and Lean bridge.
set -eu
gp=${1:-gp}
py=${FLINT_PYTHON:-python3}
case ${2:-} in
    "") limit=6 ;;
    --full) limit=7 ;;
    *) echo "usage: sh check.sh /path/to/gp [--full]" >&2; exit 1 ;;
esac
c=research/cyclotomic
d=$c/inert
tmp=$(mktemp -d)
trap 'rm -f "$tmp/product" "$tmp"/*.txt; rmdir "$tmp"' EXIT
"${CXX:-c++}" -O3 -std=c++17 -Wall -Wextra -Werror "$d/product.cpp" -o "$tmp/product"
"$py" -B "$d/inert.py" "$gp" "$tmp/product" "$limit" >"$tmp/inert.txt"
head -n "$((limit*2))" "$d/replay.txt" >"$tmp/reference.txt"
diff -u "$tmp/reference.txt" "$tmp/inert.txt"
tail -2 "$tmp/inert.txt"
"$py" -B "$c/onesided/split.py" "$gp" >"$tmp/split.txt"
diff -u "$c/onesided/replay.txt" "$tmp/split.txt"
tail -2 "$tmp/split.txt"
"$py" -B "$c/pole/weights.py" >"$tmp/weights.txt"
diff -u "$c/pole/weights.txt" "$tmp/weights.txt"
(cd lean && lean -DwarningAsError=true ../research/cyclotomic/poleformal/Pole.lean)
