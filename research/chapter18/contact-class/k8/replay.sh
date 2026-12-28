#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")/.."
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
src=../../../exploration
if [[ $# == 1 ]]; then
    rows=$1
else
    rows=$tmp/rows
    python3 -B k6/rows.py "$rows" | diff -u k6/rows.txt -
fi
sed '/^int main/,$d' k6/stops.cpp > "$tmp/pair.hpp"
c++ -O3 -std=c++17 -I"$tmp" k8/hit.cpp -o "$tmp/hit"
for pair in ../duality/orbit7/machine.cpp k8/high.cpp; do
    c++ -O3 -std=c++17 -pthread -I"$src" "$pair" $(pkg-config --cflags --libs gmp) -o "$tmp/$(basename "$pair" .cpp)"
done
c++ -O3 -std=c++17 "$src/fast_suffix.cpp" $(pkg-config --cflags --libs gmp) -o "$tmp/ghost"
python3 -B k8/verify.py shallow "$tmp/hit" "$rows" "$tmp/first"
python3 -B k8/verify.py prefixes "$tmp/first" 11 | "$tmp/machine" > "$tmp/base"
python3 -B k8/verify.py second "$tmp/hit" "$tmp/first" "$tmp/base" "$rows" "$tmp/second"
python3 -B k8/verify.py prefixes "$tmp/second" 13 | "$tmp/high" > "$tmp/long"
python3 -B k8/verify.py final "$tmp/hit" "$tmp/first" "$tmp/second" "$tmp/base" "$tmp/long" "$tmp/answers"
python3 -B k8/assemble.py "$rows" "$tmp/answers" "$tmp/table" | diff -u k8/build.txt -
cmp k8/table.json "$tmp/table"
python3 -B k8/controls.py "$tmp/ghost" "$tmp/hit" "$tmp/answers" | diff -u k8/controls.txt -
python3 -B k8/rotate.py | diff -u k8/rotate.txt -
