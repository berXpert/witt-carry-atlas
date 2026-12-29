#!/usr/bin/env bash
# Run from the repository root.
set -euo pipefail
r=research/chapter19/rr7
tmp=$(mktemp -d)
trap 'rm -f "$tmp/ghost"; rmdir "$tmp"' EXIT
c++ -O3 -std=c++17 exploration/fast_suffix.cpp $(pkg-config --cflags --libs gmp) -o "$tmp/ghost"
for part in orbits review; do
    python3 -B "$r/$part/check.py" "$tmp/ghost" | diff -u "$r/$part/expected.txt" -
    echo "RR7 $part passed"
done
python3 -B "$r/linear.py" "$tmp/ghost" | diff -u "$r/linear.txt" -
(cd lean && lean WittCarryAtlas/RR7.lean)
echo 'RR7 linear costs and Lean passed'
