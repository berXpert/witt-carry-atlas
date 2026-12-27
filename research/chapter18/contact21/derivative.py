"""Detect a second derivative tie using only the first two sparse slots."""
from collections import Counter
from runpy import run_path

if not __debug__:
    raise RuntimeError('enable assertions')
histories=run_path('../support/check.py')['histories']
for level in (5,6,7):
    counts=Counter()
    example={}
    for w,P,Q in histories(level):
        x=P[0]
        e=(Q[0]-1)%3
        if not e:continue
        v=[(q+e*x*p)%3 for p,q in zip(P[1:],Q[1:])]
        if (v[0]+x*P[1]+x*(e-1)-x)%3:continue
        c=(x*(v[1]+x*P[2])+(e+1)*x*P[1])%3
        if e==1:
            if w[-1]=='1':label='second wins'
            elif x*c%3==1:label='second tie cancels'
            else:label='second comparison survives'
        else:label='zero, next slot' if c else 'zero, gap'
        counts[label]+=1
        example.setdefault(label,w+str(e)+'121')
    print(level,sorted(counts.items()),example)

import sys
from subprocess import check_output
for w,expected in zip(('111111111121121','111121111111121','111122122221121','121111112212121'),(506,404,422,404)):
    m=243
    def read(prefix,cut):
        return [list(map(int,s)) for s in check_output([sys.argv[1]],text=True,
                input=f'{prefix} {cut} 2\n').split()]
    def first(row,b):
        return next(i-b for i,c in enumerate(row) if c and i%3)
    P,Q=read(w[:-4],8*m)
    d=first(P,2*m)
    h=first(Q,4*m)
    X,_=read(w,33*m-2)
    actual=first(X,18*m)
    assert actual-10*m==expected
    print(w,d,h,min(h,d+2*m//3),actual-10*m)
