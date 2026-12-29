#!/usr/bin/env bash
set -euo pipefail
r=research/chapter19/rr37
tmp=$(mktemp -d)
tmp=$(cd "$tmp" && pwd)
trap 'rm -rf "$tmp"' EXIT
c++ -O3 -std=c++17 exploration/fast_suffix.cpp $(pkg-config --cflags --libs gmp) -o "$tmp/ghost"
python3 -B "$r/../rr28/census.py" "$tmp/ghost" "$tmp"
for dir in "$r/../rr33" "$r/../rr35/review" "$r/bounds" "$r/review"; do
  python3 -B "$dir/check.py" "$tmp" | diff -u "$dir/expected.txt" -
done
for file in catalog.csv presentations.txt; do
  diff -u "$r/../rr33/$file" "$tmp/$file"
done
python3 -B "$r/check.py" | diff -u "$r/expected.txt" -
echo 'RR37 presentations, rank separation, site orbits and slope checks passed'
mkdir "$tmp/WittCarryAtlas"
(cd lean
 export LEAN_PATH="$tmp"
 for mod in RR21 RR32 RR35 RR36; do
   lean -o "$tmp/WittCarryAtlas/$mod.olean" "WittCarryAtlas/$mod.lean"
 done
 lean WittCarryAtlas/RR37.lean)
echo 'RR37 Lean passed'
