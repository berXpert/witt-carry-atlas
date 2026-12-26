#!/usr/bin/env bash
# From repository root, reuse the s8 and s12 ghost files from Cycle 2.
set -euo pipefail
D=$(cd "$(dirname "$0")" && pwd)
S=$(cd "${1:?provide the seed directory}" && pwd)
T=$(mktemp -d)
trap 'rm -rf "$T"' EXIT
python3 -B "$D/suffix4/check.py" "$S" | diff -u "$D/suffix4/results.txt" -
g++ -std=c++17 -O3 "$D/prefix/check.cpp" -o "$T/verify"
(cd "$T" && ./verify "$S/s12") | diff -u "$D/prefix/results.txt" -
diff -u "$D/holdout/pairs.txt" "$T/prefix-pairs.txt"
python3 -B "$D/prediction/check.py" "$S/s12" | diff -u "$D/prediction/results.txt" -
python3 -B "$D/formal4/table.py"
bash "$D/formal4/check.sh"
