"""Compare the twelve indexed Lean rows and the observed zero block to GP."""
import re
from pathlib import Path

root = Path(__file__).resolve().parent
lines = (root.parent / 'rank17/replay.txt').read_text().splitlines()
rect, = [line for line in lines if line.startswith('observed ')]
matrix = [tuple(map(int, row.split(', '))) for row in rect[10:-1].split('; ')]
source = (root / 'Repeated.lean').read_text().split('def raw :')[1].split('\n\n')[0]
entries = re.findall(r'^  \| (\d+) => \(([012,]+)\)$', source, re.M)
rows = [tuple(map(int, row.split(','))) for _, row in entries]
if [int(i) for i, _ in entries] != list(range(12)) or matrix != [(0,)*8]*8 + rows:
    raise ValueError("GP rectangle and Lean input differ")
print("Matched eight zero rows and twelve indexed Lean rows.")
