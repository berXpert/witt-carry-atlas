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
python3 -B k9/certificate.py "$rows" "$tmp/table" | diff -u k9/certificate.txt -
cmp "$tmp/table" k9/table.json
c++ -O3 -std=c++17 k9/silent.cpp -o "$tmp/silent"
"$tmp/silent" > "$tmp/strings"
sed '/^int main/,$d' k6/stops.cpp > "$tmp/pair.hpp"
sed 's/direct?8:deep?10:12/direct?10:deep?12:14/;s/m==59049/m==177147/' k8/hit.cpp > "$tmp/hit.cpp"
c++ -O3 -std=c++17 "$tmp/hit.cpp" -o "$tmp/hit"
c++ -O3 -std=c++17 -pthread -I"$src" ../duality/orbit7/machine.cpp $(pkg-config --cflags --libs gmp) -o "$tmp/machine"
c++ -O3 -std=c++17 "$src/fast_suffix.cpp" $(pkg-config --cflags --libs gmp) -o "$tmp/ghost"
grep -E '^(1211111121222|1211112121222|2122221212111|2122222212111)' "$tmp/strings" |
    cut -c1-11 | LC_ALL=C sort -u | "$tmp/machine" > "$tmp/data"
python3 -B k9/parents.py "$tmp/strings" "$tmp/data" "$tmp/hit" "$tmp/ghost" | diff -u k9/parents.txt -
python3 -B k9/rotation.py | diff -u k9/rotation.txt -
echo "K9 verified"
