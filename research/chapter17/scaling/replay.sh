#!/bin/sh
set -eu
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
export WITT17_DATA="$tmp/data"
python3 regenerate.py "$WITT17_DATA"
python3 verify.py
python3 barrier.py
"${CXX:-c++}" -O3 -std=c++17 width.cpp -o "$tmp/width"
"$tmp/width" < "$WITT17_DATA/12.tsv"
python3 five.py
python3 synthesize.py
