"""Small numerical Fourier sums checked against integer collision counts."""
from collections import Counter
from math import isqrt, pi
from cmath import exp

if not __debug__:
    raise RuntimeError("assertions required")


def octic(m, n, side):
    if side == 0:
        return 27*m**8 - 18*m**4*n**4 + 24*m*m*n**6 - n**8
    return 243*m**8 - 648*m**6*n*n + 54*m**4*n**4 - n**8


def test(vals, T):
    primes = [p for p in range(T+1, 2*T+1)
              if all(p%i for i in range(2, isqrt(p)+1))]
    energy = hits = 0
    for p in primes:
        q = p*p
        z = [exp(2j*pi*i/q) for i in range(q)]
        counts = Counter(n % q for n in vals)
        exact = sum(v*v for v in counts.values())
        energy += exact
        hits += counts[0]
        coeff = [sum(z[r*n % q]*v for n,v in counts.items())
                 for r in range(q)]
        assert abs(sum(abs(c)**2 for c in coeff)/q - exact) < 1e-7
        assert abs(sum(coeff)/q-counts[0]) < 1e-8
        # Disjoint intervals, with nonunits removed.
        blocks = [range(i*p+1, i*p+1+isqrt(p)) for i in range(1, p, 3)]
        actual = sum(coeff[r] for block in blocks for r in block)/q
        full = 0j
        for n in vals:
            c = min(n%q, (-n)%q)
            phase = z[n%q]
            part = sum(z[n*b.start%q]*(1-z[n*len(b)%q])/(1-phase)
                       if c else len(b) for b in blocks)/q
            assert abs(part) <= min(sum(map(len,blocks))/q,
                                    len(blocks)/(2*c) if c else 1)+1e-8
            full += part
        assert abs(actual-full) < 1e-7
    equal = sum(v*v for v in Counter(vals).values())
    assert max(vals)-min(vals) < T**4
    assert len(primes)*equal <= energy <= len(primes)*equal+len(vals)**2-equal
    print(T, len(vals), len(primes), hits, len(primes)*equal, energy)


print('T inputs primes hits diagonal total')
for side in range(2):
    base = octic(6,1,side)
    # Scale to small moduli by taking nearby values on a single slope.
    test([base+c for c in (-3,-1,0,0,2,7)], 31)
test([53**2*28+c for c in (-2,0,1,3,53**2)],42)
