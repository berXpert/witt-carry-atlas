#!/usr/bin/env bash
set -euo pipefail
r=research/chapter19/rr36
tmp=$(mktemp -d)
tmp=$(cd "$tmp" && pwd)
trap 'rm -rf "$tmp"' EXIT
c++ -O3 -std=c++17 exploration/fast_suffix.cpp $(pkg-config --cflags --libs gmp) -o "$tmp/ghost"
python3 -B "$r/../rr28/census.py" "$tmp/ghost" "$tmp"
python3 -B "$r/review/check.py" "$tmp" "$tmp/ghost" | diff -u "$r/review/expected.txt" -
for dir in "$r/bounds" "$r" "$r/../rr35/review"; do
  python3 -B "$dir/check.py" "$tmp" | diff -u "$dir/expected.txt" -
done
echo "RR36 grid, lifts, presentation and separation checks passed"
mkdir "$tmp/WittCarryAtlas"
(cd lean
 export LEAN_PATH="$tmp"
 for mod in RR21 RR32 RR35; do
   lean -o "$tmp/WittCarryAtlas/$mod.olean" "WittCarryAtlas/$mod.lean"
 done
 lean WittCarryAtlas/RR36.lean)
echo 'RR36 Lean passed'
