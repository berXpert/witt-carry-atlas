#!/usr/bin/env bash
# Run from the repository root.
set -euo pipefail
r=research/chapter19/rr12
python3 -B "$r/construct.py" | diff -u "$r/rows.txt" -
for part in bounds review; do
    python3 -B "$r/$part/check.py" | diff -u "$r/$part/expected.txt" -
    echo "RR12 $part passed"
done
python3 -B "$r/review/residual.py"
python3 -B - "$r" <<'PY'
from pathlib import Path
import sys

def costs(path):
    rows = [line.split() for line in path.read_text().splitlines()]
    records = [row for row in rows if row and row[0].isdigit() and len(row[0])==3]
    assert len(records)==13
    return {row[0]:int(row[-1]) for row in records}

root = Path(sys.argv[1])
lower, upper = (costs(root/name/'expected.txt') for name in ('bounds','review'))
assert len(lower)==13 and lower==upper
print("All thirteen upper and lower bounds agree")
PY
(cd lean && lean WittCarryAtlas/RR12.lean)
echo "RR12 Lean passed"
