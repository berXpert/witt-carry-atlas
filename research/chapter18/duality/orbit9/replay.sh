#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
src=../../../../exploration
c++ -std=c++17 -O3 -pthread -I"$src" ../orbit6/rows.cpp $(pkg-config --cflags --libs gmp) -o "$tmp/parents"
c++ -std=c++17 -O3 "$src/fast_suffix.cpp" $(pkg-config --cflags --libs gmp) -o "$tmp/ghost"
c++ -std=c++17 -O3 directions.cpp -o "$tmp/directions"
"$tmp/parents" > "$tmp/data"
python3 -B verify9.py "$tmp/data" "$tmp/ghost" "$tmp/directions" | diff -u expected.txt -
echo 'D9 parent checks passed'
