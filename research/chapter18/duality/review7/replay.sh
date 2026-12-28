#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
tmp=$(mktemp -d)
echo "Scratch directory $tmp"
src=../../../../exploration
c++ -std=c++17 -O3 -pthread -I"$src" ../orbit6/rows.cpp $(pkg-config --cflags --libs gmp) -o "$tmp/machine"
c++ -std=c++17 -O3 "$src/fast_suffix.cpp" $(pkg-config --cflags --libs gmp) -o "$tmp/ghost"
"$tmp/machine" > "$tmp/data"
{
  python3 -B future7.py
  python3 -B controls.py "$tmp/ghost" "$tmp/data"
  python3 -B child.py "$tmp/data"
} | diff -u expected.txt -
echo 'D7 thirteen-unit continuation checks passed'
