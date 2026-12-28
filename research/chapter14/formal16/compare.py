"""Verify Lean input against the independently replayed GP transcript."""
from pathlib import Path
import re

root = Path(__file__).resolve().parent
lines = (root.parent / 'rank15/replay.txt').read_text().splitlines()
rect, = [line for line in lines if line.startswith('observed ')]
matrix = [tuple(map(int, row.split(', '))) for row in rect[10:-1].split('; ')]
source = (root / 'Kernel.lean').read_text().split('def raw :')[1].split('\n\n')[0]
entries = re.findall(r'^  \| (\d) => \(([012],[012],[012],[012])\)$', source, re.M)
rows = [tuple(map(int, row.split(','))) for _, row in entries]
if [int(i) for i, _ in entries] != list(range(8)) or matrix != [(0,0,0,0)] * 4 + rows:
    raise ValueError("GP rectangle and Lean input differ")
print("Checked four zero rows and eight Lean input rows.")
