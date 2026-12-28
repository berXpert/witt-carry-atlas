"""Generate word-coordinate checks from integer ghosts. Run in contact-class."""
import sys
sys.path[:0] = ['k4','.']
from future import slots,words,machine,alphabet,ratio
from predict import quiet
from scan import ghosts, cube, trits
from collections import Counter
from pathlib import Path
import numpy as np
import json

if not __debug__:
    raise RuntimeError('enable assertions')


def mul(a,b,n):
    assert n>0 and 4*n<65536
    def pack(v):
        return int.from_bytes(v[:n].astype('<u2').tobytes(),'little')
    raw = (pack(a)*pack(b)) & ((1<<(16*n))-1)
    return np.frombuffer(raw.to_bytes(2*n,'little'),dtype='<u2').astype(np.int32)%3


def step(a,b,m,p,q):
    n = 3*m+460
    assert len(a)==len(b)==m+460 and n<=6*m
    y = (b-p*mul(a,a,len(a)))%3
    X,W = cube(a,n),cube(y,n)
    a4 = mul(X,a,len(a))
    X[2*m:] += p*a4-q*mul(y,y,len(a))
    if n>4*m:
        X[4*m:] += mul(a4,a,n-4*m)
        W[4*m:] += q*mul(W,y,n-4*m)
    return X%3,W%3


def hit(a,b,m):
    x,s = int(a[0]),int(b[0])
    assert x*s and len(b)==len(a)==m+460
    n = len(a)
    a2 = mul(a,a,n)
    e = (s*b-a2)%3
    assert not e[:2*m//3].any()
    h = (mul(mul(a2,b,n),cube(a,n),n)+cube(e[2*m//3:],n))%3
    j = int(np.flatnonzero(h)[0])
    assert m<=j<m+460
    return j-m,int(h[j])*x*s%3


def state(w,z):
    i = int(w[:5].translate(str.maketrans('12','01')),2)+32*int(z>0)
    q = machine['start'][i]
    for p in (w[5:7],w[7:9]):
        q = machine['states'][q][1][alphabet.index(p)]
    return q


def early(rows):
    targets = [w for n in (13,15,17) for w in words(n) if quiet(*slots(w))]
    assert Counter(map(len,targets))=={13:4,15:56,17:268}
    prefixes = sorted({'0'*z+w[:11] for w in targets for z in range(5)})
    base = {v:(a[486:1189],b[972:]) for v,a,b in ghosts(prefixes,1674)}
    counts = Counter()
    for w in targets:
        for z in range(5):
            a,b = base['0'*z+w[:11]]
            m = 243
            for p,q in zip(w[11::2],w[12::2]):
                a,b = step(a,b,m,int(p),int(q))
                m *= 3
            outcome = hit(a,b,m)
            counts[len(w),outcome[0]]+=1
            rows['0'*z+w[:9]]['early'][w[9:]]=outcome
    print('silent',sorted(counts.items()))
    for w in ('121211212222111','121221212222111','11121112112121222','11121122112121222'):
        print('D5',w,rows[w[:9]]['early'][w[9:]])


def build():
    rows = {}
    for seed in ('11122','12211','012211'):
        w = seed.lstrip('0')+'1112211221212111'
        q = state(w[:9],seed.startswith('0'))
        for i in range(9,len(w),2):
            q = machine['states'][q][1][alphabet.index(w[i:i+2])]
        print('K4',seed,machine['states'][q][0])
    labels = ['0'*z+w for w in words(9) for z in range(5)]
    for v,a,b in ghosts(labels,864):
        w = v.lstrip('0')
        rows[v] = dict(q=state(w,len(v)-9),early={},a=trits(a[:703]).hex(),b=trits(b).hex())
    early(rows)
    Path(sys.argv[2]).write_text(json.dumps(rows))


if __name__=='__main__':
    build()
