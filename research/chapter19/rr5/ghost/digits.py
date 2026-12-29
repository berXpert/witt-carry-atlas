"""Minimum extra fixed word positions, with supplied signs and slot prefixes."""
from itertools import combinations, product
from pathlib import Path

if not __debug__:
    raise RuntimeError("enable assertions")

rows = [line.split() for line in Path(__file__).with_name('rows.txt').read_text().splitlines()]
assert len(rows)==21760
silent = [r for r in rows if int(r[4])>=32805]
assert len(silent)==56


def conflicts(data,k,indices):
    heads = {}
    depth,trit = set(),set()
    for w,x,s,p,h,c in data:
        key = x,s,p[:2*k],tuple(w[i-1] for i in indices)
        a,b = heads.setdefault(key,(h,c))
        if a != h:
            depth.add(key)
        if b != c:
            trit.add(key)
    return len(depth),len(trit)


expected = {tuple(sorted((i,5,j))) for i,j in product((4,14),range(6,13))}
# A failed decoder on this subset fails on the whole domain.
for k in range(4):
    feasible = [set(),set()]
    for indices in combinations(range(1,16),k):
        for i,n in enumerate(conflicts(silent,7,indices)):
            if not n:
                feasible[i].add(indices)
    print(k,'digits, full slots on silent words: depth / trit',*map(len,feasible))
    assert feasible[0] == feasible[1] == (expected if k==3 else set())

for indices in sorted(expected):
    counts = [conflicts(rows,k,indices) for k in (2,3,4)]
    print(indices,'depth / trit conflicts with 2,3,4 pairs',*counts)
    assert min(counts[0])>0 and counts[1][1]>0 and counts[2]==(0,0)
    assert (counts[1][0]==0) == (6 in indices)
