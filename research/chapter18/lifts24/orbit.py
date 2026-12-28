"""Lexicographic joint reduction, incrementing the measured width."""
from functools import lru_cache
from math import comb


@lru_cache(None)
def power(i):
    return 1 if i%3 else 3*power(i//3)


@lru_cache(None)
def moves(start,h):
    end=1295 if start==1134 else 431
    return [(i-start,i-start+h*j,comb(i,j)%3,j%2)
            for i in range(start,end+1) for j in range(1,1+(end-i)//h)
            if comb(i,j)%3]


@lru_cache(24000)
def step(x,base,h,c):
    if not c:return x
    y=bytearray(x)
    for i,j,t,k in moves(base,h):
        if x[i]:y[j]=(y[j]+x[i]*t*(c if k else 1))%3
    return bytes(y)


def neg(x):
    return bytes(t*(-1)**i%3 for i,t in enumerate(x))


@lru_cache(24000)
def envelope(x,start):
    d={}
    for i,c in enumerate(x):
        if c:d.setdefault(power(start+i),i)
    return list(d.items())


def first(d,h,n):
    return min((i+h*k for k,i in d),default=n)


@lru_cache(24000)
def parent(y,h,q):
    # Minimize tail after 405. Steps here have h>=2 so 405 is fixed.
    n=81+q
    d=envelope(y,324)
    while True:
        p=first(d,h,n)
        if p>=n:return y[82:n]
        assert p>81
        a=sum(y[i]*((324+i)//k) for k,i in d if i+h*k==p)%3
        if not a:
            return min(parent(step(y,324,h,c),h+1,q) for c in range(3))
        if all(k==1 for k,i in d if i+h*k==p):
            return y[82:p]+bytes(n-p)
        y=step(y,324,h,-y[p]*a%3)
        h+=1


def reduce_pair(e,y,sign=True):
    d=envelope(e,1134)
    h=1
    choices={(e,y)}
    if sign:choices.add((neg(e),neg(y)))
    for w in range(1,82):
        n=81+w
        while h==1 or first(d,h,n)<n:
            choices={(step(a,1134,h,c),step(b,324,h,c)) for a,b in choices for c in range(3)}
            h+=1
        m=min(a[:n] for a,b in choices)
        choices={(a,b) for a,b in choices if a[:n]==m}
        q=(w+2)//3
        vals={(parent(b,h,q),b[81]) for a,b in choices}
        tail=min(vals)[0]
        yield w,m,{b[81] for a,b in choices},tail,{z for v,z in vals if v==tail}
