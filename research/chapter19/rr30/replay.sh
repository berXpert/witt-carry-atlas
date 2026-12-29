#!/usr/bin/env bash
set -euo pipefail
r=research/chapter19/rr30
tmp=$(mktemp -d)
tmp=$(cd "$tmp" && pwd)
trap 'rm -rf "$tmp"' EXIT
c++ -O3 -std=c++17 exploration/fast_suffix.cpp $(pkg-config --cflags --libs gmp) -o "$tmp/ghost"
python3 -B "$r/../rr28/census.py" "$tmp/ghost" "$tmp"
for cycle in rr28 rr29 rr30; do
  for part in bounds review; do
    dir="$r/../$cycle/$part"
    python3 -B "$dir/check.py" "$tmp" | diff -u "$dir/expected.txt" -
  done
done
# verify.py also reruns RR29 classification and checks its log.
python3 -B "$r/verify.py" "$tmp" | diff -u "$r/expected.txt" -
echo 'RR30 presentations, kernels and minimal generators passed'
mkdir "$tmp/WittCarryAtlas"
(cd lean
 export LEAN_PATH="$tmp"
 lean -o "$tmp/WittCarryAtlas/RR21.olean" WittCarryAtlas/RR21.lean
 lean WittCarryAtlas/RR30.lean)
echo 'RR30 Lean passed'
