#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
rows=${1:-"$tmp/rows"}
if [[ $# == 0 ]]; then (cd ../../../contact37 && python3 -B rows.py "$rows"); fi
sed '/std::cout.write/ {
r ../../../contact40/ratio.inc
d
}' ../../../contact38/parent.cpp > "$tmp/ratio.cpp"
c++ -O3 -std=c++17 "$tmp/ratio.cpp" -o "$tmp/ea"
"$tmp/ea" "$rows" > "$tmp/data"
python3 -B hybrid.py "$tmp/data" | diff -u hybrid.txt -
(cd ../../../contact41 && python3 -B cuts.py "$tmp/data" | diff -u cuts.txt -)
