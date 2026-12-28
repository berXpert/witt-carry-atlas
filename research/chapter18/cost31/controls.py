"""Exhaust all extensions of the eight preceding unprefixed exceptions."""
from itertools import product
from collections import Counter
from pathlib import Path
from forms import descend
step=descend.__globals__['step']
from sys import argv
survivors={(k,t) for k,t,*_ in map(str.split,Path(argv[1]).read_text().splitlines())}
for line in Path('../cost30/expected.txt').read_text().splitlines():
    if not line.startswith('gap '):continue
    _,k,t,p,*_=line.split()
    w=''.join(str(int(c)+1) for c in f'{int(k):011b}')+t
    raw=list(map(int,w))
    A,B=(3-raw[0],),(raw[0],)
    for i,j in zip(raw[1::2],raw[2::2]):A,B=step(A,B,i,j)
    assert len(raw)==31 and len(A)==16
    counts=Counter()
    for a,b in product((1,2),repeat=2):
        X,Y=step(A,B,a,b)
        assert (k,t+str(a)+str(b)) not in survivors
        for r in (1,2):
            l=X[0]
            s=(r-Y[0])%3
            v=s*(Y[1]+r*l*X[1])%3
            q=-s*l*(s*l*(v-s*r)+v-l*X[1])%3
            if not s:counts['sign']+=1
            elif not q:counts['constant']+=1
            else:
                slot=next(i for i in range(2,17) if (Y[i]+r*l*X[i])%3)
                counts[slot]+=1
    print(w,counts)
