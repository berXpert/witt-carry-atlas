#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
ulimit -s 65520
python3 -B scan.py | diff -u expected.txt -
python3 -B large.py | diff -u large.txt -
tmp=$(mktemp -d)
trap 'rm -f "$tmp/ghost"; rmdir "$tmp"' EXIT
flags=(-O3 -std=c++17)
if command -v brew >/dev/null && prefix=$(brew --prefix gmp); then
    flags+=("-I$prefix/include" "-L$prefix/lib")
fi
"${CXX:-c++}" "${flags[@]}" ../../../exploration/fast_suffix.cpp -lgmp -o "$tmp/ghost"
python3 -B verify.py "$tmp/ghost"
