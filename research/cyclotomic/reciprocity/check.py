"""Exact algebra checks and arithmetic targets for the local Kato derivative."""
from fractions import Fraction as Q
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from heights.bernardi import P_POINT, Q_POINT, add, evaluate, log_unit
from unit.check import heights, unit_log


def mul(a, b):
    """Q[alpha], alpha^2=-3."""
    return a[0]*b[0]-3*a[1]*b[1], a[1]*b[0]+a[0]*b[1]


def factors():
    # (1-1/alpha)^2 * (R1-alpha*R2) = (ell^2/3)*(R+ + alpha R-).
    e = (Q(1), Q(1, 3))
    e_bar = (e[0], -e[1])
    assert mul(e, e_bar) == (Q(4, 3), 0)
    for x, y in [(1, 0), (0, 1)]:
        assert mul(mul(e, e), (x, -y)) == (Q(2*x+6*y, 3), Q(2*x-2*y, 3))
    for n in range(1, 11):
        N = 3**n
        D = [-j for j in range(N)]
        assert all(D[j-1]-D[j] == 1-N*(j == 0) for j in range(N))


def target(M27, l3sq, ell3, m):
    # (8 M / (3 ell log_E(P)))^2
    return 64 * M27**2 * pow(l3sq*ell3**2, -1, m) % m


def main():
    if not __debug__:
        raise RuntimeError("assertions required")
    factors()
    print("Euler identities and cyclic derivatives for n=1..10 passed")
    # Independent of any L-function input. Compare two existing height methods.
    p, q = P_POINT, Q_POINT
    vals = [evaluate(s, 4)[:2] for s in (p, q, add(p, q))]
    (l, a), (t, b), (_, c) = vals
    M = b*l*l - (c-a-b)*t*l + a*t*t
    ell = log_unit(Q(4))
    assert M % 81 in (27, 54) and ell % 9 == 3 and l % 9 == 6
    W = target(M//27, (l//3)**2, ell//3, 3**10)
    (a, x), (b, y), (c, z) = [heights(s[0]) for s in (p, q, add(p, q))]
    m = 3**7
    cross = (b*x + a*y - (c-a-b)*(z-x-y)*pow(2, -1, m)) % m
    assert cross == (M//27) % m
    assert target(cross, x, unit_log(4, 3*m)//3, m) == W % m
    print("n 3^n predicted_square")
    for n in range(1, 11):
        print(n, 3**n, W % 3**n)


if __name__ == "__main__":
    main()
