"""Exact determinant controls and finite Fourier identities."""
from fractions import Fraction as Q
from itertools import permutations, product
from math import prod, isqrt
from cmath import exp, pi

if not __debug__:
    raise RuntimeError("assertions required")


def determinant(rows):
    n = len(rows)
    return sum((-1)**sum(i > j for k, i in enumerate(p) for j in p[k+1:]) *
               prod(rows[i][j] for i, j in enumerate(p))
               for p in permutations(range(n)))


def minors():
    count = 0
    for T in (10**5, 10**10):
        L = 10**(len(str(T)) // 5 * 2)
        xs = [1 + Q(i*L, 4*T) for i in range(5)]
        vand = prod(x-y for i,x in enumerate(xs) for y in xs[:i])
        for errors in product((-1, 0, 1), repeat=5):
            ys = [(1+Q(e,T**2))*x**-2 for e,x in zip(errors,xs)]
            det = abs(determinant([(1,x,y,x*x,x*y) for x,y in zip(xs,ys)]))
            if not any(errors):
                assert det == vand/prod(x*x for x in xs)
            u, v = Q(L,T), Q(1,T*T)
            assert det <= u**10 + 10000*(v*u**6 + v*v*u**3)
            count += 1
    print("rational determinant checks", count)


def roots():
    count = 0
    for p in (2,3,5,7):
        for e in range(1,5):
            q = p**e
            for a,b,c in product(range(5),repeat=3):
                if a%p == b%p == c%p == 0:
                    continue
                classes = {x % (p**((e+1)//2)) for x in range(q)
                           if (a*x*x+b*x+c)%q == 0}
                assert len(classes) <= 2
                count += 1
    print("quadratic congruences",count)


def split(N,T):
    R = max(i for i in range(T*T) if i**5 <= T**7)
    parts = [0j]*3
    hits = 0
    for p in range(T+1,2*T+1):
        if any(p%i == 0 for i in range(2,isqrt(p)+1)):
            continue
        q = p*p
        hits += N%q == 0
        local = [0j]*3
        for r in range(q):
            j = 0 if r%p == 0 else 1 if min(r,q-r)<=R else 2
            local[j] += exp(2j*pi*((r*N)%q)/q)/q
        assert abs(local[0] - (N%p==0)/p)<1e-10
        assert abs(sum(local)-(N%q==0))<1e-10
        parts = [x+y for x,y in zip(parts,local)]
    assert abs(sum(parts)-hits)<1e-9
    print("N, T, R, hits, p-multiples, low units, high units",N,T,R,hits,
          *(format(x.real if abs(x.real)>1e-10 else 0.,'.7f') for x in parts))


minors()
roots()
for n in (45327167,377983583):
    t=round(n**(1/3))
    split(n, t//4)
for c in (0,2,-2):
    split(53**2*28+c,42)
