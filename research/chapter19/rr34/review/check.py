"""RR34. Predict chart incidences and certify actual vanishing before syzygies."""
from collections import Counter
from itertools import product
from pathlib import Path
import sys

if not __debug__ or len(sys.argv)!=2:
    raise SystemExit('usage: python3 -B check.py directory-of-cuts')
cuts = Path(sys.argv[1])
root = Path(__file__).resolve().parents[2]
signs = (1,2)
trits = range(3)


def site(x,s,w,J,K,v,r,h):
    # J and K here are unnormalized U18,U36. r=V27 and h=U45.
    y = x if w and s!=x else 0
    U = [x,0,x,0,x,-s*x*w,0,0,-y,0,0,J,0,0,v,0,0,K,0,0,h]
    V = [s,-x,0,x,s,w,0,0,y,0,0,-J,0,0,r,0,0,-K,0,0,-h]
    return tuple(t%3 for t in U+V)


O = {site(x,-x%3,w,j,k,v,-x-v,h)
     for x,w,j,k,v,h in product(signs,signs,trits,trits,trits,trits)}
E = {site(x,x,w,0,0,v,v+d*x,d*x)
     for x,w,v,d in product(signs,signs,trits,(0,1))}
M = {site(x,s,0,0,0,v,r,0)
     for x,s,v,r in product(signs,signs,trits,trits)}
assert (len(O),len(E),len(M))==(324,24,36)
for c in (33,36,42,45):
    m = 6+c//3
    observed = [tuple(map(int,row)) for row in (cuts/f'{c}.txt').read_text().splitlines()]
    assert len(observed)==len(set(observed)) and all(len(p)==2*m for p in observed)
    predicted = {p[:m]+p[21:21+m] for p in O|E|M}
    assert predicted=={p for p in observed if p[2]}
    print(c,'nonspecial',len(predicted))

layouts = []
for i in trits:
    e = {site(x,x,w,0,0,x*(d-i),-x*(d+i),d*x)
         for x,w,d in product(signs,signs,(0,1))}
    m = {site(x,-x%3,0,0,0,v,-v,0) for x,v in product(signs,trits)}
    assert e<=E and m<=M and len(e|m)==14
    layouts.append(e|m)
catalog = sorted(E)+sorted(M)
assert layouts==[{catalog[int(j)] for j in line.split()}
                 for line in (root/'rr29/review/shifted.txt').read_text().splitlines()]


def verify(p,sigma,A,B,i):
    x,s,w,v,h = p[0],p[21],p[26],p[14],p[20]
    # Linear forms equal x times the respective indicator at these sites.
    o = -p[8]
    W = -p[5]-w
    T = -o+sigma*W
    e = -s-x
    we = p[5]-w
    assert T%3==(x if p in O and x*w%3!=sigma else 0)
    assert e%3==(x if p in E else 0)
    assert we%3==(w if p in E else 0)
    assert (p[35]+v+o-i*e)%3==0
    if T%3:
        assert (h-A*x)*(v-B*x)%3==0
    g = -h*(w-sigma*x)
    witness = -sigma*T*(A*v+B*(h-A*x))-(1-i)*h*(we-sigma*e)
    assert (x*v*g-witness)%3==0


counts = Counter()
distinct = set()
for sigma in signs:
    H = {p for p in O if p[0]*p[26]%3==sigma}
    assert len(H)==162
    for J,K,A,B,C in product(trits,repeat=5):
        if A==C:
            continue
        T = {p for p in O-H if (p[11]-J*p[0])%3==(p[17]-K*p[0])%3==0
             and ((p[20]-A*p[0])%3==0 or
                  (p[20]-C*p[0])%3==(p[14]-B*p[0])%3==0)}
        assert len(T)==8
        for i,layout in enumerate(layouts):
            F = frozenset(H|T|layout)
            assert len(F)==184 and F not in distinct
            distinct.add(F)
            assert all(tuple(-t%3 for t in p) in F for p in F)
            for p in F:
                verify(p,sigma,A,B,i)
            sizes = tuple(sum(-p[20]%3==j for p in F) for j in trits)
            expected = (70,57,57) if not A else (66,59,59) if not C else (64,60,60)
            assert sizes==expected
            counts[sizes]+=1
for sizes,n in sorted(counts.items()):
    assert n==324
    print('cubic witness',sizes,n)
assert len(distinct)==972
