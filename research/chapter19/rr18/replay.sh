#!/usr/bin/env bash
set -euo pipefail
r=research/chapter19/rr18
python3 -B "$r/bounds/check.py" | diff -u "$r/bounds/expected.txt" -
python3 -B "$r/classify.py" | diff -u "$r/expected.txt" -
echo "RR18 projection and omission enumeration passed"
python3 -B "$r/construct.py" | python3 -B "$r/review/check.py" /dev/stdin | diff -u "$r/review/expected.txt" -
tail -1 "$r/expected.txt" | diff -u <(tail -1 "$r/review/expected.txt") -
echo "RR18 full witness audit and omission key agreement passed"
(cd lean && lean WittCarryAtlas/RR18.lean)
echo "RR18 Lean passed"
