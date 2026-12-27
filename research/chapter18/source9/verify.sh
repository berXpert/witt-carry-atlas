#!/bin/bash
set -eu
dir=$(mktemp -d)
trap 'rm -f "$dir/verify"; rmdir "$dir"' EXIT
c++ -O3 -std=c++17 verify.cpp $(pkg-config --cflags --libs gmp) -o "$dir/verify"
for v in 12111111212220122011 12111121212220122011 21222212121110211022 21222222121110211022; do
    for end in 11 22; do "$dir/verify" "$end" "$v"; done
done
