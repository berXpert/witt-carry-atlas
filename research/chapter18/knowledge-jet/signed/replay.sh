#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
rows=${1:-"$tmp/rows"}
if [[ $# == 0 ]]; then python3 -B ../../contact37/rows.py "$rows"; fi
sed '/std::cout.write/ {
r signed.inc
d
}' ../../contact38/parent.cpp > "$tmp/signed.cpp"
c++ -O3 -std=c++17 "$tmp/signed.cpp" -o "$tmp/signed"
"$tmp/signed" "$rows" > "$tmp/data"
python3 -B census.py "$tmp/data" | diff -u expected.txt -
