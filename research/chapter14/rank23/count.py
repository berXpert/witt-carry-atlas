"""Independent line and plane counts from alternating matrices over F3."""
from collections import Counter
from itertools import product, combinations
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("Run with assertions enabled")

def projective(n):
    return [v for v in product(range(3),repeat=n) if next((x for x in v if x),0)==1]

def pf(v):
    a,b,c,d,e,f=v
    return (a*f-b*e+c*d)%3

def dot(v,w):
    return sum(x*y for x,y in zip(v,w))%3

def support(v):
    return len(v)-v.count(0)

def check(k,rows):
    pairs=list(combinations(range(k),2))
    lines=projective(k)
    planes=[w for w in projective(len(pairs)) if k==2 or not pf(w)]
    sizes=Counter(map(support,planes))
    print("order",k,"planes by coefficient support",sorted(sizes.items()))
    def score(v):
        M=[[0]*k for _ in range(k)]
        for x,(i,j) in zip(v,pairs):
            M[i][j],M[j][i]=x,-x%3
        L=Counter(support(x) for x in lines if not any(dot(row,x) for row in M))
        H=Counter(support(w) for w in planes if not dot(v,w))
        n=sum(L.values())
        assert n*3**(k-1)==len(lines)+4*(3*sum(H.values())-len(planes))
        if k==4:
            assert n==4*(pf(v)==0)+36*(not any(v))
        return M,L,H

    totals=Counter()
    slices=Counter()
    if k==4:
        w=next(p for p in planes if support(p)==6)
    for v in product(range(3),repeat=len(pairs)):
        _,L,H=score(v)
        totals[(sum(L.values()),sum(H.values()))]+=1
        if k==4:
            slices[(dot(v,w),sum(L.values()))]+=1
    print("all matrices by (lines, isotropic planes)",sorted(totals.items()))
    if k==4:
        print("slices",w,"by (value, lines)",sorted(slices.items()))
        # Deleting any one entry gives a bijection on each slice.
        for i in range(6):
            for t in range(3):
                assert len({v[:i]+v[i+1:] for v in product(range(3),repeat=6) if dot(v,w)==t})==243
        assert [sum(n*c for (t,n),c in slices.items() if t==s) for s in range(3)]==[432,324,324]
    counts=Counter()
    linehits=Counter()
    hits=Counter()
    for d,recorded,M in rows:
        V=[M[i][j] for i,j in pairs]
        A,L,H=score(V)
        assert M==A and recorded==[L[i] for i in range(1,k+1)]
        assert sum(L.values())==(3**d-1)//2
        counts[d]+=1
        linehits.update(L)
        hits.update(H)
    print("panel by nullity",sorted(counts.items()),"lines by support",sorted(linehits.items()))
    print("zero tests by support (size, hits, total, 3 hits - total)",
          [(s,hits[s],len(rows)*n,3*hits[s]-len(rows)*n) for s,n in sorted(sizes.items())])

def read_panel(path):
    result={2:[],4:[]}
    for line in Path(path).read_text().splitlines():
        k=int(line[1])
        left,right=line[:-2].rsplit(", [",1)
        d=int(left.split(", ")[1])
        L=list(map(int,left.split("[")[-1][:-1].split(", ")))
        M=[list(map(int,row.split(", "))) for row in right.split("; ")]
        result[k].append((d,L,M))
    return result
for k,rows in read_panel(sys.argv[1]).items():
    check(k,rows)
