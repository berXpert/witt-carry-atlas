"""Top binomial coefficients and one directly sampled scalar minor."""
from itertools import permutations
from math import comb, factorial
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'growth26'))
from check import N, coefficients


def trits(c, j):
    return [c // 3**b % 3 for b in range(j)]


def pattern(j):
    K = 3**j
    h = []
    for c in range(K-1):
        a = trits(c, j)
        r = next(i for i, x in enumerate(a, 1) if x != 2)
        h.append(2*r + 3*c - sum(a))
    assert h == sorted(set(h))
    assert h[:2] == [2, 4] and h[-1] == 3*K-2*j-3
    assert 2*sum(h) == 3*K*(K-1)-2*j*K
    d = j+1
    W = [0, 3**d-1]
    for e in h[2:]:
        W.append(sum(2*(3**p-1) for p in range(d+1,d+1+e//2)))
        d += e//2
    D = sum(h) + sum(W)
    assert d == j + sum(h)//2 - 2
    assert D == 5 + 3**(d+1) - 2*3**(j+1)
    assert max(h) + max(W) <= D-2
    return d, h, W, D


def multi(parts):
    """Multinomial coefficient modulo three, by base-three digits."""
    coeff = 1
    while any(parts):
        digits = [x%3 for x in parts]
        if sum(digits) > 2:
            return 0
        if digits.count(1) == 2:
            coeff = 2*coeff%3
        parts = [x//3 for x in parts]
    return coeff


def top(j):
    d, h, W, D = pattern(j)
    nonzero = []
    for perm in permutations(range(len(h))):
        coeff = multi([h[c]+W[b] for c,b in enumerate(perm)])
        if coeff:
            nonzero.append((perm,coeff))
    ident = tuple(range(len(h)))
    assert nonzero == [(ident,1), ((1,0)+ident[2:],2)]
    print("j", j, "d", d, "D", D, "n_min", d+2*D-1,
          "permutations", factorial(len(h)), "survivors", nonzero)


def actual():
    # Differentiate in t by discrete differences after measuring the two
    # suffix columns of f_(36-t). No binomial recurrence generates entries.
    assert N == 35
    get = coefficients(1)
    values = []
    for t in range(6,21):
        i = N+1-t
        w = sum(2*4**(b-1) for b in range(1,i))
        a, b = get(N+1,2,w), get(N+1,10,w-4)
        c, d = get(N+1,4,w-1), get(N+1,12,w-5)
        values.append((a*d-b*c)%3)
    head = sum((-1)**(14-t)*comb(14,t)*v for t,v in enumerate(values)) % 3
    assert head == 1
    print("n", N, "j 1 t 6..20 determinants", values, "difference 14", head)


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit("Enable assertions")
    top(1)
    top(2)
    actual()
