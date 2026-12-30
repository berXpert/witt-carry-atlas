#!/usr/bin/env bash
# The correction from this review now lives in the search source.
set -euo pipefail
R=$(cd "$(dirname "$0")" && pwd)
T=$(mktemp -d)
trap 'rm -rf "$T"' EXIT
python3 -B "$R/hexagon.py" --rows > "$T/rows"
cp "$R/../../chapter16/origin/exclude.cpp" "$T/exclude.cpp"
grep -Fq 'N=(13502+63)/64' "$T/exclude.cpp"
grep -Fq 'assert(j*64+__builtin_ctzll(v)<n)' "$T/exclude.cpp"
c++ -std=c++17 -O3 "$T/exclude.cpp" -o "$T/exclude"
"$T/exclude" < "$T/rows" | grep -Fx 'four-degree flag separators 0'
