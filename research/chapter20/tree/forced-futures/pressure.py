"""Compare finite forbidden sets. These are not upper covers of arithmetic failures."""
from pathlib import Path
from sys import argv
from collections import Counter
from math import log
from random import Random

def automaton(W):
    S = {w[:k] for w in W for k in range(len(w))}
    ids = {w:i for i,w in enumerate(sorted(S))}
    rows = []
    for w in ids:
        row = []
        for a in '012':
            x = w+a
            if x in W:
                continue
            while x not in ids:
                x = x[1:]
            row.append(ids[x])
        rows.append(row)
    return rows

def growth(rows):
    u = [1]*len(rows)
    scale = 10**14
    for _ in range(120):
        v = [sum(u[j] for j in row) for row in rows]
        assert min(v)>0
        u,v = v,u
    lo = min(x*scale//y for x,y in zip(u,v))
    hi = max(x*scale//y+1 for x,y in zip(u,v))
    assert hi-lo<=2
    return lo/scale,hi/scale,log(lo/scale,3)

def mask(w):
    return ''.join('0' if a=='0' else 's' for a in w)
def control(W):
    R = Random(35112)
    Z = set()
    for m,n in sorted(Counter(map(mask,W)).items()):
        for x in R.sample(range(2**(m.count('s')-1)),n//2):
            s = iter('1'+format(x,'0%db'%(m.count('s')-1)).translate(str.maketrans('01','12')))
            w = ''.join(next(s) if a=='s' else '0' for a in m)
            Z.update([w,w.translate(str.maketrans('12','21'))])
    assert Counter(map(mask,Z))==Counter(map(mask,W))
    return Z
for f in ['g19220','left62420','rem27220','rem18420','rem11221']:
    if not (Path(argv[1])/f).exists():continue
    W = set((Path(argv[1])/f).read_text().split())
    for name,T in [('original',W),('control',control(W))]:
        rows = automaton(T)
        print(f,name,len(T),len(rows),growth(rows))
for count,num in [(624,299999946),(112,299999990)]:
    den=10**8
    assert count*den**20 <= (3*den-num)*num**19
