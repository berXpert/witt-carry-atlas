#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
rows=${1:-"$tmp/rows"}
if [[ $# == 0 ]]; then (cd ../../../contact37 && python3 -B rows.py "$rows"); fi
sed '/std::cout.write/ {
r ../../kj2/windows/ea.inc
d
}' ../../../contact38/parent.cpp > "$tmp/ea.cpp"
c++ -O3 -std=c++17 "$tmp/ea.cpp" -o "$tmp/ea"
"$tmp/ea" "$rows" > "$tmp/data"
python3 -B frontier.py "$tmp/data" | diff -u frontier.txt -
