#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
if [[ $# == 0 ]]; then
    src=../../../exploration
    c++ -std=c++17 -O3 -pthread -I"$src" ../../chapter18/duality/orbit6/rows.cpp \
        $(pkg-config --cflags --libs gmp) -o "$tmp/parents"
    "$tmp/parents" > "$tmp/data"
    set -- "$tmp/data"
fi
python3 -B states.py > "$tmp/out"
python3 -B balance.py "$1" >> "$tmp/out"
python3 -B returns.py >> "$tmp/out"
diff -u expected.txt "$tmp/out"
echo 'Chapter 18 review verified'
