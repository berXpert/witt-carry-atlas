#!/usr/bin/env bash
set -euo pipefail
r=research/chapter19/rr14
python3 -B "$r/construct.py" | diff -u "$r/rows.txt" -
python3 -B "$r/classify.py" | diff -u "$r/allocations.txt" -
echo "RR14 witnesses and all 31 decisions passed"
python3 -B "$r/review/check.py" | diff -u "$r/review/expected.txt" -
echo "RR14 independent audit passed"
(cd lean && lean WittCarryAtlas/RR14.lean)
echo "RR14 Lean passed"
