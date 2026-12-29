#!/usr/bin/env bash
# Run from the repository root. Default to all 8,192 integer ghosts.
set -euo pipefail
r=research/chapter19/rr4
tmp=$(mktemp -d)
trap 'rm -f "$tmp/ghost" "$tmp/rows" "$tmp/report"; rmdir "$tmp"' EXIT
c++ -O3 -std=c++17 exploration/fast_suffix.cpp $(pkg-config --cflags --libs gmp) -o "$tmp/ghost"
python3 -B "$r/ghost/check.py" "$tmp/ghost" "$@" > "$tmp/rows" 2> "$tmp/report" || {
    cat "$tmp/report" >&2
    exit 1
}
diff -u "$r/ghost/rows.txt" "$tmp/rows"
diff -u "$r/ghost/expected.txt" "$tmp/report"
python3 -B "$r/readings.py" "$tmp/rows" | diff -u "$r/expected.txt" -
python3 -B "$r/silence.py" "$tmp/rows" | diff -u "$r/silence.txt" -
python3 -B "$r/planes/budget.py" | diff -u "$r/planes/budget.txt" -
python3 -B "$r/planes/check.py" | diff -u "$r/planes/expected.txt" -
(cd lean && lean WittCarryAtlas/RR4.lean)
echo "RR4 checks passed $*"
