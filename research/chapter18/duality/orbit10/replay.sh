#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
src=../../../../exploration
c++ -std=c++17 -O3 -pthread -I"$src" ../orbit6/rows.cpp $(pkg-config --cflags --libs gmp) -o "$tmp/parents"
"$tmp/parents" > "$tmp/data"
python3 -B verify.py "$tmp/data" | diff -u expected.txt -
echo 'D10 fixed readings passed'
