#!/usr/bin/env bash
# Run at the repository root. The second argument is a fresh scratch directory.
set -eo pipefail
atlas=$1
work=$2
jobs=$3
D=research/chapter16/sixteen31
old=research/chapter16/converse29
c++ -O3 -std=c++17 "$old/jets.cpp" -lgmpxx -lgmp -o "$work/jets"
c++ -O3 -std=c++17 "$D/filter.cpp" -lgmpxx -lgmp -o "$work/filter"
c++ -O3 -std=c++17 exploration/fast_suffix.cpp -lgmp -o "$work/ghost"
if [[ -n "$4" ]]; then
    survey=$4
else
    survey="$work/survey"
    python3 -B "$old/survey.py" "$atlas" "$work/jets" > "$survey"
fi
python3 -B "$D/generate.py" "$atlas" "$work/jets" "$jobs" > "$work/jets13"
"$work/filter" < "$work/jets13" 2> "$work/extra" | tee "$work/scan"
python3 -B "$D/residual.py" "$work/ghost" "$jobs" < "$work/extra" > "$work/direct"
python3 -B "$D/summary.py" "$work/extra" "$work/direct"
python3 -B "$D/count16.py" "$atlas" "$work/scan"
python3 -B "$D/signs.py" "$atlas" "$work/jets13" "$survey" "$work/ghost"
