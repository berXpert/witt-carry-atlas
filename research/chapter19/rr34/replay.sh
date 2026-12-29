#!/usr/bin/env bash
set -euo pipefail
r=research/chapter19/rr34
tmp=$(mktemp -d)
tmp=$(cd "$tmp" && pwd)
trap 'rm -rf "$tmp"' EXIT
c++ -O3 -std=c++17 exploration/fast_suffix.cpp $(pkg-config --cflags --libs gmp) -o "$tmp/ghost"
python3 -B "$r/../rr28/census.py" "$tmp/ghost" "$tmp"
for dir in "$r/review" "$r/bounds" "$r"; do
  python3 -B "$dir/check.py" "$tmp" | diff -u "$dir/expected.txt" -
done
echo 'RR34 charts, propagation, control and dual passed'
mkdir "$tmp/WittCarryAtlas"
(cd lean
 export LEAN_PATH="$tmp"
 for mod in RR21 RR32 RR33; do
   lean -o "$tmp/WittCarryAtlas/$mod.olean" "WittCarryAtlas/$mod.lean"
 done
 lean WittCarryAtlas/RR34.lean)
echo 'RR34 Lean passed'
