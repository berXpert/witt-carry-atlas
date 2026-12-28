#!/bin/bash
set -eo pipefail
cd "$(dirname "$0")"
tmp=$(mktemp -d)
echo "Scratch space $tmp"
c++ -O3 -std=c++17 ../../../../exploration/fast_suffix.cpp $(pkg-config --cflags --libs gmp) -o "$tmp/ghost"
python3 -B rows.py "$tmp/ghost" | diff -u zeros.txt -
python3 -B build.py "$tmp/ghost" "$tmp" 13 15 17
python3 -B verify.py "$tmp" | diff -u expected.txt -
echo 'D5 silent controls verified'
