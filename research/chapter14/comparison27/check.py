"""C14.183. Finite identities and power margins only, not a prime count."""
from fractions import Fraction as F
from itertools import product
from math import gcd

if not __debug__:
    raise RuntimeError('assertions required')

# New rows in the order 2,3,4, with the coordinate of the earlier lift.
hits = 0
for a, b, d, c, e, f in product(range(3), repeat=6):
    if a*f and not (b or d):
        hits += 1
        assert (a*f-b*e+c*d) % 3
assert F(hits, 729) == F(4, 81)

# Counts of trit translations at a fixed Tate line, up to common scaling.
for k in (1, 2):
    data = list(product(range(3), repeat=2*k))
    assert sum(not any(row[::2]) for row in data) == 3**k
assert 17**4 < 100000
assert F(32, 64) - F(3, 4) == -F(1, 4)

# Check the line, origin, copy and residue-mass identities on small primes.
for p in (5, 7, 13, 17, 19, 29, 31, 37, 41, 43, 47):
    def A(m,n):
        return 27*m**8-18*m**4*n**4+24*m**2*n**6-n**8

    def B(m,n):
        return 243*m**8-648*m**6*n**2+54*m**4*n**4-n**8

    roots = [{s for s in range(p) if f(s,1)%p == 0} for f in (A,B)]
    assert not roots[0] & roots[1]
    assert {pow(3*s,-1,p) for s in roots[0]} == roots[1]
    union = roots[0] | roots[1]
    count = 0
    for m,n in product(range(p),repeat=2):
        origin = not (m or n)
        lines = sum((m-s*n)%p == 0 for s in union)
        assert lines+(1-len(union))*origin == (A(m,n)*B(m,n)%p == 0)
        count += A(m,n)*B(m,n)%p == 0
    assert count == 1+(p-1)*len(union)
    for s in union:
        lifts = sum(A(s+j*p,1)*B(s+j*p,1)%(p*p) != 0 for j in range(p))
        assert lifts == p-1
        assert F(p*(p-1)*lifts,p**4) == (1-F(1,p))**2/p

primes = [37,41,43,47]
g = {p:F(1+2*(p-1),p*p) for p in primes}
divs = [1]
for p in primes:
    divs += [p*d for d in divs]
for u in divs:
    exact = F(1)
    for p in primes:
        if u%p == 0:
            exact *= g[p]
    total = F(0)
    for d in divs:
        if gcd(d,u) == u:
            h = F(1)
            for p in primes:
                h *= g[p] if d%p == 0 else 1-g[p]
            total += h
    assert total == exact

tau,v,u,mu = F(5,8),7,2,13
assert tau*v > F('4.3') and 1/tau < u < v
assert 2*tau*mu > 16 and 2*tau < F('1.26')
assert F('0.28') < F(2,v)
ends = [F(160+2*i,1000) for i in range(5)]
assert ends[-1] < F('0.28')
B = F('1.26')+4*ends[-1]
Y = 2-4*F(1,2000)
assert B == F('1.932') and Y == F('1.998')
assert F('0.003')+(B-Y)/2 < -F('0.02')
assert F('1.881')+F('0.02') < 2
assert 8-2*ends[-1]-F(1,2000) > F('7.66')
assert 8-2*ends[0] < 2*F('3.841') < F('7.66')*2
assert 6 < F('7.66')
print('Four-entry event', hits, 'of 729')
print('Maximum combined modulus exponent', B, 'minimum area exponent', Y)
print('Sieve parameter', tau*v, 'tail cutoff exponent', F(2,v))
