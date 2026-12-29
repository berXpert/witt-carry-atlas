#!/usr/bin/env bash
# Run from the repository root with the tracked RR8 table.
set -euo pipefail
r=research/chapter19/rr10
tmp=$(mktemp -d)
trap 'rm -f "$tmp/local" "$tmp/report" "$tmp/rows"; rmdir "$tmp"' EXIT
python3 -B "$r/local/check.py" > "$tmp/local" 2> "$tmp/report" || {
    cat "$tmp/report" >&2
    exit 1
}
diff -u "$r/local/rows.txt" "$tmp/local"
diff -u "$r/local/expected.txt" "$tmp/report"
cat "$tmp/local" > "$tmp/rows"
python3 -B "$r/construct.py" >> "$tmp/rows"
diff -u "$r/rows.txt" "$tmp/rows"
echo 'RR10 all 415 rows regenerated'
python3 -B "$r/review/check.py" "$tmp/rows" | diff -u "$r/review/expected.txt" -
python3 -B "$r/test_reading.py" | diff -u "$r/reading.txt" -
echo 'RR10 membership, moments, independence and reading checks passed'
(cd lean && lean WittCarryAtlas/RR10.lean)
echo 'RR10 Lean passed'
