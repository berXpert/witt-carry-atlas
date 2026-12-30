#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
if [[ ${1:--} == - ]]; then
    (cd ../../contact37 && python3 -B rows.py "$tmp/rows")
    rows="$tmp/rows"
else
    rows=$1
fi
sed '/std::cout.write/ {
r measure.inc
d
}' ../../contact38/parent.cpp > "$tmp/measure.cpp"
c++ -std=c++17 -O3 "$tmp/measure.cpp" -o "$tmp/measure"
"$tmp/measure" "$rows" > "$tmp/data"
python3 -B census.py "$tmp/data" "${@:2}" | diff -u census.txt -
