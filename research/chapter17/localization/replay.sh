#!/usr/bin/env bash
# From the repository root, supply the Chapter 17 Cycle 1 scratch directory.
set -euo pipefail
D=$(cd "$(dirname "$0")" && pwd)
T=${1:?supply the previous Chapter 17 replay directory}
python3 "$D/../digits/check.py" "$T" | diff -u "$D/../digits/results.txt" -
python3 "$D/../flip/flip.py" "$T" "$T/witnesses.tsv" | diff -u "$D/../flip/results.txt" -
cd "$T"
g++ -O3 -std=c++17 "$D/seed.cpp" -lgmpxx -lgmp -o seed
for n in 8 10 12; do ./seed "$n" >"s$n"; done
python3 -B "$D/predict.py" | diff -u "$D/results.txt" -
python3 -B "$D/control.py" | diff -u "$D/control.txt" -
diff -u "$D/ledger.tsv" ledger.tsv
python3 -B "$D/repairs.py" | diff -u "$D/repairs.txt" -
