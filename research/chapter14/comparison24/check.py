"""Exact checks for the conditional Selberg bound and parity identities."""
from fractions import Fraction
from itertools import product
from math import prod

if not __debug__:
    raise RuntimeError("assertions required")


def subsets(items):
    return [frozenset(p for p, flag in zip(items, bits) if flag)
            for bits in product((0, 1), repeat=len(items))]


def rate(p):
    roots = sum(((27*x**8-18*x**4+24*x**2-1) *
                 (243*x**8-648*x**6+54*x**4-1)) % p == 0 for x in range(p))
    return Fraction(1+(p-1)*roots, p*p)


primes = {47, 59, 61, 71, 83, 89}
g = {p: rate(p) for p in primes}


def mass(d, pool):
    return prod(g[p] if p in d else 1-g[p] for p in pool)


def b(d):
    return prod(g[p]/(1-g[p]) for p in d)


tests = 0
for selected in subsets(primes):
    pool = primes-selected
    copies = subsets(selected)
    assert sum(mass(d, selected) for d in copies) == 1
    for u in copies:
        assert sum(mass(d, selected) for d in copies if u <= d) == prod(g[p] for p in u)
    for R in (83, 3200, 500000):
        active = [e for e in subsets(pool) if prod(e) <= R]
        B = sum(map(b, active))
        full = sum(b(e) for e in subsets(primes) if prod(e) <= R)
        assert full*mass(set(), selected) <= B <= full
        coeff = {l: (-1)**len(l)*sum(b(e) for e in active if l <= e) /
                 (B*prod(g[p] for p in l)) for l in active}
        assert coeff[frozenset()] == 1 and max(map(abs, coeff.values())) == 1
        assert sum(mass(a, pool)*sum(c for l, c in coeff.items() if l <= a)**2
                   for a in subsets(pool)) == 1/B
        tests += 1
print("Selberg models", tests)


def sides():
    for ones, twos, threes, fours in product(range(13), range(3), range(2), range(2)):
        repeated = 2*twos+3*threes+4*fours
        if repeated > 4 or ones+repeated >= 12 or ones+twos+fours == 0:
            continue
        yield [1]*ones+[2]*twos+[3]*threes+[4]*fours


basic = refined = 0
states = set()
for a, bside in product(sides(), repeat=2):
    tail = a+bside
    if sum(tail) > 12:
        continue
    k = len(tail)-2
    lam = (-1)**sum(tail)
    even_exp = sum(e % 2 == 0 for e in tail)
    assert (-1)**k == lam*(-1)**even_exp
    basic += 1
    if any(sum(e for e in side if e >= 2) >= 4 for side in (a, bside)):
        continue
    refined += 1
    da, db = a.count(2), bside.count(2)
    ta, tb = a.count(3), bside.count(3)
    states.add((da+2*ta, db+2*tb))
    assert k == sum(tail)-2-da-db-2*(ta+tb)
    assert (-1)**k == lam*(1-2*da)*(1-2*db)
assert len(states) == 9
print("formal exponent patterns", basic, refined, "side states", len(states))
