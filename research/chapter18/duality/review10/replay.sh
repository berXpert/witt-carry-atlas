#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
if [ "$#" -eq 0 ]; then
  tmp=$(mktemp -d)
  src=../../../../exploration
  c++ -std=c++17 -O3 -pthread -I"$src" ../orbit6/rows.cpp $(pkg-config --cflags --libs gmp) -o "$tmp/rows"
  "$tmp/rows" > "$tmp/data"
  data="$tmp/data"
else
  data="$1"
fi
python3 -B verify.py "$data" | diff -u expected.txt -
echo 'D10 response cuts verified'
