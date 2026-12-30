#!/usr/bin/env bash
set -euo pipefail
D=research/chapter16/fifteen
A=${1:?Pass the directory with atlas1 through atlas13}
T=$(mktemp -d)
trap 'rm -f "$T/measure" "$T/ledger.txt" "$T/results.txt"; rmdir "$T"' EXIT
"${CXX:-c++}" -std=c++17 -O3 "$D/measure.cpp" -lgmpxx -lgmp -o "$T/measure"
for task in direct precursor short; do
    args=("$A" "$T/measure")
    if [[ $task == direct ]]; then args+=("$T/ledger.txt"); fi
    "${PYTHON:-python3}" -B "$D/$task.py" "${args[@]}" >> "$T/results.txt"
done
diff -u "$D/ledger.txt" "$T/ledger.txt"
diff -u "$D/results.txt" "$T/results.txt"
