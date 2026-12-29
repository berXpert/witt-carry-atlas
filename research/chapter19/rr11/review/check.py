"""RR11. Classify projections of all minimal nonplane tests to the residual set."""
from collections import defaultdict
from itertools import combinations,product
from pathlib import Path

if not __debug__:
    raise RuntimeError('enable assertions')

ROOT=Path(__file__).resolve().parents[2]


def combine(a,b,k):
    return tuple((x+k*y)%3 for x,y in zip(a,b))


def insert(basis,v):
    for i in range(len(v)):
        if not v[i]:
            continue
        if i not in basis:
            basis[i]=tuple(u*v[i]%3 for u in v)
            return True
        v=combine(v,basis[i],-v[i])
    return False


def rank(rows):
    basis={}
    for v in rows:
        insert(basis,v)
    return len(basis)


def tangent(z):
    # Linear part of the affine space at fixed x and Delta.
    a=[0]*5+[z[0],0]+[-v%3 for v in z]
    a[11]=(a[11]-z[0])%3
    a[14]=(a[14]-z[1])%3
    return tuple(a+[0]*7+list(z))


def grid_motion(p):
    t=tangent(p[22:])
    return p[:5]==t[:5] and p[6:]==t[6:]


G=set()
T={}
for line in (ROOT/'rr8/image/rows.txt').read_text().splitlines():
    key,h,c,_=line.split()
    p=tuple(map(int,key))
    if int(h)!=32808:
        assert p[1]==0 and p[0]!=0
        T[p]=tuple(int(int(h)==d) for d in (32805,32808,32814,32832,32856))+(int(c),)
    else:
        x=p[0]
        delta=(p[5]-p[22])%3
        assert x and delta and c=='1'
        base=(x,-x,x,0,0,delta,x,0,x,0,0,0,0,0,-x,x,0,x,0,0,0,-x)+(0,)*8
        assert combine(base,tangent(p[22:]),1)==p
        G.add(p)
assert len(G)==4*3**8
R=sorted(T)
assert len(R)==132 and all(not p[22] for p in R)
lines=defaultdict(list)
for a,b in combinations(R,2):
    c=tuple((-x-y)%3 for x,y in zip(a,b))
    if b<c and c in T:
        lines[combine(b,a,-1)].append((a,b,c))
print('residual directions, lines',len(lines),sum(map(len,lines.values())))
planes={}
four=[]
mixed=[]

for d,family in lines.items():
    lookup={p:L for L in family for p in L}
    cosets=defaultdict(list)
    for a,b in combinations(family,2):
        midpoint=tuple((-x-y)%3 for x,y in zip(a[0],b[0]))
        key=min(combine(midpoint,d,k) for k in range(3))
        cosets[key].append(a+b)
        if key in lookup:
            insert(planes,[int(p in a+b+lookup[key]) for p in R])
        if d==tangent(d[22:]):
            k=-a[0][0]*b[0][0]
            if grid_motion(combine(a[0],b[0],k)):
                mixed.append(tuple((int(p in a)+k*int(p in b))%3 for p in R))
    for family2 in cosets.values():
        for a,b in combinations(family2,2):
            assert not set(a)&set(b)
            four.append(tuple((int(p in a)-int(p in b))%3 for p in R))
    if d==tangent(d[22:]):
        print('grid direction',''.join(map(str,d)),len(family))
print('residual pairs',len(four),'mixed pairs',len(mixed))
assert (len(four),len(mixed),rank(mixed))==(1521,126,24)
assert sum(len(L)*(len(L)-1)//2 for L in lines.values())==1492
short=planes.copy()
for v in four:
    insert(short,v)
print('planes',len(planes),'plus residual',len(short))
assert (len(planes),len(short))==(18,53)
for v in mixed:
    insert(short,v)
print('plus mixed',len(short))
assert len(short)==58
span=short.copy()
old=[]
missing=[]
tail=[]
for j,line in enumerate((ROOT/'rr10/rows.txt').read_text().splitlines(),1):
    row={tuple(map(int,t.split(':')[0])):int(t[-1]) for t in line.split()}
    v=tuple(row.get(p,0) for p in R)
    if len(row)==12:
        old.append(v)
    if insert(span,v):
        missing.append(j)
        tail.append(v)
        print('RR10 missing',j)
print('final',len(span))
assert missing==[413,414,415] and len(span)==61


def pair(v,f):
    return sum(x*y for x,y in zip(v,f))%3


def values(v,fs):
    return tuple(pair(v,f) for f in fs)


readings=[tuple(p[8]*p[14]**2 for p in R),tuple(p[8]*p[14] for p in R),
          tuple(p[5]*p[14] for p in R)]
assert all(not any(values(v,readings)) for v in short.values())
matrix=[values(v,readings) for v in tail]
assert matrix==[(2,0,0),(0,1,1),(0,1,2)]
print('separator pairings',matrix)

# Subtract the value on the grid, since constant readings pair to zero.
grid=(0,1,0,0,0,1)
targets=list(zip(*(combine(T[p],grid,-1) for p in R)))
assert len(old)==215
for name,vs in [('RR10 twelve',old),('all twelve + planes',short.values()),
                ('all cubic tests',span.values())]:
    r=rank(values(v,targets) for v in vs)
    assert r==2
    print(name,'projection rank',rank(vs),'target rank',r)


def sparse(a,b):
    return tuple(int(i in a)-int(i in b) for i in range(len(R)))


small=[sparse([21,22,23],[84,85,86]),sparse([42,45,48],[43,46,49]),
       sparse([57,60,63],[58,61,64])]
assert all(not any(values(v,small)) for v in short.values())
assert [values(v,small) for v in tail]==[(1,0,0),(0,1,0),(0,0,1)]

# Lower bounds via first moments in the fourteen residual buckets.
buckets=[(p[0],0,0) if T[p][2] else (p[0],p[15],p[20]) for p in R]
B=sorted(set(buckets))
assert len(B)==14
mass=[tuple(int(b==i) for b in buckets) for i in B]
moments=[tuple(p[14]*t for p,t in zip(R,v)) for v in mass]
q={}
for b,v in zip(B,mass):
    q[b],={p[8] for p,t in zip(R,v) if t}
assert all((q[b]+q[tuple(-t%3 for t in b)])%3==0 for b in B)
basis={}
for v in span.values():
    assert not any(values(v,mass))
    insert(basis,values(v,moments+readings[1:]))
assert len(basis)==3
words={(0,)*16}
for v in basis.values():
    words={combine(w,v,k) for w in words for k in range(3)}
assert len(words)==27
for w in words:
    assert all((w[i]+w[B.index(tuple(-t%3 for t in b))])%3==0
               for i,b in enumerate(B))
    n=sum(map(bool,w[:-2]))
    if w[-1]:
        assert n==8
    elif w[-2]:
        assert n>=6
print('14 bucket masses zero, moment rank 3, lower bounds 16+8 and 12+8')
