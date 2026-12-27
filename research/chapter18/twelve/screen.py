"""Check projected parents using the archived graph."""
from pathlib import Path
from runpy import run_path

HERE = Path(__file__).resolve().parent
table = run_path(str(HERE.parent / "depth/check.py"))["TABLE"]
graph = [tuple(map(int,l.split())) for l in table.read_text().splitlines()]
assert len(graph)==1954
pairs = {r[:2] for r in graph}
assert {(72,84),(84,144)}.isdisjoint(pairs)
print("strict parents absent")
zero = sorted({d for d,e,j,_,_ in graph if e==96 and graph[j][0]==96})
print("unit via zero", *zero)
assert min(zero)>96 and max(zero)<128
units = {j for _,_,_,a,b in graph for j in (a,b)}
high = sorted({graph[i][1] for i in units if graph[i][0]==96 and graph[i][1]>=224})
tie = sorted({graph[j][0] for i in units if graph[i][:2]==(96,192)
              for j in graph[i][3:] if graph[j][0]>=224})
print("unit via high", *high)
print("unit via tie", *tie)
