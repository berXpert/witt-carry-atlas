#!/usr/bin/env bash
set -euo pipefail
old=research/chapter19/rr28
r=research/chapter19/rr29
tmp=$(mktemp -d)
tmp=$(cd "$tmp" && pwd)
trap 'rm -rf "$tmp"' EXIT
c++ -O3 -std=c++17 exploration/fast_suffix.cpp $(pkg-config --cflags --libs gmp) -o "$tmp/ghost"
python3 -B "$old/census.py" "$tmp/ghost" "$tmp"
for part in "$old/bounds" "$old/review" "$r/bounds" "$r/review"; do
  python3 -B "$part/check.py" "$tmp" | diff -u "$part/expected.txt" -
done
python3 -B "$r/classify.py" "$tmp" | diff -u "$r/expected.txt" -
echo 'RR29 minimum bounds, layouts, joint profiles and kernels passed'
mkdir "$tmp/WittCarryAtlas"
(cd lean
 export LEAN_PATH="$tmp"
 for mod in RR21 RR26 RR27 RR28; do
   lean -o "$tmp/WittCarryAtlas/$mod.olean" "WittCarryAtlas/$mod.lean"
 done
 lean WittCarryAtlas/RR29.lean)
echo 'RR29 Lean passed'
