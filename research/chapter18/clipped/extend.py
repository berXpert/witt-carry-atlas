"""Test the four readings on all incoming edges at orders (54,108)."""
from collections import defaultdict, deque
from pathlib import Path
from runpy import run_path
from itertools import combinations, permutations

api=run_path(str(Path(__file__).resolve().parents[1]/"paths/scan.py"))
audit=api["audit"]


def readings():
    graph, parents, _ = audit["load"]()
    targets = {i for i,r in enumerate(graph) if r[:2]==(54,108)}
    live = set(targets)
    stack = list(live)
    for i in stack:
        stack.extend(parents[i]-live)
        live.update(parents[i])
    m=audit["native_machine"]()(134)
    seen={(0,tuple(map(bytes,m.root)))}
    queue=deque([(0,m.root,"")])
    while queue:
        i,rows,w=queue.popleft()
        kids=m.step(rows)
        assert m.labels(rows,kids)==tuple(min(x,135) for x in graph[i][:2])
        for b,j in enumerate(graph[i][2:]):
            if j not in live:
                continue
            child=kids[b]
            if j in targets:
                children=m.step(child)
                z=m.lift(children[0][0])
                t=(z[108]-m.lift(child[0])[108])%3
                assert t in (1,2)
                g=[t*x%3 for x in z]
                e=[t*x%3 for x in m.lift(children[t][0])]
                J,c=api["test"](g,e)
                yield w+str(b),j,t,g,e,J,c,b
            key=(j,tuple(map(bytes,child)))
            if key not in seen:
                seen.add(key)
                queue.append((j,child,w+str(b)))
    print("states",len(seen))


if not __debug__:
    raise RuntimeError("Enable assertions")
rows=list(readings())
print("incoming",len(rows))
for with_trigger in (False,True):
    keys=defaultdict(list)
    for w,j,t,g,e,J,c,b in rows:
        keys[(t if with_trigger else 0,g[54],g[72],g[78],e[126])].append((w,j,t,J,c,b))
    print("trigger",with_trigger,"classes",len(keys))
    for name,idx in (("vertex",[1]),("J",[3]),("signed",[3,4]),("last",[5])):
        fail=[]
        for v in keys.values():
            table={}
            for r in v:
                table.setdefault(tuple(r[i] for i in idx),r)
            if len(table)>1:
                fail.append(list(table.values())[:2])
        print(name,len(fail),fail[:1])
print("g support",sorted({i for _,_,_,g,_,_,_,_ in rows for i in range(79) if g[i]}))
print("E support",sorted({i for _,_,_,_,e,_,_,_ in rows for i in range(127) if e[i]}))
print("trigger g54 g72 g78 E126 J c last vertices")
for k,v in sorted(keys.items()):
    assert len({r[3:] for r in v})==1
    print(*k,*v[0][3:],*sorted({r[1] for r in v}))
