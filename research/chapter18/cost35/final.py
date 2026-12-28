"""Read the remaining six unprefixed inputs and both older controls directly."""
from collections import Counter
from pathlib import Path
from runpy import run_path
import sys

make=run_path('../cost33/forms.py')['make']
words=[line.split()[0] for line in Path('controls.in').read_text().splitlines()]
rows=Path(sys.argv[2]).read_text().split()+Path(sys.argv[3]).read_text().split()
words+=['211112122112212','211122122112212']
assert len(rows)==16
inputs={}
for i,w in enumerate(words):
    X,Y=rows[2*i:2*i+2]
    if i<6:
        assert len(X)==len(Y)==12393
        X,Y=X[4374:],Y[8748:]
    inputs[w]=(list(map(int,X[2187:])),list(map(int,Y[2187:])))
hits=Counter()
with open(sys.argv[1]) as f:
    for line in f:
        w,s,g,d,k,x,y,end=line.split()
        u=w[:15].translate(str.maketrans('12','21'))
        if u not in inputs:continue
        X,Y=inputs[u]
        s,d,k=int(s),int(d),int(k)
        a=make(w,s,int(g),d)
        assert a[:4]==(d,k,x,y)
        j=next(i for i,b in enumerate(y) if b!='0')
        assert k==729*3**j and x[:j]=='0'*j
        coefficients=[0]*1231
        for i,c in enumerate(a[4][:2]):
            if c!='0':
                assert i<=6
                coefficients[1458-729//3**i]+=(3-s)*int(c)
        for r in range(20-j):
            b,c=int(x[j+r]),int(y[j+r])
            if b or c:
                for t in range(1230//3**r+1):
                    coefficients[t*3**r]+=b*X[t]+c*Y[t]
        hit=next((i for i,c in enumerate(coefficients) if c%3),1231)
        hits[u,hit]+=1
for key,n in sorted(hits.items()):print(*key,n)
