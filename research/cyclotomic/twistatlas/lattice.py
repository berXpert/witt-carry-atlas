"""Exact rank, two-primary and lattice checks independent of the analytic table."""
import sys
from itertools import product
from math import isqrt, prod
from points import cyclo, inputs

sys.path.insert(0,str(cyclo))
from controlproof.check import classes, span


def prime(p):
    return p > 1 and all(p % j for j in range(2,isqrt(p)+1))


def support(d):
    assert d % 3 and d > 0
    primes = [p for p in range(2,d+1) if d%p == 0 and prime(p)]
    assert prod(primes) == d
    return sorted({2, *primes})


def cassels(d):
    # First class (17,1,17), second (1,p,p). Conics as in descent1513.
    b = d//17
    a,s,t,c,h,v,p,local = {
        2329:(35,8,1,39,5,2,17,(16,0,6,1)),
        3026:(27,1,2,38,8,1,89,(1,62,1,0)),
    }[d]
    assert 17*b == d and p%8 == 1
    assert all(pow(p,(q-1)//2,q) == 1 for q in support(d) if q not in (2,p))
    assert a*a-17*s*s == b*t*t and c*c-17*h*h == 2*b*v*v
    assert t in (1,2)
    u1,u2,u3,w = local
    assert (17*u1*u1-u2*u2-d*w*w)%p == (u3*u3-u1*u1-b*w*w)%p == 0
    if p == 17:
        assert w == 1 and u2 == 0 and u1*u3%p != 0
        assert (u1*u1-b)%p == (u3*u3-2*b)%p == 0
    else:
        assert w == 0 and u1 == u3 == 1 and u2*u2%p == 17
    L = [(h*u2-c*u3+2*b*v*w)%p, ((b+1)*u3-(b-1)*u1-2*b*w)%p,
         (a*u1-s*u2-b*t*w)%p]
    assert all(L) and pow(L[1]*L[2], (p-1)//2,p)==p-1
    return [(17,1),(1,p)]


def descent(d, pts):
    places = [0]+support(d)
    torsion = [(-1,-d),(d,2)]
    extra = (1,1-4*d) if d%2 else (5,5-d)
    assert extra[0]*extra[1]*(2*d*(4 if d%2 else 1)+extra[1])%8 == 1
    reps = [a for a, in span([(p or -1,) for p in places])]
    good = [(a,b) for a,b in product(reps,repeat=2) if a*b>0]
    for p in places[1:]:
        allowed = classes(span(torsion+([extra] if p==2 else [])),[p])
        assert len(allowed) == (8 if p==2 else 4)
        good = [u for u in good if classes([u],[p]) <= allowed]
    rational = torsion.copy()
    for x,y in pts:
        assert y and y*y == x*(x*x-d*d)
        rational.append(tuple(z.numerator*z.denominator for z in (x,x-d)))
    assert len(classes(span(rational),places)) == 2**len(rational)
    if d in (82,1513):
        # The original scripts check the two pairings independently.
        a = 41 if d == 82 else 17
        extra_rows = [(a,1),(1,a)]
    elif d in (2329,3026):
        extra_rows = cassels(d)
    else:
        extra_rows = []
    basis = rational+extra_rows
    assert len(good)==2**len(basis)
    assert classes(good,places)==classes(span(basis),places)
    return len(basis), 2**len(extra_rows)


def add(P,Q,d,p):
    if P is None:
        return Q
    if Q is None:
        return P
    x,y = P
    u,v = Q
    if x == u:
        if (y+v)%p == 0:
            return None
        slope = (3*x*x-d*d)*pow(2*y,-1,p)
    else:
        slope = (y-v)*pow(x-u,-1,p)
    X = (slope*slope-x-u)%p
    Y = (slope*(x-X)-y)%p
    assert (Y*Y-X*(X*X-d*d))%p == 0
    return X,Y


def mul(n,P,d,p):
    out = None
    while n:
        if n%2:
            out = add(out,P,d,p)
        P = add(P,P,d,p)
        n //= 2
    return out


def eliminate(d,pts,l):
    # One representative per projective direction of a possible relation.
    pending = {(1,)} if len(pts)==1 else {(0,1)} | {(1,j) for j in range(l)}
    chosen = []
    for p in range(4*l-1,5001,4*l):
        if d%p == 0 or not prime(p) or (p+1)%(l*l)==0:
            continue
        if any(z.denominator%p == 0 for P in pts for z in P):
            continue
        images = [mul((p+1)//l,tuple(z.numerator*pow(z.denominator,-1,p)%p
                                     for z in P),d,p) for P in pts]
        assert all(mul(l,P,d,p) is None for P in images)
        def vanishes(direction):
            out = None
            for j,P in zip(direction,images):
                out = add(out,mul(j,P,d,p),d,p)
            return out is None
        left = {r for r in pending if vanishes(r)}
        if left != pending:
            chosen.append(p)
        if not left:
            return chosen
        pending = left
    raise ValueError((d,l,pending))


def lattice(d,pts):
    # Kill all residual 3-torsion via a second good prime, order p+1.
    aux = next(p for p in (7,19,31,43,67) if prime(p) and d%p and p%4==3 and (p+1)%3)
    assert d%3 and aux
    bounds = []
    for x,y in pts:
        h = (x*x+d*d)**2/(4*y*y)
        assert h > d and h.numerator%2 and h.denominator%2 == 0
        k = 1
        while 4*h.numerator**3 >= d**(3*k):
            k += 1
        bounds.append(k)
    if not pts:
        return aux, [], 1, {}
    upper = isqrt(bounds[0]-1 if len(pts)==1 else (4*prod(bounds)-1)//3)
    witnesses = {l:eliminate(d,pts,l) for l in range(3,upper+1) if prime(l)}
    return aux,bounds,upper,witnesses


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("enable assertions")
    for d,(src,pts) in inputs().items():
        print(d,descent(d,pts),lattice(d,pts))
