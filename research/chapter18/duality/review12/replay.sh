#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
tmp=$(mktemp -d)
if [ "$#" -eq 0 ]; then
  src=../../../../exploration
  c++ -std=c++17 -O3 -pthread -I"$src" ../orbit6/rows.cpp $(pkg-config --cflags --libs gmp) -o "$tmp/rows"
  "$tmp/rows" > "$tmp/data"
  data="$tmp/data"
else
  data="$1"
fi
(cd ../review11 && python3 -B generate.py "$data" "$tmp/X.npy")
python3 -B check.py "$tmp/X.npy" | diff -u expected.txt -
echo 'D12 readings verified'
