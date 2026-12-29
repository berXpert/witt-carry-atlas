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
python3 -B proof.py "$1" | diff -u expected.txt -
echo 'D12 nested separation passed'
