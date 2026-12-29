"""Retrospective consistency check of the RR21–25 forecasts, not a new prediction."""
from itertools import accumulate
from pathlib import Path

if not __debug__:
    raise SystemExit('enable assertions')
root = Path(__file__).resolve().parents[1]


def mul(p,q):
    r = [0]*(len(p)+len(q)-1)
    for i,a in enumerate(p):
        for j,b in enumerate(q):
            r[i+j] += a*b
    return r


def add(p,q):
    r = [0]*max(len(p),len(q))
    for v in (p,q):
        for j,a in enumerate(v):
            r[j] += a
    return r


B = [1,1,1]
D = {24:[1,4,4,1],27:[1,5,9,8,4,1]}
D[30] = D[33] = D[27]
Q = mul([1,1],mul(B,B))
D[36] = D[39] = D[42] = add(D[33],mul([0,1,1],Q))
D[45] = D[48] = add(D[42],mul([0,1,1],mul(B,Q)))
D[51] = add(D[48],[0,1,1])
D[54] = mul(B,D[51])

seen = {c:[] for c in D}
for cycle in range(21,26):
    cut = 30 if cycle==22 else None
    for line in (root/f'rr{cycle}/forecast.txt').read_text().splitlines():
        if line.startswith('cut '):
            cut = int(line.split()[1])
        if not line[:1].isdigit():
            continue
        d,g,r,a,b = map(int,line.split()[:5])
        joint,defect = (b,a) if cycle==21 else (a,b)
        assert d==len(seen[cut])
        grid = [1,2,1]
        for _ in range(cut//3-1):
            grid = mul(grid,B)
        assert g==list(accumulate(grid))[d]
        assert defect==(D[cut][d] if d<len(D[cut]) else 0)
        assert g+r-defect==joint
        seen[cut].append((g,r,defect,joint))

print('cut rows cubic-grid residual defect joint')
for c,rows in sorted(seen.items()):
    assert len(rows)>len(D[c])
    print(c,len(rows),*rows[3])
print('total forecast rows',sum(map(len,seen.values())))
