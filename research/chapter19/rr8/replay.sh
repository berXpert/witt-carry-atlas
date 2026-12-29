#!/usr/bin/env bash
# Run from the repository root.
set -euo pipefail
r=research/chapter19/rr8
tmp=$(mktemp -d)
trap 'rm -f "$tmp/ghost" "$tmp/rows" "$tmp/summary"; rmdir "$tmp"' EXIT
c++ -O3 -std=c++17 exploration/fast_suffix.cpp $(pkg-config --cflags --libs gmp) -o "$tmp/ghost"
python3 -B "$r/image/check.py" "$tmp/ghost" > "$tmp/rows" 2> "$tmp/summary" || {
    cat "$tmp/summary" >&2
    exit 1
}
diff -u "$r/image/expected.txt" "$tmp/summary"
diff -u "$r/image/rows.txt" "$tmp/rows"
echo 'RR8 full image and multiplicities passed'
python3 -B "$r/degrees/check.py" "$tmp/rows" | diff -u "$r/degrees/expected.txt" -
for part in planes filtration; do
    python3 -B "$r/$part.py" "$tmp/rows" | diff -u "$r/$part.txt" -
done
echo 'RR8 degrees, lower certificates, plane comparison and filtered ranks passed'
(cd lean && lean WittCarryAtlas/RR8.lean)
echo 'RR8 Lean passed'
