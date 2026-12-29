"""Render archived entries for Lean. No rank or marginal calculations here."""
from ast import literal_eval
from pathlib import Path

source = Path(__file__).resolve().parent.parent / 'family24' / 'entries.txt'
panels = {23: [], 24: []}
for line in source.read_text().splitlines():
    panel, _, _, _, _, entries = literal_eval(line)
    if len(entries) != 6 or any(type(x) is not int or x not in range(3) for x in entries):
        raise ValueError(line)
    panels[panel].append('⟨' + ','.join(map(str, entries)) + '⟩')

print("""import Bounds
open Chapter14.Bounds Chapter14.Planes
set_option maxRecDepth 8192
set_option maxHeartbeats 10000000""")
for panel, rows in panels.items():
    print(f'def p{panel} : List Form := [')
    print(',\n'.join(rows) + ']')
for panel, n, u, v, b, upper in [(23,188,212,129,59,3408), (24,190,48,122,39,3658)]:
    print(f"""
theorem panel{panel} :
    p{panel}.length = {n} ∧ total u4 p{panel} = {u} ∧ total v4 p{panel} = {v} ∧
    total b15 p{panel} = {b} ∧ upper5 {n} {u} {v} {b} = {upper} ∧ {upper} < 20 * {n} := by decide
#print axioms panel{panel}""")
