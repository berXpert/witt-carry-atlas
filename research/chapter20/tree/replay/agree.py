"""Compare successful endpoint labels, including all earlier horizons."""
from fractions import Fraction
from collections import Counter
import sys

def labels(path, seeds):
    with open(path) as f:
        for i,row in enumerate(f):
            w,*v=row.split()
            x=list(map(int,v))
            assert len(x)==2*len(seeds) and min(x)>0
            if not i:
                assert w=='-'
                start=x
            yield w, {a:Fraction(x[j],start[j]) for j,a in zip(range(0,len(x),2),seeds)
                      if x[j]*start[j+1]==x[j+1]*start[j]}
        assert i+1==265720

def meet(d,a,b):
    if d.get(a)==d.get(b):
        return d.get(a)

count=Counter()
first={}
for (w,d),(u,p) in zip(labels(sys.argv[1],[4,16,22,5,7,35]),labels(sys.argv[2],[730,947]),strict=True):
    assert w==u
    for a,b,c,L in [(22,16,5,d),(22,16,7,d),(35,730,947,p)]:
        pair=(a,b,c)
        if d.get(a)!=meet(L,b,c):
            first.setdefault(pair,(w,d.get(a),L.get(b),L.get(c)))
        if a in d:
            count[a,b,c]+=1
    if 4 in d and d[4]!=d.get(22):
        first.setdefault((4,22),w)
print(count,first)
assert not first
assert count=={(22,16,5):247944,(22,16,7):247944,(35,730,947):153270}
