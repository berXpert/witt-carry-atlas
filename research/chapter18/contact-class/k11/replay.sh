#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")/.."
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
rows=${1:-$tmp/rows}
if [[ $# == 0 ]]; then
    python3 -B k6/rows.py "$rows" | diff -u k6/rows.txt -
fi
sed '/^int main/,$d' k6/stops.cpp > "$tmp/pair.hpp"
c++ -O3 -std=c++17 -pthread -I"$tmp" k11/tail.cpp -o "$tmp/tail"
python3 -B k11/precision.py "$rows" "$tmp/cases" > "$tmp/results"
"$tmp/tail" "$rows" < "$tmp/cases" >> "$tmp/results"
python3 -B k11/assemble.py "$rows" "$tmp/keys" >> "$tmp/results"
cmp "$tmp/keys" k11/keys.json
python3 -B k11/transport.py "$rows" >> "$tmp/results"
python3 -B k11/mixed.py >> "$tmp/results"
python3 -B k11/primitive.py "$rows" >> "$tmp/results"
diff -u k11/results.txt "$tmp/results"
echo 'K11 verified'
