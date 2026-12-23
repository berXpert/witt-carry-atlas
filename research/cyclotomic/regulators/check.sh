#!/bin/sh
set -eu
c=research/cyclotomic
python3 -B "$c/normalization/check.py"
(cd lean && lean --version && lean -DwarningAsError=true ../research/cyclotomic/cancellation/Determinant.lean)
if [ "$#" -eq 0 ]; then
    python3 -B "$c/regulators/compare.py"
else
    out=$(mktemp)
    trap 'rm -f "$out"' EXIT
    python3 -B "$c/regulators/compare.py" "$@" > "$out"
    diff -u "$c/regulators/results.txt" "$out"
    cat "$out"
fi
