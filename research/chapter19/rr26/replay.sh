#!/usr/bin/env bash
set -euo pipefail
r=research/chapter19/rr26
tmp=$(mktemp -d)
tmp=$(cd "$tmp" && pwd)
trap 'rm -rf "$tmp"' EXIT
c++ -O3 -std=c++17 exploration/fast_suffix.cpp $(pkg-config --cflags --libs gmp) -o "$tmp/ghost"
python3 -B "$r/regenerate.py" "$tmp/ghost" > "$tmp/51.txt"
python3 -B "$r/witness.py" "$tmp/51.txt" | diff -u "$r/witness.txt" -
python3 -B "$r/bounds/check.py" "$tmp/51.txt" | diff -u "$r/bounds/expected.txt" -
python3 -B "$r/review/check.py" "$tmp/51.txt" "$r/witness.txt" | diff -u "$r/review/expected.txt" -
python3 -B "$r/classify.py" "$tmp/51.txt" "$r/witness.txt" | diff -u "$r/expected.txt" -
echo 'RR26 minimum, witness and classification passed'
mkdir -p "$tmp/WittCarryAtlas"
(cd lean
 lean -o "$tmp/WittCarryAtlas/RR21.olean" WittCarryAtlas/RR21.lean
 LEAN_PATH="$tmp" lean WittCarryAtlas/RR26.lean)
echo 'RR26 Lean passed'
