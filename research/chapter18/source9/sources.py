"""Reverse the clipped graph only where its labels suffice."""
from pathlib import Path
from collections import Counter
from itertools import product

if not __debug__:
    raise RuntimeError("Enable assertions")
root = Path(__file__).resolve().parents[3]
g = [tuple(map(int,row.split())) for row in
     (root/"ternary/pairs/pairs243.txt").read_text().splitlines()]
assert len(g)==1954
assert not any(r[0]==243 for r in g)
assert not any(r[1]==162 and g[r[2]][0]==162 for r in g)
target, = [i for i,r in enumerate(g) if r[:2]==(162,244)]
sources = {i for i,r in enumerate(g) if target in r[3:]}
assert all(g[i][1]==162 for i in sources)
assert not any(r[2] in sources for r in g)
keep = {i for i in sources if g[i][0]>=108}
assert all(g[i][3:]==(target,target) for i in keep)
print("incoming",target,sorted((i,g[i][0]) for i in sources))
print("retained",sorted(keep))
active = keep
for i in range(9):
    if i<8: print(i,len(active),sorted({g[j][:2] for j in active}))
    assert 0 not in active or i==8
    if i==8:
        break
    assert not any(r[2] in active for r in g)
    active = {j for j,r in enumerate(g) if active.intersection(r[3:])}
assert all(g[j][0]==1 for j in active)
assert all(r[0]==1 for r in g if g[r[2]][0]==1)
assert not any(g[j][0]==1 for r in g for j in r[3:])
assert g[0][0]==1
seen = set()
i=0
while i not in seen:
    seen.add(i)
    i=g[i][2]
assert active==seen
print("zero orbit closes at",i)

# A terminal suffix consists of eight units to keep, then one unit to
# 1095, one noncancelling unit, and either final unit.
def walk(i,w):
    for b in w:
        i = g[i][2+int(b)]
    return i

counts=Counter()
for w in product("12",repeat=8):
    targets={walk(i,w) for i in seen}
    assert targets <= keep or targets.isdisjoint(keep)
    if targets <= keep:
        p,={min(109,g[j][0]) for j in targets}
        counts[p]+=1
print("eight-unit suffix counts (109 means >108)",sorted(counts.items()))
print("ties",sum(n*(4 if p==108 else 8) for p,n in counts.items()))
