#!/usr/bin/env bash
# From the repository root with the tracked RR8 and RR10 data.
set -euo pipefail
r=research/chapter19/rr11
for part in mixed review; do
    python3 -B "$r/$part/check.py" | diff -u "$r/$part/expected.txt" -
    echo "RR11 $part passed"
done
python3 -B "$r/construct.py" | diff -u "$r/rows.txt" -
python3 -B research/chapter19/rr10/review/check.py "$r/rows.txt" | diff -u "$r/certificate.txt" -
python3 -B "$r/verify.py" | diff -u "$r/expected.txt" -
echo 'RR11 basis, supports, separator and target pairings passed'
(cd lean && lean WittCarryAtlas/RR11.lean)
echo 'RR11 Lean passed'
