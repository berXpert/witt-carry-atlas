#!/usr/bin/env bash
set -euo pipefail
here=$(cd "$(dirname "$0")" && pwd)
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
c++ -O3 -std=c++17 "$here/../../../contact38/ghost.cpp" $(pkg-config --cflags --libs gmp) -o "$tmp/ghost"
python3 -B "$here/quotient.py" "$tmp/ghost" | diff -u "$here/expected.txt" -
