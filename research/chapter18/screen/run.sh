#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
tmp=$(mktemp -d)
trap 'rm -f "$tmp/scan" "$tmp/ghost" "$tmp/result"; rmdir "$tmp"' EXIT
flags=(-O3 -std=c++17)
if command -v brew >/dev/null && prefix=$(brew --prefix gmp); then
    flags+=("-I$prefix/include" "-L$prefix/lib")
fi
"${CXX:-c++}" "${flags[@]}" scan.cpp -lgmp -o "$tmp/scan"
"${CXX:-c++}" "${flags[@]}" ../../../exploration/fast_suffix.cpp -lgmp -o "$tmp/ghost"
python3 -B check.py "$tmp/scan" "$tmp/ghost" > "$tmp/result"
diff -u expected.txt "$tmp/result"
cat "$tmp/result"
