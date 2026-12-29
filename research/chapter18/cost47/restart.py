"""Exact row-21 inputs, then only the first possible subsequent error scale."""
import sys
sys.path.insert(0,'../cost46')
from transport import *

def histories():
    for w,s,k,d,n in map(str.split,Path('../cost46/remaining.txt').read_text().splitlines()):
        yield w,int(s),int(k),int(d),int(n)+1

from functools import lru_cache
keys=sorted({w[:21] for w,*_ in histories()})
assert 314929*3**48 < 2**128 and 26*3**24 < 2**64
data={}
with open(sys.argv[1]) as f:
    for key in keys:
        A,B=(bytes(map(int,c)) for c in next(f).split())
        assert len(A)==len(B)==314929
        a,b=row(tuple(map(int,key)))
        for i in range(11):
            assert (A[177147-3**(10-i)],B[295245-3**(10-i)])==(a[i],b[i])
        data[key]=(A[177147:196831],B[295245:])
    assert not f.read()

@lru_cache(None)
def nonzero(key,side):
    return [(i,x) for i,x in enumerate(data[key][side]) if x]

def check(w,s,k,d,lower):
    u,stages,route=transport(w,s,d)
    x,y=route(3)
    end=19683*3**min(x.first(),y.first())
    assert end<3**(21-d)
    out=Counter()
    for side,f in enumerate((x,y)):
        for j,c in enumerate(f.x):
            if not c:continue
            scale=3**j
            assert end//scale<=19683
            for t,a in nonzero(w[:21],side):
                if scale*t>end:break
                out[scale*t]+=c*a
    for i in range(4,16):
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
    if hit<0:left.append(f'{w} {s} {k} {d} {max(end,lower-1)}')
assert sum(stats.values())==896
print('keys',len(keys),'remaining',len(left))
for key,n in sorted(stats.items()):print(*key,n)
Path(sys.argv[2]).write_text(''.join(line+chr(10) for line in sorted(left)))
