#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
rows=${1:-"$tmp/rows"}
if [[ $# == 0 ]]; then (cd ../../../contact37 && python3 -B rows.py "$rows"); fi
c++ -O3 -std=c++17 ../../../contact38/ghost.cpp $(pkg-config --cflags --libs gmp) -o "$tmp/ghost"
python3 -B edges.py "$tmp/ghost" | diff -u edges.txt -
sed '/std::cout.write/ {
r ea.inc
d
}' ../../../contact38/parent.cpp > "$tmp/ea.cpp"
c++ -O3 -std=c++17 "$tmp/ea.cpp" -o "$tmp/ea"
"$tmp/ea" "$rows" > "$tmp/data"
python3 -B ea.py "$tmp/data" | diff -u ea.txt -
