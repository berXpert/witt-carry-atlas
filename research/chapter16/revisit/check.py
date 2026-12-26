"""Precision certificate at every unit-ending tie in the short census."""
from pathlib import Path
from itertools import product
import sys


def window(w,j):
    def T(i):
        return (9,21,27)[i%3]*9**(i//3)
    v=min(T(j+len(w)),3**(j+len(w)+1))
    for i,x in enumerate(w):
        k=j+len(w)-1-i
        v=min(v,(T(k) if x!='0' else 3**(k+1))*rows[w[:i]][0])
    return v


rows={'':(1,4,0,0)}
for n in range(1,10):
    count=0
    with open(Path(sys.argv[1])/f'atlas{n}') as f:
        for u,line in zip(product('012',repeat=n),f,strict=True):
            w=''.join(u)
            d,e,p,q=rows[w]=tuple(map(int,line.split()))
            if w[-1]=='0' or e!=2*d:
                continue
            for j,b in enumerate((4,6,9,21,27,54)):
                assert window(w,j)>b*d,(w,d,j,b,window(w,j))
            count+=1
    print(n,count)
