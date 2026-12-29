"""Counts of effective positive paths, dropping coincident q choices."""
from pathlib import Path
from math import log
exec(Path('../synthetic2/signed38.py').read_text().split('paths=')[0])
rows=[sorted(set(row)) for row in rows]
def step(v):
    w=[0]*48
    for i,r in enumerate(rows):
        for j in r:w[j]+=v[i]
    return w
def paths(start):
    v=[int(i==start) for i in range(48)]
    for _ in range(2001):
        yield v
        v=step(v)
v=[1]*48
for _ in range(200):v=step(v)
P,Q=1534380442927,10**12
assert all(a*Q<=b*P for a,b in zip(step(v),v))
print('weighted bound',P,Q)
for l in units:
    rare=(0,1) if l==1 else (2,1)
    cases=[states.index((l*Y[0]%3,*split(vv),split(u)[1]))
           for ((X,Y),vv,u),_ in low['initial'](seeds,l,2)
           if any(vv) and any(u) and split(u)[0]==rare]
    assert len(cases)==1
    print('sign',l,'seed',cases[0])
print('first target counts at widths 1..10,20,50,100')
for start in (9,14,0):
    F=list(paths(start))
    f=(lambda z:z[0]) if not start else min
    slope=log(27 if not start else 9)/log(P/Q)
    intercept=(0 if not start else 2)-log(max(x/y for x,y in zip(F[200],v))*f(v))/log(P/Q)+200
    if not start:intercept-=slope
    print('start',start,'slope',round(slope,9),'late intercept',round(intercept,9))
    b={9:15,14:14,0:1}[start]
    a=5132 if start else 7698
    h=200+(2 if start else 0)-b
    factor=1 if start else 27
    assert all(x*f(v)*Q**h <= y*factor*P**h for x,y in zip(F[200],v))
    assert P**a < Q**a*(9 if start else 27)**1000
    for m in range(1,101):
        target=27**(m-1) if not start else 9**m
        n=next(n for n,w in enumerate(F) if f(w)>=target)+(2 if start else 0)
        if start or m>=2:assert 1000*(n-b)>a*m
        if m<=10 or m in (20,50,100):print(m,n)
