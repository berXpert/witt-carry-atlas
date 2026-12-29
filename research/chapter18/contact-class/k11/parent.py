"""Strict continuation of a D6 parent, given its sign and K9 graded trit."""
from fractions import Fraction


def mul(a,b):
    c=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            c[i+j]=(c[i+j]+x*y)%3
    return c


def add(a,b):
    c=[0]*max(len(a),len(b))
    for v in (a,b):
        for i,x in enumerate(v):
            c[i]=(c[i]+x)%3
    return c


def pull(x,t,s=None):
    s=x if s is None else s
    steps=[]
    for p,q in zip(map(int,t[::2]),map(int,t[1::2])):
        s=(s-p)%3
        steps.append((p*x,q*s))
    if not s:
        return None
    a,b=[-x,s],[s,x]
    for c,e in reversed(steps):
        a,b=add(mul(a,[c*(1+e),1]),mul(b,[0,c])),add(mul(a,[e]),[0]+b)
    return a,b


def decode(x,tau,t):
    if x not in (1,2) or tau not in (1,2) or len(t)%2 or set(t)-set('12'):
        raise ValueError('expected two signs and complete unit pairs')
    row=pull(x,t)
    if row is None:
        return 'nontie'
    a,b=row
    n=len(t)//2
    # Primitive kernel column with leading coefficient (x,-x).
    d=add(mul(a,[x,x]),mul(b,[x,-x]))
    if any(d):
        i=max(i for i,v in enumerate(d) if v)
        r,c=-3**(5+i),d[i]
    else:
        k=next(i for i,v in enumerate(b) if v%3)
        r,c=27*3**k,x*b[k]*tau%3
    u=Fraction(r,729*3**n)
    return u,c,(9+u)/378
