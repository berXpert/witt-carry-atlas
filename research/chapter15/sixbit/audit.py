from math import comb
from pathlib import Path
lines=Path("certificate.txt").read_text().splitlines()
from collections import Counter
hits=Counter(tuple(map(int,l.split()[1:])) for l in lines if l.startswith("WITNESS"))
assert sorted(hits)==[tuple(map(int,l.split())) for l in open("solutions.txt")]
assert len(hits)==21<120-8
M=[list(map(int,r.strip())) for r in open("matrix.txt")]
for A in hits:
    assert len(set(A))==len(A)==9
    for d in A:
        assert len({tuple(r[i] for i in A if i!=d) for r in M})==64
rows=[list(map(int,l.split())) for l in lines if not l.startswith("WITNESS")]
assert len(rows)==112
for i,(a,n,p,t,w) in enumerate(rows,1):
    assert i==a and n==comb(117-i,5) and w==sum(v for A,v in hits.items() if A[0]==i)
print('prefixes, partial checks, full checks, witnesses',*map(sum,list(zip(*rows))[1:]))
assert sum(r[1] for r in rows)==comb(117,6)
R=Path('windows.txt').read_text().splitlines()
assert len(R)==247*64
R=["".join(str(int(x!=y)) for x,y in zip(r,R[i-i%64])) for i,r in enumerate(R)]
assert R[(120-7)*64:(126-7)*64]==R[(248-7)*64:]
verified=set()
for line in open('schedule.txt'):
    n,*S=map(int,line.split())
    assert n not in verified and 7<=n<=253 and len(set(S))==len(S)==9 and 0<=min(S)<=max(S)<120
    M=R[(n-7)*64:(n-6)*64]
    for d in S:
        assert len({tuple(r[i] for i in S if i!=d) for r in M})==64
    verified.add(n)
print('no schedule supplied',sorted(set(range(7,254))-verified))
print('periodic keys certified',len([n for n in verified if n>=126]))
assert set(range(7,254))-verified=={11}
