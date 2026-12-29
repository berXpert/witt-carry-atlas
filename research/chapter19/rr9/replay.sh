#!/usr/bin/env bash
# Run from the repository root using the tracked RR8 observations.
set -euo pipefail
r=research/chapter19/rr9
for part in residual review; do
    python3 -B "$r/$part/check.py" | diff -u "$r/$part/expected.txt" -
    echo "RR9 $part passed"
done
for part in dimensions planes; do
    python3 -B "$r/$part.py" | diff -u "$r/$part.txt" -
    echo "RR9 $part passed"
done
(cd lean && lean WittCarryAtlas/RR9.lean)
echo 'RR9 Lean passed'
