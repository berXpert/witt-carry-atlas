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
c++ -std=c++17 -O3 -I"$tmp" k7/hit.cpp -o "$tmp/hit"
c++ -std=c++17 -O3 -pthread -I"$src" ../duality/orbit7/machine.cpp $(pkg-config --cflags --libs gmp) -o "$tmp/machine"
python3 -B k7/check.py shallow "$rows" "$tmp/hit" "$tmp/low"
python3 -B k7/check.py prefixes "$tmp/low" | "$tmp/machine" > "$tmp/high"
python3 -B k7/check.py deep "$tmp/low" "$tmp/hit" "$tmp/high" "$tmp/answers"
python3 -B k7/build.py "$rows" "$tmp/answers" "$tmp" | diff -u k7/build.txt -
cmp k7/table.json "$tmp/table.json"
python3 -B k7/controls.py "$rows" "$tmp/answers"
c++ -std=c++17 -O3 k7/support.cpp -o "$tmp/support"
"$tmp/support" 3648 9 < "$tmp/3648" > "$tmp/log"
"$tmp/support" 4747 11 < "$tmp/4747" >> "$tmp/log"
diff -u k7/support.txt "$tmp/log"
python3 -B k7/steer.py | diff -u k7/steer.txt -
