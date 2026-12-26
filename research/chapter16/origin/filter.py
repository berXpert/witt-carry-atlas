from itertools import product
from pathlib import Path
from collections import Counter
import sys
D=Path(sys.argv[1])
def W(w,j):
    def T(i):return (9,21,27)[i%3]*9**(i//3)
    v=min(T(j+len(w)),3**(j+len(w)+1))
    for i,x in enumerate(w):
        k=j+len(w)-1-i
        v=min(v,(T(k) if x!='0' else 3**(k+1))*A[w[:i]][0])
    return v
A={'':(1,4)}
for n in range(1,13):
    with (D/f'atlas{n}').open() as f:
        for t,l in zip(product('012',repeat=n),f,strict=True):
            A[''.join(t)]=tuple(map(int,l.split()))
stats=Counter()
for w,o in A.items():
    if not w or len(w)>9 or w[-1]=='0':continue
    d,h,p,q=o
    if h<2*d or W(w,0)<6*d or W(w,1)<9*d:continue
    beta=0 if h>2*d else (1 if p>q else -1)
    r=h if not beta else max(p,q)
    for a,b in product([1,-1],repeat=2):
        if a==beta:continue
        c=a if beta else -a
        v=w+''.join(str(x%3) for x in (a,b,c))
        x,y=A[v][:2]
        assert y==9*d and x<y
        if b!=a:
            bound=min(3*r,7*d)
            special=3*r==7*d
        else:
            bound=min(3*r,5*d+r,8*d) if beta else min(3*r,5*d+r)
            special=2*r==5*d or (beta and r==3*d)
        assert x>=bound and (special or x==bound),(v,o,x,bound)
        stats['opposite' if b!=a else 'same','tie' if beta else 'high', 'boundary' if special else 'exact']+=1
        if special and x>bound:stats['rise',str(2*bound//d)+' halves','observed']+=1
for k,v in sorted(stats.items()):print(*k,v)
