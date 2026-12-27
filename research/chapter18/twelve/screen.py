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
ties = {i for i in units if graph[i][:2]==(96,192)
        and any(graph[j][0]==244 for j in graph[i][3:])}
parents = {i for i,r in enumerate(graph) if ties.intersection(r[3:])}
print("exceptional parents", *sorted(parents))
assert all(graph[i][:2]==(64,96) or i==917 for i in parents)
assert graph[917][:2]==(48,144) and 917 not in units
sources = {r[:2] for r in graph if r[2]==917}
print("zero source second orders", *sorted(e for d,e in sources))
assert all(d==48 and e>=96 for d,e in sources)
assert all(graph[graph[917][a+2]][b+2] in
           {i for i,row in enumerate(graph) if (row[0]==244)==(a==b)}
           for a in (1,2) for b in (1,2))
