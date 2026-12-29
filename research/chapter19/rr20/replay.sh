#!/usr/bin/env bash
set -euo pipefail
r=research/chapter19/rr20
python3 -B "$r/count.py" | diff -u "$r/incidence.tsv" -
echo "RR20 incidence table reproduced"
python3 -B "$r/compare.py" | diff -u "$r/law/expected.txt" -
echo "RR20 analytic law matches every observation"
python3 -B "$r/review/check.py" | diff -u "$r/review/expected.txt" -
echo "RR20 independent reconstruction passed"
(cd lean && lean WittCarryAtlas/RR20.lean)
echo "RR20 Lean passed"
