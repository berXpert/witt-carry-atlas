#!/usr/bin/env bash
# Reuse the Cycle 2 scratch directory. FULL=1 adds the second 18-digit census.
set -euo pipefail
D=$(cd "$(dirname "$0")" && pwd)
T=${1:?supply the previous Chapter 17 replay directory}
cd "$T"
python3 -B "$D/formal3/table.py" pred14-2970
python3 -B "$D/interior/check.py" | diff -u "$D/interior/results.txt" -
python3 -B "$D/interior/density.py"
python3 -B "$D/signs/check.py" . | diff -u "$D/signs/results.txt" -
g++ -std=c++17 -O3 "$D/holdout/test.cpp" -o family3
./family3 16 s10 > census3.txt
./family3 18 s12 >> census3.txt
diff -u "$D/holdout/results.txt" census3.txt
python3 -B "$D/holdout/blocks.py"
for name in state residue windows; do
    python3 -B "$D/memory/$name.py" | diff -u "$D/memory/$name.txt" -
done
if [[ ${FULL:-0} == 1 ]]; then
    python3 -B "$D/holdout/crosscheck.py" | diff -u "$D/holdout/crosscheck.txt" -
fi
