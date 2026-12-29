#!/usr/bin/env bash
set -euo pipefail
r=research/chapter19/rr32
tmp=$(mktemp -d)
tmp=$(cd "$tmp" && pwd)
trap 'rm -rf "$tmp"' EXIT
c++ -O3 -std=c++17 exploration/fast_suffix.cpp $(pkg-config --cflags --libs gmp) -o "$tmp/ghost"
python3 -B "$r/../rr28/census.py" "$tmp/ghost" "$tmp"
for cycle in rr28 rr29 rr30 rr31 rr32; do
  for part in bounds review; do
    dir="$r/../$cycle/$part"
    python3 -B "$dir/check.py" "$tmp" | diff -u "$dir/expected.txt" -
  done
done
# RR30 verifies the parent presentations and replays RR29 classification.
# RR32 runs RR31 verification before reusing its support enumeration.
for cycle in rr30 rr32; do
  dir="$r/../$cycle"
  python3 -B "$dir/verify.py" "$tmp" | diff -u "$dir/expected.txt" -
done
grep '^cokernel ' "$r/expected.txt" | sed 's/ total / sum /' > "$tmp/direct"
grep '^cokernel ' "$r/review/expected.txt" | diff -u "$tmp/direct" -
echo 'RR32 direct and independent cokernels, bases and degree tests passed'
mkdir "$tmp/WittCarryAtlas"
(cd lean
 export LEAN_PATH="$tmp"
 lean -o "$tmp/WittCarryAtlas/RR21.olean" WittCarryAtlas/RR21.lean
 lean WittCarryAtlas/RR32.lean)
echo 'RR32 Lean passed'
