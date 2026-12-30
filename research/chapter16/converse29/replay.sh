#!/usr/bin/env bash
# Run at the repository root. The second argument is a fresh scratch directory.
set -eo pipefail
atlas=$1
scratch=$2
D=research/chapter16/converse29
c++ -O3 -std=c++17 "$D/jets.cpp" -lgmpxx -lgmp -o "$scratch/jets"
c++ -O3 -std=c++17 "$D/delay.cpp" -lgmpxx -lgmp -o "$scratch/delay"
c++ -O3 -std=c++17 exploration/fast_suffix.cpp -lgmp -o "$scratch/ghost"
python3 -B "$D/survey.py" "$atlas" "$scratch/jets" |
    python3 -B "$D/audit.py" "$atlas"
python3 -B research/chapter16/precursor28/entries.py "$atlas" "$scratch/ghost" |
    tee "$scratch/entries" | python3 -B "$D/equal.py"
python3 -B research/chapter16/precursor28/check.py < "$scratch/entries" |
    diff -u research/chapter16/precursor28/results.txt -
for n in 12 13; do
    python3 -B "$D/ordinary.py" "$atlas" "$scratch/jets" "$n" |
        tee "$scratch/prefixes$n" |
        "$scratch/delay" "$n" 2>"$scratch/records$n"
    head -n 2 "$scratch/prefixes$n"
    python3 -B "$D/direct.py" "$scratch/ghost" < "$scratch/records$n"
done
