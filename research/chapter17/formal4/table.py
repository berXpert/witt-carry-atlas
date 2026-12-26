"""Compare the Lean constants with the checked-in holdout manifest."""
import ast
from pathlib import Path
import sys

source = Path(sys.argv[1] if len(sys.argv) > 1 else "lean/WittCarryAtlas/Checksum17.lean")
lean = source.read_text()


def literal(name):
    return ast.literal_eval(lean.split("def " + name + " :", 1)[1].split(":=", 1)[1].split("\n\n", 1)[0].strip())


rows = Path("research/chapter17/holdout/pairs.txt").read_text().splitlines()
pairs = set()
supports = set()
for row in rows:
    x, y, columns = row.split()
    assert len(x) == len(y) == 18 and x < y and x[:13] == y[:13] and x[13] != y[13]
    pairs.add((x, y))
    supports.add(tuple(map(int, columns.split(","))))
assert len(rows) == len(pairs) == 27
assert list(map(list, sorted(supports))) == literal("supports")
assert sorted(set().union(*supports)) == literal("active")
print("27 distinct pairs, exact LCP 13 (raw words), support and active lists match Lean")
