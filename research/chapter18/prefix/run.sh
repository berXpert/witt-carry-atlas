#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
ulimit -s 65520
tmp=$(mktemp -d)
trap 'rm -f "$tmp/ghost" "$tmp/result"; rmdir "$tmp"' EXIT
flags=(-O3 -std=c++17)
if command -v brew >/dev/null && prefix=$(brew --prefix gmp); then
    flags+=("-I$prefix/include" "-L$prefix/lib")
fi
"${CXX:-c++}" "${flags[@]}" ../../../exploration/fast_suffix.cpp -lgmp -o "$tmp/ghost"
python3 -B project.py > "$tmp/result"
diff -u projected.txt "$tmp/result"
python3 -B verify.py "$tmp/ghost"
for task in ties follow; do
    python3 -B "$task.py" "$tmp/ghost" > "$tmp/result"
    diff -u "$task.txt" "$tmp/result"
done
if [[ ${1:-} == --full ]]; then
    python3 -B check.py > "$tmp/result"
    diff -u full.txt "$tmp/result"
fi
