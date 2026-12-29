#!/usr/bin/env bash
set -euo pipefail
r=research/chapter19/rr19
python3 -B "$r/cells/check.py" | diff -u "$r/cells/expected.txt" -
{ python3 -B "$r/count.py"; python3 -B "$r/placements.py"; } | diff -u "$r/expected.txt" -
echo "RR19 cell layouts, counts and placements passed"
(cd lean && lean WittCarryAtlas/RR19.lean)
echo "RR19 Lean passed"
python3 -B "$r/construct.py" | python3 -B "$r/review/check.py" /dev/stdin | diff -u "$r/review/expected.txt" -
echo "RR19 independent audit of all 118098 grid line sets passed"
