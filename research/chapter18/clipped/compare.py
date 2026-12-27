"""Compare measurements by their induced partitions on incoming edges to 397."""
from collections import defaultdict, deque
from pathlib import Path
from runpy import run_path
from itertools import combinations, permutations

api=run_path(str(Path(__file__).resolve().parents[1]/"paths/scan.py"))
audit=api["audit"]


def readings():
    graph, parents, _ = audit["load"]()
    live = {397}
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
            if j==397:
                z,o,_=m.step(child)
                g,e=m.lift(z[0]),m.lift(o[0])
                assert (g[108]-m.lift(child[0])[108])%3==1
                J,c=api["test"](g,e)
                yield w+str(b), dict(short=(bytes(g[54:73]),bytes(e[108:133])),
                                   long=(bytes(g[54:79]),bytes(e[108:127])),
                                   signed=(J,c),order=J,last=b)
            key=(j,tuple(map(bytes,child)))
            if key not in seen:
                seen.add(key)
                queue.append((j,child,w+str(b)))
    print("states",len(seen))


if not __debug__:
    raise RuntimeError("Enable assertions")
rows=list(readings())
labels=list(rows[0][1])
print("incoming",len(rows))
for k in labels:
    print(k,len({r[k] for _,r in rows}))
for a,b in permutations(labels,2):
    table=defaultdict(dict)
    for w,r in rows:
        table[r[a]].setdefault(r[b],w)
    bad=[v for v in table.values() if len(v)>1]
    print(a,b,len(bad),*(list(bad[0].values())[:2] if bad else []))

# Find minimum fixed sets of individual readings within the second window.
def entries(r):
    g,e=r["long"]
    return {**{"g"+str(54+i):x for i,x in enumerate(g)},
            **{"E"+str(108+i):x for i,x in enumerate(e)}}

assert len({(r["long"],r["short"],r["signed"],r["last"]) for _,r in rows})==14
unique={r["long"]:r for _,r in rows}
for g,e in unique:
    assert {54+i for i,x in enumerate(g) if x} <= {54,72,78}
    assert [108+i for i,x in enumerate(e) if x] == [126]
for goal in ("last","signed","both","long"):
    pairs=[(entries(r),(r["last"],r["signed"]) if goal=="both" else r[goal])
           for r in unique.values()]
    keys=[k for k in pairs[0][0] if len({x[k] for x,_ in pairs})>1]
    for size in range(len(keys)+1):
        good=[]
        for subset in combinations(keys,size):
            table={}
            for x,y in pairs:
                if table.setdefault(tuple(x[k] for k in subset),y)!=y:
                    break
            else:
                good.append(subset)
        if good:
            print(goal,"minimum",size,"choices",len(good),"example",*good[0])
            break

print("g54 g72 g78 E126 last J c representative")
reader=api["arc"]["ghost_reader"](132)
for key,r in sorted(unique.items()):
    w=next(w for w,v in rows if v["long"]==key)
    a,b=reader(w)
    e=[(y-x)%3 for y,x in zip(b,api["power"](a,2,3))]
    assert (bytes(a[54:79]),bytes(e[108:127]))==key
    assert (bytes(a[54:73]),bytes(e[108:133]))==r["short"]
    print(a[54],a[72],a[78],e[126],r["last"],*r["signed"],w)
