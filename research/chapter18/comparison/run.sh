#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
tmp=$(mktemp -d)
trap 'rm -f "$tmp/ghost" "$tmp/result"; rmdir "$tmp"' EXIT
flags=(-O3 -std=c++17)
if command -v brew >/dev/null && prefix=$(brew --prefix gmp); then
    flags+=("-I$prefix/include" "-L$prefix/lib")
fi
"${CXX:-c++}" "${flags[@]}" ../../../exploration/fast_suffix.cpp -lgmp -o "$tmp/ghost"
python3 -B check.py "$tmp/ghost" "$@" > "$tmp/result"
diff -u expected.txt "$tmp/result"
python3 -B vertex.py "$tmp/ghost" > "$tmp/result"
diff -u vertex.txt "$tmp/result"
