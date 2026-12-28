#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
src=../../../../exploration
c++ -O3 -std=c++17 -pthread -I"$src" machine.cpp $(pkg-config --cflags --libs gmp) -o "$tmp/machine"
c++ -O3 -std=c++17 "$src/fast_suffix.cpp" $(pkg-config --cflags --libs gmp) -o "$tmp/ghost"
c++ -O3 -std=c++17 read.cpp -o "$tmp/read"
python3 -B -c 'from evaluate import silent; print(*silent(17),sep="\n")' > "$tmp/words"
cut -c1-11 "$tmp/words" | LC_ALL=C sort -u | "$tmp/machine" | "$tmp/read" "$tmp/words" > "$tmp/probes"
python3 -B evaluate.py "$tmp/probes" | diff -u expected.txt -
python3 -B controls.py "$tmp/ghost" "$tmp/probes"
