#!/usr/bin/env bash
# Run in a scratch directory containing atlas12 and rows.
set -euo pipefail
D=$(cd "$(dirname "$0")" && pwd)
g++ -std=c++17 -O3 "$D/near.cpp" -o near
./near 1 <rows >cross
./near 7 <rows >other
diff -u <(sort cross) <(sort other)
python3 "$D/verify.py"
diff -u "$D/witnesses.tsv" witnesses.tsv
python3 "$D/solve.py" | diff -u "$D/solution" -
python3 "$D/rank.py" | diff -u "$D/ranks" -
