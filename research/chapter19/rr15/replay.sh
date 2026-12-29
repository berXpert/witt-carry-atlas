#!/usr/bin/env bash
set -euo pipefail
r=research/chapter19/rr15
python3 -B "$r/direction.py" | diff -u "$r/expected.txt" -
echo "RR15 quadratic identity and grid closure passed"
python3 -B "$r/review/check.py" | diff -u "$r/review/expected.txt" -
echo "RR15 independent audit of all three allocations passed"
(cd lean && lean WittCarryAtlas/RR15.lean)
echo "RR15 Lean passed"
