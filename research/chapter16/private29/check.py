"""Exact cut and wire inequalities for a unit ternary hexagon."""
from itertools import product
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
from research.chapter16.polygon26.check import rank, response, valuation


def verify_ranks():
    data = {w: bytes(response(w)) for w in map("".join, product("012", repeat=6))}
    for k, ranks in [
        (1, [3]*6), (2, [9]*6), (3, [27,27,27,26,22,23]),
        (4, [39,44,28,33,37,46]), (5, [33,28,33,33,33,33])
    ]:
        assert [rank(data, 2, 14, i, k) for i in range(6)] == ranks
        print('cyclic', k, *ranks)
    for i in range(3):
        order = [i,i+3]+[j for j in range(6) if j%3 != i]
        permuted = {"".join(w[j] for j in order): row for w, row in data.items()}
        assert rank(permuted, 2, 14, 0, 2) == 9
    print('antipodal', 9, 9, 9)


def splits(a, b, r, u):
    # x,y,z,w,t,l in the four-region notation, including all empty products.
    for shared in range(1, min(a,b)+1):
        if a%shared or b%shared:
            continue
        for t in range(1, shared+1):
            if shared%t:
                continue
            ell = shared//t
            for x in range(1, a//shared+1):
                if a%(x*shared):
                    continue
                z = a//(x*shared)
                for y in range(1, b//shared+1):
                    if b%(y*shared):
                        continue
                    w = b//(y*shared)
                    if x*y*t >= r and z*w*t >= u and min(y*z, x*w)*ell >= 27//r:
                        yield x,y,z,w,t,ell


def verify_shared():
    # Configurations of the adjacent deficient triples 561 and 612.
    common = [s for s in splits(24,24,9,37) if s[4]*s[5]%2 == 0]
    assert sorted(common) == [(2,3,6,4,2,1), (3,2,4,6,2,1)]
    print('common two', *common)
    for r in (3,9):
        for b in (22,26,28,32):
            for x,y,z,w,t,ell in splits(24,b,r,28):
                assert y >= 2 and w >= 3
        for a, b, p, u in [(22,33,11,28), (23,23,23,28), (25,25,5,28),
                           (26,26,13,28), (28,28,7,33)]:
            assert all(t*ell % p for x,y,z,w,t,ell in splits(a,b,r,u))
    print('other intersections passed')


def surcharge(p, axis):
    # Upper bound for 500 times the surcharge on a triple cut.
    if p == 22:
        return -95
    if p == 23:
        return -75
    if p == 24:
        assert axis != 'C'
        return -54
    if p == 25:
        return -36
    if p == 26:
        return -18
    if p == 28:
        return 38-23
    if p == 30:
        return 38+9
    if p == 32:
        return 2*38
    if p == 33:
        return 0
    return generic(p)


def generic(p):
    return sum(valuation(prime,p)*q for prime,q in
               [(2,38), (5,28), (7,80), (11,95), (13,18), (23,75)])


def verify_prices():
    for axis, low in zip('ABC', (22,23,26)):
        for k in (0,1,3):
            for p in range(low if k == 3 else 3**k, 125):
                q = surcharge(p, axis) if k == 3 else generic(p)
                assert p**500 * 3**max(0,-q) >= 3**(500*k+max(0,q)), (axis,k,p,q)
    assert 125**3 > 27**4
    for p in (2,5,7,11,13,23):
        assert p**500 >= 3**(4*generic(p))
    # Largest signed sum squared is 4 + 2*a*h + b*h^2.
    for prices, denominator in [((-27,38,19),250), ((-18,9,28),500), ((-23,-23,80),500)]:
        x,y,z = prices
        a = -(2*x+y+z)
        b = ((2*x+y+z)**2 + 3*(y-z)**2)//4
        assert 2*a*denominator + b < 0
        print('norm', *prices, 2*a, b)
    print('prices passed')


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Enable assertions')
    verify_ranks()
    verify_shared()
    verify_prices()
