"""Translate the restored leading block and three GP rows into Lean data."""
from ast import literal_eval
from pathlib import Path
import sys

lines = Path(sys.argv[1]).read_text().splitlines()
z, = [literal_eval(r.split("leading radical ")[1]) for r in lines if r.startswith("leading radical ")]
trials = [literal_eval(r.split("pairing ")[1]) for r in lines if r.startswith("p, root, adjusted row, pairing ")]
rows = [literal_eval("["+r+"]") for r in lines[-1].split("leading block [")[1][:-1].split("; ")]
if len(rows) != 19 or [t[:2] for t in trials] != [[195997,63473],[226871,18857],[228049,83127]]:
    raise ValueError("Unexpected block or candidate order")


def validate(v):
    if len(v) != 19 or set(v) - {0, 1, 2}:
        raise ValueError("Expected 19 trits")


def vector(name, entries):
    validate(entries)
    print(f"def {name} : Vec")
    for i, x in enumerate(entries):
        print(f"  | {i if i < 18 else '_'} => {x}")
    print()


print("import Std\n\nnamespace Chapter14.FinalRow\n")
print("abbrev F := Fin 3\nabbrev Vec := Fin 19 → F\n")
vector("z", z)
for name, (_, _, entries, _) in zip(["original", "miss", "hit"], trials):
    vector(name, entries)
print("def lead (x : Vec) : Vec")
for i, row in enumerate(rows):
    validate(row)
    expr = "0" + "".join((" + " if x == 1 else " - ") + f"x {j}"
                        for j, x in enumerate(row) if x)
    print(f"  | {i if i < 18 else '_'} => {expr}")
print("\nend Chapter14.FinalRow")
