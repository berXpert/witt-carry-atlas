#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
src=../../../../exploration
c++ -std=c++17 -O3 -pthread -I"$src" rows.cpp $(pkg-config --cflags --libs gmp) -o "$tmp/machine"
c++ -std=c++17 -O3 "$src/fast_suffix.cpp" $(pkg-config --cflags --libs gmp) -o "$tmp/ghost"
"$tmp/machine" > "$tmp/data"
python3 -B check.py "$tmp/ghost" "$tmp/data" | diff -u expected.txt -
echo 'D6 full thirteen-unit orbit check passed'
