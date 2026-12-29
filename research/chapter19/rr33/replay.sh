#!/usr/bin/env bash
set -euo pipefail
r=research/chapter19/rr33
tmp=$(mktemp -d)
tmp=$(cd "$tmp" && pwd)
trap 'rm -rf "$tmp"' EXIT
c++ -O3 -std=c++17 exploration/fast_suffix.cpp $(pkg-config --cflags --libs gmp) -o "$tmp/ghost"
python3 -B "$r/../rr28/census.py" "$tmp/ghost" "$tmp"
# RR32 also checks RR31 and the local generators used here.
python3 -B "$r/../rr32/verify.py" "$tmp" | diff -u "$r/../rr32/expected.txt" -
for dir in "$r/bounds" "$r/review" "$r"; do
  python3 -B "$dir/check.py" "$tmp" | diff -u "$dir/expected.txt" -
done
for file in catalog.csv presentations.txt; do
  diff -u "$r/$file" "$tmp/$file"
done
echo 'RR33 presentations, class signatures and independent checks passed'
mkdir "$tmp/WittCarryAtlas"
(cd lean
 export LEAN_PATH="$tmp"
 for mod in RR21 RR32; do
   lean -o "$tmp/WittCarryAtlas/$mod.olean" "WittCarryAtlas/$mod.lean"
 done
 lean WittCarryAtlas/RR33.lean)
echo 'RR33 Lean passed'
