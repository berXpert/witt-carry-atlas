#!/usr/bin/env bash
set -euo pipefail
r=research/chapter19/rr13
python3 -B "$r/construct.py" | diff -u "$r/rows.txt" -
python3 -B "$r/construct.py" --compare | diff -u "$r/expected.txt" -
echo "RR13 construction and RR12 triple comparison passed"
for part in bounds review; do
    python3 -B "$r/$part/check.py" | diff -u "$r/$part/expected.txt" -
    echo "RR13 $part passed"
done
python3 -B "$r/rank.py"
(cd lean && lean WittCarryAtlas/RR13.lean)
echo "RR13 Lean passed"
