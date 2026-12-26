"""From a Cycle 2 scratch directory run python3 -B path/to/check.py."""
from collections import defaultdict
from itertools import product
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'localization'))
from predict import family

unit_offsets=tuple(i for i in range(1,17) if i%3)
indices=unit_offsets+(12,)
pairs=('11','12','21','22')

def state(w):
    b=r=int(w[3])
    h=0
    for p,q in zip(map(int,w[4::2]),map(int,w[5::2])):
        r=(r-p)%3
        h=(h-b*r*(p-q*r*r))%3
    return w[:4],r,h

def load():
    for line in Path('s10').read_text().splitlines():
        w,a,b=line.split()
        assert len(w)==10
        for v in (a[216:],b[432:]):
            assert all(i in {0,27,54,72,81,90,96} or x=='0' for i,x in enumerate(v[:98]))
        assert all(b[540+j]=='0' for j in unit_offsets)
        yield w,({j:int(a[324+j]) for j in indices},int(b[552]))

def advance(w,a,b12):
    seed,g,h=state(w)
    p,q=map(int,w[-2:])
    m=-int(seed[3])*p
    scale=m*(1+q*g)
    z={j:scale*a[j]%3 for j in unit_offsets}
    z[12]=(a[4]+scale*a[12]+q*g*b12)%3
    return z,m*a[4]%3

def detail(row):
    a,b12=row
    vec=tuple(a[j] for j in unit_offsets)
    return vec,a[12],b12

def audit(n,L):
    if n==16:
        rows=((w,s) for w,g,s in family(10,16))
    else:
        rows=((w,b'\0\0'+bytes(int(x) for x in s)) for w,p,q,s in map(str.split,open('f'+str(n))))
    d=8*3**((n-4)//2)
    seen=set()
    for w,s in rows:
        seen.add(w)
        assert all(s[3*d//2+j]==x for j,x in L[w][0].items())
    assert set(L)==seen

def profiles(L,E):
    groups=defaultdict(lambda:defaultdict(set))
    for w,row in L.items():
        V=tuple(w+s in E for s in pairs)
        vec,a12,b12=detail(row)
        refinements=((),(vec[-1],),(vec[-1],vec[2],a12,b12),(vec,a12,b12))
        for i,c in enumerate(refinements):
            groups[i][state(w)+c].add(V)
    for i,G in groups.items():
        print('profile test',i,'groups mixed max profiles sum',len(G),
              sum(len(t)>1 for t in G.values()),max(map(len,G.values())),sum(map(len,G.values())))

L=dict(load())
assert len(L)==256
for n in (12,14,16):
    P=L
    L={w+s:advance(w+s,a,b) for w,(a,b) in P.items() for s in pairs}
    audit(n,L)
    for K in {12:(990,),14:(2970,),16:(8892,8910)}[n]:
        edges=[line.split() for line in Path(f'pred{n}-{K}').read_text().splitlines()]
        E={w for u,v,t in edges for w in (u,v)}
        zero={w for w,row in L.items() if not any(detail(row)[0])}
        print('length K',n,K,'words endpoints zero zero-endpoints',len(L),len(E),len(zero),len(zero&E))
        profiles(P,E)
        if n==12:
            x,y="1202121111","1202121211"
            assert state(x)==state(y) and detail(P[x])==detail(P[y])
            assert [s for s in pairs if x+s in E]==[] and [s for s in pairs if y+s in E]==["22"]
            for u,v,t in edges:
                for j in (12,16):
                    assert (L[u][0][j]!=L[v][0][j])==(str(972+j) in t.split(','))
                if t in ('984','988'):
                    print(t,u,v,L[u][0][int(t)-972],L[v][0][int(t)-972])
        else:
            assert E<=zero
