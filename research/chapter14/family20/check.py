"""Count ordered close pairs on the circle with integer comparisons only."""
from ast import literal_eval
from math import gcd, isqrt
from sys import argv

if not __debug__:
    raise RuntimeError("assertions required")


def form(m, n, side):
    if side == 1:
        return 27*m**8 - 18*m**4*n**4 + 24*m*m*n**6 - n**8
    return 243*m**8 - 648*m**6*n*n + 54*m**4*n**4 - n**8


def pairs(points, width, scale, audit):
    # Bucket length >= width/scale. Check both neighbors with wraparound.
    count = scale // width
    assert count > 2
    bins = {}
    total = 0
    for a, p in points:
        index = a*count // (p*p)
        for j in (index-1, index, index+1):
            for b, q in bins.get(j % count, ()):
                if p == q:
                    continue
                den = (p*q)**2
                gap = abs(a*q*q - b*p*p)
                if min(gap, den-gap)*scale <= width*den:
                    total += 2
        bins.setdefault(index, []).append((a, p))
    if audit:
        from fractions import Fraction
        vals = [(Fraction(a, p*p), p) for a, p in points]
        assert total == sum(abs(x-y) <= Fraction(width, scale) or
                            abs(x-y) >= 1-Fraction(width, scale)
                            for x,p in vals for y,q in vals if p != q)
    return total


data = [literal_eval(line) for line in open(argv[1])]
print("X T side roots squares pairs widened")
for X in (8, 16, 32, 64):
    T, = {t for x,t,*_ in data if x == X}
    assert T**3 <= X**8 < (T+1)**3
    for side in (1, 2):
        roots = [(row[2], row[2+side]) for row in data if row[0] == X]
        assert len(roots) == len(set(roots))
        for p,r in roots:
            assert T < p <= 2*T and 0 <= r < p*p and form(r,1,side) % (p*p) == 0
        hits = tight = wide = 0
        for n in range(X+1, 2*X+1):
            points = [(n*r % (p*p), p) for p,r in roots]
            hits += sum(13*X < m <= 14*X and gcd(m,n) == 1 for m,p in points)
            tight += pairs(points, 14*X, T*T, X == 8)
            wide += pairs(points, 14*isqrt(X**3), T*T, X == 8)
        assert hits*hits <= X*(tight+8*hits) and tight <= wide
        if X <= 16:
            assert hits == sum(form(m,n,side) % (p*p) == 0
                               for n in range(X+1, 2*X+1)
                               for m in range(13*X+1, 14*X+1) if gcd(m,n) == 1
                               for p in set(p for p,r in roots))
        print(X,T,side,len(roots),hits,tight,wide)

# Actual square hits from C14.128 in a different box.
for side,m,n,p in [(2,1308,67,2423), (1,1740,289,8389), (2,984,145,8627)]:
    r = m*pow(n,-1,p*p) % (p*p)
    assert gcd(m,n) == 1 and n*r % (p*p) == m and form(r,1,side) % (p*p) == 0
print("Three external square controls passed")
