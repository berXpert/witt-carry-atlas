#!/usr/bin/env bash
# Run from repository root. T contains s12 from Cycle 2.
set -euo pipefail
D=$(cd "$(dirname "$0")" && pwd)
T=$(cd "${1:?supply the seed directory}" && pwd)
R=$(mktemp -d)
trap 'rm -rf "$R"' EXIT
python3 -B "$D/fourth/derive.py" | diff -u "$D/fourth/results.txt" -
if [[ ! -f "$T/s14" ]]; then
    g++ -std=c++17 -O3 "$D/localization/seed.cpp" -lgmpxx -lgmp -o "$R/seed"
    "$R/seed" 14 > "$R/s14"
else
    ln -s "$T/s14" "$R/s14"
fi
python3 -B "$D/forecast/bridge.py" "$T" "$R" | diff -u "$D/forecast/bridge.txt" -
python3 -B "$D/forecast/predict20.py" "$R" > "$R/forecast.txt"
g++ -std=c++17 -O3 "$D/twenty/census.cpp" -o "$R/census"
(cd "$R" && ./census s14 > census.txt)
diff -u "$D/twenty/results.txt" "$R/census.txt"
python3 -B "$D/forecast/compare.py" "$R/forecast.txt" "$R/four.txt" | diff -u "$D/forecast/comparison.txt" -
bash "$D/formal5/check.sh"
