"""Use the three initial polynomials and the cycle 31 recurrence."""
import sys
sys.path.insert(0,'../contact31')
from wide import paths,seeds,insert,correction,combine,linear,Counter


def add(a,b,k=1):
    return bytes((x+k*y)%3 for x,y in zip(a,b))


def poly(D):
    # Polynomials have constant coefficient at index zero.
    return bytes([0,*D])


def cases():
    states=list(seeds())
    assert len(states)==27 and all(t==states[5] for t in states[5:])
    for i,w,n,quiet in paths():
        D,U,V,d=correction(w,40)
        assert not any(D[n+4:])
        obs=[bytes(linear(*st[i],U,V,d)) for st in states[:6]]
        x=poly(D)
        if n==6:
            yield i,w,n,obs,x,None,None
            continue
        y,z=[poly(correction(t,40)[0]) for t in (insert(w),insert(insert(w)))]
        assert not any(y[n+8:]) and not any(z[n+10:])
        first=add(y,x,-1)
        second=add(add(x,y),z)
        assert not any(second[:3])
        yield i,w,n,obs,x,first,second


def R(a):
    return add(a,bytes(2)+a,-1)


def series(x,f,t):
    yield x
    if f is None:return
    while True:
        x,f,t=add(x,f),add(f,t),R(t)
        yield x


def hit(L,x):
    return next(((i,t) for i,t in enumerate(combine(list(L),x[1:])) if t),None)
