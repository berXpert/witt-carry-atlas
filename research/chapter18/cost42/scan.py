"""Restart midpoint transport on directly measured nineteen-unit responses."""
from routes import paths,routes,lib,Counter
import sys
from functools import lru_cache
keys=sorted({w[:19] for w,*_ in paths()})
assert len(keys)==4 and 118098*3**44<2**128 and 24*3**22<2**64
data={}
with open(sys.argv[1]) as f:
    for key in keys:
        A,B=(bytes(map(int,c)) for c in next(f).split())
        assert len(A)==len(B)==118098
        a,b=lib['row'](tuple(map(int,key)))
        for i in range(10):
            assert (A[59049-3**(9-i)],B[98415-3**(9-i)])==(a[i],b[i])
        data[key]=(A[59049:78732],B[98415:])
    assert not f.read()

@lru_cache(None)
def nz(key,side):
    return [(i,x) for i,x in enumerate(data[key][side]) if x]

def compute(w,s,k,u):
    end=min(6*k,19683*729)
    out=Counter()
    events=[]
    for i,side,j,m in routes(u):
        if i<2:continue
        scale=3**j
        if i==2:
            assert end<=19683*scale
            for t,x in nz(w[:19],side):
                if scale*t>=end:break
                out[scale*t]+=m*x
        else:
            b=729*3**(i-1+side+j)
            if b>=end:continue
            assert b==3*k
            events.append((i,side,j))
            for r,pair in enumerate(lib['errors'](u[:15+2*i])):
                if pair[side]:
                    assert b%3**r==0
                    out[2*b-b//3**r]+=s*m*pair[side]
    first=min((j for j,t in out.items() if t%3),default=-1)
    return tuple(events),first,out[first]%3

hist=Counter()
for w,s,k,u in paths():
    events,j,t=compute(w,s,k,u)
    assert (j,t)==((3*k+729,2) if k==531441 else (3*k,1))
    hist[k,events,j,t]+=1
    if j<0:print(w,s,k,file=sys.stderr)
for k,n in sorted(hist.items()):print(*k,n)
