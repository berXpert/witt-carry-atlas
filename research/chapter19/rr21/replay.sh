#!/usr/bin/env bash
set -euo pipefail
r=research/chapter19/rr21
tmp=$(mktemp -d)
trap 'rm -f "$tmp/ghost"; rmdir "$tmp"' EXIT
c++ -O3 -std=c++17 exploration/fast_suffix.cpp $(pkg-config --cflags --libs gmp) -o "$tmp/ghost"
python3 -B "$r/carry/check.py" "$tmp/ghost" | diff -u "$r/carry/expected.txt" -
python3 -B "$r/predict.py" | diff -u "$r/forecast.txt" -
python3 -B "$r/transition.py"
python3 -B "$r/review/check.py" | diff -u "$r/review/expected.txt" -
python3 -B "$r/review/basis.py" "$r/forecast.txt"
echo 'RR21 raw carries, forecast and independent audit passed'
(cd lean && lean WittCarryAtlas/RR21.lean)
echo 'RR21 Lean passed'
