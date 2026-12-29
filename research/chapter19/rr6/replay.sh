#!/usr/bin/env bash
# Run from the repository root. RR5 supplies the reference census.
set -euo pipefail
r=research/chapter19/rr6
tmp=$(mktemp -d)
trap 'rm -f "$tmp/ghost"; rmdir "$tmp"' EXIT
c++ -O3 -std=c++17 exploration/fast_suffix.cpp $(pkg-config --cflags --libs gmp) -o "$tmp/ghost"
for part in decoder review; do
    python3 -B "$r/$part/check.py" "$tmp/ghost" | diff -u "$r/$part/expected.txt" -
    echo "RR6 $part passed"
done
python3 -B "$r/costs.py" "$tmp/ghost" | diff -u "$r/costs.txt" -
python3 -B "$r/planes.py" | diff -u "$r/planes.txt" -
(cd lean && lean WittCarryAtlas/RR6.lean)
echo 'RR6 linear witnesses, projected planes and Lean passed'
