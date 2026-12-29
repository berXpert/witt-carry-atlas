#!/usr/bin/env bash
set -euo pipefail
r=research/chapter19/rr17
tmp=$(mktemp -d)
trap 'rm -f "$tmp/rows" "$tmp/audit" && rmdir "$tmp"' EXIT
python3 -B "$r/classify.py" | diff -u "$r/selections.txt" -
python3 -B "$r/lines/check.py" | diff -u "$r/lines/expected.txt" -
echo "RR17 direct and projected moment counts passed"
python3 -B "$r/construct.py" > "$tmp/rows"
python3 -B "$r/review/check.py" "$tmp/rows" | tee "$tmp/audit" | diff -u "$r/review/expected.txt" -
tail -1 "$tmp/audit" | diff -u <(tail -1 "$r/selections.txt") -
echo "RR17 independent audit and agreement of all 1944 labels passed"
(cd lean && lean WittCarryAtlas/RR17.lean)
echo "RR17 Lean passed"
