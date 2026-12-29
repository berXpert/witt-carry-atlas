#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
src=../../../../exploration
if [[ $# == 0 ]]; then
    c++ -std=c++17 -O3 -pthread -I"$src" ../orbit6/rows.cpp $(pkg-config --cflags --libs gmp) -o "$tmp/parents"
    "$tmp/parents" > "$tmp/data"
    set -- "$tmp/data"
fi
c++ -std=c++17 -O3 tree.cpp -o "$tmp/tree"
python3 -B check.py "$1" "$tmp/tree" | diff -u expected.txt -
echo 'D13 extension tree passed'
