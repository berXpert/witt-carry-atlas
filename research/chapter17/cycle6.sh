#!/usr/bin/env bash
# Run from repository root. T contains s8 and s12 from Cycle 2.
set -euo pipefail
D=$(cd "$(dirname "$0")" && pwd)
T=$(cd "${1:?supply the seed directory}" && pwd)
R=$(mktemp -d)
trap 'rm -rf "$R"' EXIT
for pair in stems/rule last/select_stems exclusion/crossing; do
    expected=results
    if [[ $pair == exclusion/crossing ]]; then expected=crossing; fi
    python3 -B "$D/$pair.py" "$T" | diff -u "$D/${pair%/*}/$expected.txt" -
done
bash "$D/formal6/check.sh"
if [[ ! -f "$T/s14" ]]; then
    g++ -std=c++17 -O3 "$D/localization/seed.cpp" -lgmpxx -lgmp -o "$R/seed"
    "$R/seed" 14 > "$R/s14"
else
    ln -s "$T/s14" "$R/s14"
fi
python3 -B "$D/exclusion/late.py" "$R" | diff -u "$D/exclusion/late.txt" -
g++ -O3 -std=c++17 "$D/exclusion/project.cpp" -o "$R/project"
(cd "$R" && ./project s14) | diff -u "$D/exclusion/projections.txt" -
g++ -O3 -std=c++17 "$D/twenty/census.cpp" -o "$R/census"
(cd "$R" && ./census s14) | diff -u "$D/twenty/results.txt" -
python3 -B "$D/exclusion/verify.py" "$R" "$R/four.txt" | diff -u "$D/exclusion/results.txt" -
