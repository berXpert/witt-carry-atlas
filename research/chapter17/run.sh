#!/usr/bin/env bash
# From the repository root, pass an empty directory for intermediates.
set -euo pipefail
D=$(cd "$(dirname "$0")" && pwd)
T=${1:?supply an empty scratch directory}
mkdir -p "$T"
cd "$T"
[[ -z "$(ls -A)" ]] || { echo "Please use an empty scratch directory" >&2; exit 1; }
export OMP_NUM_THREADS=${OMP_NUM_THREADS:-4}
python3 "$D/geometry/check.py" | diff -u "$D/geometry/expected.txt" -
g++ -O3 -fopenmp -std=c++17 "$D/../chapter16/ancestry/scan.cpp" -lgmpxx -lgmp -o scan
for n in {1..12}; do ./scan "$n" >"atlas$n"; done
python3 "$D/twelve/generate.py" >rows
bash "$D/twelve/replay.sh"
python3 "$D/ancestry/check.py" . witnesses.tsv | diff -u "$D/ancestry/results.txt" -
g++ -std=c++17 -O3 "$D/scale/family.cpp" -lgmpxx -lgmp -o family
for n in 6 8 10 12 14; do ./family "$n" >"f$n"; done
python3 "$D/scale/check.py" | diff -u "$D/scale/results.txt" -
python3 "$D/protection/plane.py" "$PWD/rows" | diff -u "$D/protection/plane.txt" -
