#!/usr/bin/env bash
# Run from the repository root. Preserve the ghost report on failure.
set -euo pipefail
r=research/chapter19/rr2
tmp=$(mktemp -d)
trap 'rm -f "$tmp/ghost" "$tmp/rows" "$tmp/report"; rmdir "$tmp"' EXIT
c++ -O3 -std=c++17 exploration/fast_suffix.cpp $(pkg-config --cflags --libs gmp) -o "$tmp/ghost"
python3 -B "$r/ghost/check.py" "$tmp/ghost" > "$tmp/rows" 2> "$tmp/report" || {
    cat "$tmp/report" >&2
    exit 1
}
diff -u "$r/ghost/rows.txt" "$tmp/rows"
diff -u "$r/ghost/expected.txt" "$tmp/report"
python3 -B "$r/degree/check.py" | diff -u "$r/degree/expected.txt" -
python3 -B "$r/moments.py" "$tmp/rows" | diff -u "$r/expected.txt" -
python3 -B "$r/planes.py" "$tmp/rows"
(cd lean && lean WittCarryAtlas/RR2.lean)
echo 'RR2 checks passed'
