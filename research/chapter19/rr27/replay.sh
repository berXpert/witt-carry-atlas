#!/usr/bin/env bash
set -euo pipefail
r=research/chapter19/rr27
old=research/chapter19/rr26
tmp=$(mktemp -d)
tmp=$(cd "$tmp" && pwd)
trap 'rm -rf "$tmp"' EXIT
c++ -O3 -std=c++17 exploration/fast_suffix.cpp $(pkg-config --cflags --libs gmp) -o "$tmp/ghost"
python3 -B "$r/census.py" "$tmp/ghost" "$tmp" | diff -u "$r/census.txt" -
diff -u "$r/witness.txt" "$tmp/54.txt"
python3 -B "$old/witness.py" "$tmp/51.txt" | diff -u "$old/witness.txt" -
python3 -B "$old/bounds/check.py" "$tmp/51.txt" | diff -u "$old/bounds/expected.txt" -
python3 -B "$old/review/check.py" "$tmp/51.txt" "$old/witness.txt" | diff -u "$old/review/expected.txt" -
# compare runs RR26 classification and RR27 direct ranks and checks their logs.
python3 -B "$r/compare.py" "$tmp" | diff -u "$r/expected.txt" -
python3 -B "$r/bounds/check.py" "$tmp/51.txt" | diff -u "$r/bounds/expected.txt" -
echo 'RR27 census, parent bounds, ranks, witness and classification passed'
mkdir "$tmp/WittCarryAtlas"
(cd lean
 export LEAN_PATH="$tmp"
 for mod in RR21 RR26; do
   lean -o "$tmp/WittCarryAtlas/$mod.olean" "WittCarryAtlas/$mod.lean"
 done
 lean WittCarryAtlas/RR27.lean)
echo 'RR27 Lean passed'
