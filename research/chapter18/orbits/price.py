"""Fixed coordinate costs on the canonical output of classify.py."""
from pathlib import Path
from functools import lru_cache

table=Path(__file__).with_name("expected.txt").read_text().split("representative\n")[1]
indices=[1134,1188,1206,1212,1214,*range(1215,1245)]
names="s g486 g648 g702 g720 g726 g728".split()+["E"+str(i) for i in indices]
rows=[]
for line in table.splitlines():
    fields=line.split()
    e={int(c.split("=")[0]):int(c.split("=")[1]) for c in fields[7].split(",") if c!="-"}
    a=tuple(map(int,fields[:7]))+tuple(e.get(j,0) for j in indices)
    m,b=map(int,fields[8:10])
    assert a[0]*(m-a[2])%3==b
    rows.append((a,m,b))


def bits(x):
    return bin(x).count("1")


def price(target):
    diff=set()
    for i,r in enumerate(rows):
        for t in rows[:i]:
            if target(r)!=target(t):
                diff.add(sum(1<<j for j,(a,b) in enumerate(zip(r[0],t[0])) if a!=b))
    cuts=[]
    for x in sorted(diff,key=lambda k:(bits(k),k)):
        assert x
        if all(x&c!=c for c in cuts):
            cuts.append(x)

    @lru_cache(None)
    def best(edges):
        if not edges:
            return ()
        x=edges[0]
        return min(((i,)+best(tuple(y for y in edges if not (y>>i)&1))
                    for i in range(len(names)) if (x>>i)&1),key=len)
    answer=best(tuple(cuts))
    print(len(answer),*(names[i] for i in sorted(answer)))
    best.cache_clear()


for label,fn in [("M",lambda r:r[1]),("digit",lambda r:r[2]),("both",lambda r:r[1:])]:
    print(label,end=" ")
    price(fn)
