"""Exact flag columns at the last boundary. Leading zeros included."""
from pathlib import Path
from itertools import product
from collections import Counter
import sys
D=Path(sys.argv[1])
A={'':(1,4,0,0)}
for n in range(1,13):
    with (D/f'atlas{n}').open() as f:
        rows=[tuple(map(int,l.split())) for l in f]
    for k,row in zip(product('012',repeat=n),rows,strict=True):A[''.join(k)]=row
    C=Counter()
    witnesses=[]
    for k,i in zip(product('012',repeat=n-1),range(0,len(rows),3),strict=True):
        w=''.join(k)
        v=tuple(int(p!=q) for d,e,p,q in rows[i:i+3])
        C[v]+=1
        assert v[0]==0
        d,h=A[w][:2]
        if w and w[-1]!='0':
            assert v==(0,int(2*h==3*d),int(2*h==3*d))
        elif w:
            H=A[w[:-1]][1]
            if 3*H!=4*d:assert v==(0,int(3*H>4*d),int(3*H>4*d))
            else:
                assert sum(v)==1
                witnesses.append(w)
    print(n,*[C[p] for p in [(0,0,0),(0,1,1),(0,1,0),(0,0,1)]],witnesses[0] if witnesses else '-')
