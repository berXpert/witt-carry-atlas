#!/bin/sh
set -eu
cd "$(dirname "$0")"
tmp=$(mktemp -d)
trap 'rm -f "$tmp/jets" "$tmp/rows" "$tmp/jobs"; rmdir "$tmp"' EXIT
gmp=${GMP_PREFIX:-/opt/homebrew/opt/gmp}
c++ -std=c++17 -O3 -I"$gmp/include" -L"$gmp/lib" jets.cpp -lgmp -o "$tmp/jets"
python3 -c 'for k in range(1,10):
    for h in range(1,k+1): print(k,h)' > "$tmp/jobs"
xargs -n 2 -P "${JOBS:-3}" "$tmp/jets" < "$tmp/jobs" > "$tmp/rows"
sort -k1,1n -k2,2n "$tmp/rows" | python3 check.py
