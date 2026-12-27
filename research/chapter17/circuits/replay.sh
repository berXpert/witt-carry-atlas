#!/bin/sh
set -eu
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
python3 verify.py
python3 census.py
python3 make_lean.py > "$tmp/Targets.lean"
test -s "$tmp/Targets.lean"
"${CXX:-c++}" -std=c++17 -O3 -Wall -Wextra two.cpp -o "$tmp/two"
"$tmp/two" > "$tmp/winners.tsv"
cmp winners.tsv "$tmp/winners.tsv"
echo 'PASS: inputs, distances, quadratic census, costs, generated Lean source and exhaustive two-product search.'
