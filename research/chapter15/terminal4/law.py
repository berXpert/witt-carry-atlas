"""First coefficient of H(digit 1) - H(digit 2), in z = s^2."""
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from derivative.check import upstream
from recheck.branches import restart_extra


def signed_offset(h, v):
    """Return m = 6n-2 and a sign in {1,-1}. No word coefficients used."""
    assert h >= 1 and v >= 1
    a, B, E = upstream(h), 2*3**h, restart_extra(h)
    alpha = (-1)**((h-1)//3)
    extra = B//2+3**((h+1)//3+1) if h%3 == 2 else 0
    q = 2*B-a+2+extra
    if v == 1:
        if h <= 3:
            return ((34, -1), (100, -1), (214, 1))[h-1]
        return (a+3*B if h%3 == 1 else 4*B+q), alpha
    if v == 2:
        return (28, -1) if h == 2 else (a+B, alpha)
    m = 214 if h == 3 else 4*B+q-E
    eta = -1 if h == 1 else alpha
    if v == 3:
        return m, eta
    # Start at j=3 and step in triples. u and rho are the leading
    # trits of U_j and F_j. sigma is the leading trit of Y_j.
    sigma = 1 if h == 1 or h%3 == 0 else -1
    rho = -sigma*eta
    u = rho if h > 1 else -1
    r, p, delta, t = 27*B, a+85*B+E, 3*B+E, 18*B-E+m
    for j in range(3, v, 3):
        assert 0 < p-3*r-delta < t < r and 0 < 3*delta < r
        if v == j+1:
            return p-2*r, -u
        if v <= j+3:
            return 2*r+t, -rho
        p, t = p+81*r+3*delta, 23*r-3*delta+t
        r, delta = 27*r, 3*delta
        u, rho = sigma*u, sigma*rho
    raise AssertionError('unreachable')


def contact(h, v):
    m, sign = signed_offset(h, v)
    assert m > 0 and m%6 == 4
    return (m+2)//6, sign%3


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('enable assertions')
    print('k h v n trit')
    for k in range(2, 14):
        for h in range(1, k):
            print(k, h, k-h, *contact(h, k-h))
