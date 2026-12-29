"""Exact row-19 inputs, then only the first possible subsequent error scale."""
from transport import *
import sys
from functools import lru_cache
keys=sorted({w[:19] for w,*_ in histories()})
assert 104977*3**44 < 2**128 and 24*3**22 < 2**64
data={}
with open(sys.argv[1]) as f:
    for key in keys:
        A,B=(bytes(map(int,c)) for c in next(f).split())
        assert len(A)==len(B)==104977
        a,b=row(tuple(map(int,key)))
        for i in range(10):
            assert (A[59049-3**(9-i)],B[98415-3**(9-i)])==(a[i],b[i])
        data[key]=(A[59049:65611],B[98415:])
    assert not f.read()

@lru_cache(None)
def nonzero(key,side):
    return [(i,x) for i,x in enumerate(data[key][side]) if x]

def check(w,s,k,d,lower):
    u,stages,route=transport(w,s,d)
    x,y=route(2)
    end=6561*3**min(x.first(),y.first())
    assert end<3**(21-d)
    out=Counter()
    for side,f in enumerate((x,y)):
        for j,c in enumerate(f.x):
            if not c:continue
            scale=3**j
            assert end//scale<=6561
            for t,a in nonzero(w[:19],side):
                if scale*t>end:break
                out[scale*t]+=c*a
    for i in range(3,16):
        for side,f in enumerate(route(i)):
            for j,c in enumerate(f.x):
                if not c:continue
                start=3**(5+i+side+j)
                assert start>=end
                if start==end:
                    assert i<=15-d
                    out[end]+=c*s*lib['errors'](u[:15+2*i])[0][side]
    hit=min((j for j,c in out.items() if c%3),default=-1)
    assert hit<0 or lower<=hit
    return end,hit,out[hit]%3

stats=Counter()
left=[]
for w,s,k,d,lower in histories():
    end,hit,c=check(w,s,k,d,lower)
    stats[d,k,end,hit,c]+=1
    if hit<0:left.append(f'{w} {s} {k} {d} {end}')
assert sum(stats.values())==1680
print('keys',len(keys),'remaining',len(left))
for key,n in sorted(stats.items()):print(*key,n)
Path(sys.argv[2]).write_text(''.join(line+chr(10) for line in sorted(left)))
