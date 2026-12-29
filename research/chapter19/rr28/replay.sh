#!/usr/bin/env bash
set -euo pipefail
r=research/chapter19/rr28
tmp=$(mktemp -d)
tmp=$(cd "$tmp" && pwd)
trap 'rm -rf "$tmp"' EXIT
c++ -O3 -std=c++17 exploration/fast_suffix.cpp $(pkg-config --cflags --libs gmp) -o "$tmp/ghost"
python3 -B "$r/census.py" "$tmp/ghost" "$tmp"
for part in bounds review; do
  python3 -B "$r/$part/check.py" "$tmp" | diff -u "$r/$part/expected.txt" -
done
python3 -B "$r/verify.py" "$tmp" | diff -u "$r/expected.txt" -
for label in 33 36 42 45 45-control; do
  diff -u "$r/witnesses/witness-$label.txt" "$tmp/witness-$label.txt"
done
echo 'RR28 lower bounds, five witnesses, slices and tripling checks passed'
mkdir "$tmp/WittCarryAtlas"
(cd lean
 export LEAN_PATH="$tmp"
 for mod in RR21 RR26; do
   lean -o "$tmp/WittCarryAtlas/$mod.olean" "WittCarryAtlas/$mod.lean"
 done
 lean WittCarryAtlas/RR28.lean)
echo 'RR28 Lean passed'
