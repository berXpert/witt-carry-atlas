"""Check the finite hypothesis against the Cycle 2 family census."""
from pathlib import Path
import sys

rows = Path(sys.argv[1]).read_text().splitlines()
pairs = {tuple(row.split()[:2]) for row in rows}
endpoints = {w for pair in pairs for w in pair}
assert len(pairs) == len(rows) == 108 and len(endpoints) == 140
table = {
    '1202122112': (0,0,0),
    '1202112211': (1,0,0),
    '1202221212': (0,1,1),
    '1202221111': (0,0,1),
}
for p, expected in table.items():
    found = tuple(int(p+s in endpoints) for s in ('2212','2121','2122'))
    assert found == expected
    print(p, *found)
