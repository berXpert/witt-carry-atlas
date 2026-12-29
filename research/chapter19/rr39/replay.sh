#!/usr/bin/env bash
set -euo pipefail
r=research/chapter19/rr39
tmp=$(mktemp -d)
tmp=$(cd "$tmp" && pwd)
trap 'rm -rf "$tmp"' EXIT
c++ -O3 -std=c++17 exploration/fast_suffix.cpp $(pkg-config --cflags --libs gmp) -o "$tmp/ghost"
python3 -B "$r/carry/check.py" "$tmp/ghost" | diff -u "$r/carry/expected.txt" -
python3 -B "$r/predict.py" | diff -u "$r/forecast.txt" -
echo 'RR39 raw hypotheses and frozen prediction passed'
python3 -B "$r/review/check.py" "$tmp/ghost" "$tmp" | diff -u "$r/review/expected.txt" -
python3 -B "$r/verify.py" "$tmp"
mkdir -p "$tmp/WittCarryAtlas"
(cd lean
 lean -o "$tmp/WittCarryAtlas/RR21.olean" WittCarryAtlas/RR21.lean
 LEAN_PATH="$tmp" lean -o "$tmp/WittCarryAtlas/RR22.olean" WittCarryAtlas/RR22.lean
 LEAN_PATH="$tmp" lean -o "$tmp/WittCarryAtlas/RR32.olean" WittCarryAtlas/RR32.lean
 LEAN_PATH="$tmp" lean WittCarryAtlas/RR39.lean)
echo 'RR39 Lean passed'
