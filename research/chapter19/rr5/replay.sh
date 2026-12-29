#!/usr/bin/env bash
# From the repository root. The full integer tree and Lean run concurrently.
set -euo pipefail
r=research/chapter19/rr5
tmp=$(mktemp -d)
trap 'rm -f "$tmp/ghost" "$tmp/tree" "$tmp/rows" "$tmp/report"; rmdir "$tmp"' EXIT
c++ -O3 -std=c++17 exploration/fast_suffix.cpp $(pkg-config --cflags --libs gmp) -o "$tmp/ghost"
c++ -O3 -std=c++17 "$r/tree.cpp" $(pkg-config --cflags --libs gmp) -o "$tmp/tree"
python3 -B "$r/trit/check.py" "$tmp/ghost" | diff -u "$r/trit/expected.txt" -
python3 -B "$r/ghost/check.py" "$tmp/ghost" > "$tmp/rows" 2> "$tmp/report" || {
    cat "$tmp/report" >&2
    exit 1
}
diff -u "$r/ghost/rows.txt" "$tmp/rows"
diff -u "$r/ghost/expected.txt" "$tmp/report"
python3 -B "$r/ghost/digits.py" | diff -u "$r/ghost/digits.txt" -
python3 -B "$r/extra.py" "$tmp/ghost" "$tmp/rows" | diff -u "$r/extra.txt" -
echo 'Trit, sparse, silent and extra reading checks passed'
python3 -B "$r/budget.py" | diff -u "$r/budget.txt" -
python3 -B "$r/planes.py" "$tmp/rows" | diff -u "$r/planes.txt" -
echo 'Plane and cubic checks passed'
(cd lean && lean WittCarryAtlas/RR5.lean) &
proof=$!
status=0
python3 -B "$r/all_words.py" "$tmp/tree" "$tmp/rows" | diff -u "$r/all_words.txt" - || status=1
wait "$proof" || status=1
if ((status)); then exit 1; fi
echo 'Full integer census and Lean checks passed'
