#!/bin/sh
set -eu
cd "$(dirname "$0")"
gp=${1:-gp}
out=$(mktemp)
trap 'rm -f "$out"' EXIT
{
    cat search.gp
    sed '/^test(13,88499,1);/,$d' ../../signed/fixedrank/family.gp
    echo 'test(rows[1][2],rows[1][3],rows[1][4]);'
    cat ../../signed/excessone/dyadic.gp
    echo 'test(rows[1][2],rows[1][3],rows[1][4]);'
    echo quit
} | "$gp" -fq -s 512M > "$out" 2>&1 || { cat "$out"; exit 1; }
diff -u replay.txt "$out"
cat "$out"
"${FLINT_PYTHON:-python3}" -B minimum.py
"${FLINT_PYTHON:-python3}" -B budget.py
