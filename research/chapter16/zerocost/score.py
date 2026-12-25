from pathlib import Path
from hashlib import sha256
from census import show
from freeze import forecast
from collections import Counter

folder=Path(__file__).parent
raw=(folder/'forecast-20261225.txt').read_bytes()
assert sha256(raw).hexdigest()=='9b4f3bfd93257b857f0d6c9c8f6eb968c39bd27fcfa72f30684a3fd155adbdd0'
assert raw==''.join(f'{w} {v}\n' for w,v in forecast()).encode()
rows={w:tuple(map(int,z)) for w,*z in map(str.split,(folder/'orders.txt').read_text().splitlines())}
assert len(rows)==360
def neg(w):return w.translate(str.maketrans('12','21'))
for root in sorted({w[:13] for w,v in forecast()}):
    print(root)
    stats=Counter()
    returns=Counter()
    predicted=set()
    measured=set()
    for w,v in forecast():
        if w[:13]!=root:continue
        d,e,p,q=rows[w]
        D,E,P,Q=rows[neg(w)]
        assert min(p,q,P,Q)>0
        actual=(p!=q or P!=Q) and (p,q)!=(Q,P)
        if v:predicted.add(w[-4:])
        if actual:
            measured.add(w[-4:])
            a,b=rows[w[:15]][2:]
            A,B=rows[neg(w[:15])][2:]
            state='off' if a==b and A==B else 'equal' if (a,b)==(B,A) else 'failure'
            returns[state]+=1
        stats[v,int(actual)]+=1
        if v or actual:print(w[-4:],v,int(actual),p,q,P,Q)
    print('Stage-15 status of positives:',dict(returns))
    print('TP FP FN TN',*(stats[x] for x in [(1,1),(1,0),(0,1),(0,0)]))
    show(4,'prediction',predicted)
    show(4,'observed',measured)
