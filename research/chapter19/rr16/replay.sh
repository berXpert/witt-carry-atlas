#!/usr/bin/env bash
set -euo pipefail
r=research/chapter19/rr16
for part in groups review; do
    python3 -B "$r/$part/check.py" | diff -u "$r/$part/expected.txt" -
    echo "RR16 $part passed"
done
{
    python3 -B "$r/selectors.py"
    python3 -B "$r/completions.py"
} | diff -u "$r/expected.txt" -
echo "RR16 group selectors and all 72 line configurations passed"
(cd lean && lean WittCarryAtlas/RR16.lean)
echo "RR16 Lean passed"
