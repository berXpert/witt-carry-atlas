"""RR8. Verify formulas and short dual certificates on the RR8 image."""
from collections import Counter
from itertools import combinations_with_replacement, product
from math import prod
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError('enable assertions')

DEPTHS = (32805,32808,32814,32832,32856)
T = {}
multiplicity = 0
for row in Path(sys.argv[1]).read_text().splitlines():
    key,h,L,n = row.split()
    p = tuple(map(int,key))
    assert len(p)==30 and set(p)<={0,1,2} and p not in T
    assert int(h) in DEPTHS and int(L) in (1,2) and int(n)>0
    T[p] = tuple(int(int(h)==d) for d in DEPTHS)+(int(L),)
    multiplicity += int(n)
assert (len(T),multiplicity)==(26376,734832)


def formula(p,fixed):
    x,s,M,N,w,u,v = (p[i] for i in (0,15,4,19,20,14,29))
    d,r = x*v-s*u,x*s
    o,E,F = w*w,M*M,M*N
    a,b = p[1]**2,p[3]**2
    if fixed:
        if x==s:
            E,F = x*M,s*M
            a,b = -x*p[1],x*p[3]
        else:
            E,F,o,a,b = 1,-1,-x*p[8],0,0
    j = E*(u*u+v*v)+F*u*v-o*(s*v-x*u)
    L = 1-E-x*w+M*v-N*u-F+F*(u*u+v*v)+E*u*v+o*(d+r)
    return tuple(z%3 for z in (o,a,b,j,E-o-j,L))


counts = Counter()
for p,target in T.items():
    x,s = p[0],p[15]
    counts[x,s] += 1
    assert x*s!=0 and formula(p,True)==target==formula(p,False)
    if p[20]:
        assert (x*p[29]-s*p[14])%3 in ({0,1} if x==s else {2})
print('verified',len(T),'points',multiplicity,'trials')
print('points by sector',sorted(counts.items()))


def point(x,s,u,v,w=0):
    # The deep cloud and its equal-sign odd extension.
    return tuple(z%3 for z in [x,0,x,0,x,-w,*([0]*8),u,
                              s,-x,0,x,s,w,*([0]*8),v])


def certificate(name,weights,degree,targets):
    assert set(weights)<=T.keys()
    for k in range(degree):
        for mon in combinations_with_replacement(range(30),k):
            assert not sum(z*prod(p[i] for i in mon) for p,z in weights.items())%3
    pairings = tuple(sum(z*T[p][j] for p,z in weights.items())%3 for j in range(6))
    assert all(pairings[j] for j in targets)
    print(name,'support',len(weights),'excludes below',degree,'pairings',*pairings)


for x in (1,2):
    line = {point(x,x,0,0,w):1 for w in range(3)}
    certificate(f'equal {x} line',line,2,(0,))
    parallel = {point(x,x,0,x*d,w):1-2*d for d,w in product((0,1),range(3))}
    certificate(f'equal {x} parallel',parallel,3,(3,4,5))
    sector = [t for p,t in T.items() if p[0]==p[15]==x]
    assert all({t[j] for t in sector}=={0,1} for j in (1,2))
    opposite = {point(x,-x,0,v):1 for v in range(3)}
    certificate(f'opposite {x} line',opposite,2,(3,4,5))
    sector = [t for p,t in T.items() if p[0]==x and p[15]!=x]
    assert {t[0] for t in sector}=={0,1} and not any(t[1] or t[2] for t in sector)


def neg(p):
    return tuple(-v%3 for v in p)


q = point(1,1,0,0)
for j in (1,2):
    p = min(p for p,t in T.items() if t[j] and neg(p) in T and T[neg(p)][j])
    print('special',DEPTHS[j],''.join(map(str,p)))
    certificate(f'free {DEPTHS[j]}', {p:1,neg(p):1,q:-1,neg(q):-1},2,(j,))

box = {point(x,s,u,v):x*s*u*v for x,s,u,v in product((1,2),repeat=4)}
strip = {point(x,s,u,0):x*s for x,s in product((1,2),repeat=2) for u in range(3)}
certificate('free box',box,4,(3,4))
certificate('free strip',strip,4,(5,))
