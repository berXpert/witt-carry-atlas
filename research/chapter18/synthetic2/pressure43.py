"""Perron enclosures and the exact uniform-reading correction."""
from pathlib import Path
from math import log
exec(Path('language42.py').read_text().split('a=classify(map')[0])
size=lambda s:bin(s).count('1')
for i,(a,b) in enumerate(edges):
    if size(masks[i])==1:
        assert size(masks[a])==1 and size(masks[b]) in (0,3)
    elif size(masks[i])==3:
        assert size(masks[a])!=1 and size(masks[b])!=1

def mm(A,B):
    return [[sum(x*y for x,y in zip(r,c)) for c in zip(*B)] for r in A]
for t in range(3):
    J=[]
    for i in range(12):
        dest=[j//4 for j in rows[4*i]]
        assert all(dest.count(h)==(2 if h<4 else 1) for h in set(dest))
        J.append([(2**t if h<4 else 1)*int(h in dest) for h in range(12)])
    B=J
    for _ in range(10):B=mm(B,B)
    v=list(map(sum,B))
    u=[sum(a*b for a,b in zip(r,v)) for r in J]
    def interval(pairs):
        m=10**11
        lo=min(m*a//b for a,b in pairs)
        hi=max(-(-m*a//b) for a,b in pairs)
        assert hi-lo<=1
        return lo,hi
    rate=interval(list(zip(u,v)))
    weights=[[a*b for a,b in zip(r,c)] for r in B for c in zip(*B)]
    freq=interval([(sum(w[:4]),sum(w)) for w in weights])
    print(t,rate,freq,'log rate',round(log(rate[0]/10**11),9))
    if t==0:
        L0=log(rate[0]/10**11)
        v=[1]*12
        for line in Path('image41.txt').read_text().splitlines()[6:]:
            v=[sum(a*b for a,b in zip(c,v)) for c in zip(*J)]
            assert 4*sum(x+2 for x in v)==3*int(line.split()[2])
    elif t==1:
        L1=log(rate[0]/10**11)
        H=L1-log(2)*freq[0]/10**11
        print('word entropy',round(H,9),'deficit',round(L0-H,9))
    else:print('collision entropy',round(2*L1-log(rate[0]/10**11),9))
