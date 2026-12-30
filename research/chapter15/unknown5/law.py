"""First difference of H at a fixed placement. Digit 1 means positive."""
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from recheck.branches import restart_extra
from terminal4.law import signed_offset as sign_head
from width5.check import signed_offset as early_head


def triple(h, j):
    """Recover the state from the two Cycle 4 sign heads."""
    assert j >= 3 and j % 3 == 0
    r = 2*3**(h+j)
    delta = (6*3**h+restart_extra(h))*3**(j//3-1)
    sigma = 1 if h == 1 or h%3 == 0 else -1
    A, neg_u = sign_head(h, j+1)
    B, neg_rho = sign_head(h, j+2)
    p, t = A+2*r, B-2*r
    C, D = 5*r-3*delta+t, 5*r+3*delta+t
    assert sign_head(h, j)[0] < A < B < p < C < D < 7*r
    return A, B, p, C, D, -neg_u, -neg_rho, sigma


def signed_offset(h, v, b, w, c):
    """Return (6n-2, ±1) for H(h,v,b) minus H(h,w,c), distinct stops."""
    assert min(h, v, w) >= 1 and b in (1, 2) and c in (1, 2)
    if v == w:
        assert b != c
        m, eta = sign_head(h, v)
        return m, eta if b == 1 else -eta
    if w < v:
        m, eta = signed_offset(h, w, c, v, b)
        return m, -eta
    if v < 3:
        return early_head(h, v, b, w, c)
    j = v-v%3
    A, B, p, C, D, u, rho, sigma = triple(h, j)
    if v == j:
        if b == 2:
            m, eta = sign_head(h, j)
            return m, -eta
        return A, u if (w, c) == (j+1, 2) else -u
    if v == j+1:
        if b == 2:
            return A, u
        if (w, c) == (j+2, 2):
            return D, sigma*rho
        if (w, c) == (j+3, 2):
            return p, u
        return B, rho
    if (w, c) == (j+3, 2):
        return (B, -rho) if b == 1 else (p, u)
    return (C, sigma*rho) if b == 1 else (B, rho)


def contact(h, v, b, w, c):
    m, eta = signed_offset(h, v, b, w, c)
    assert m > 0 and m%6 == 4
    return (m+2)//6, eta%3


def depth(h, v, b, cap=None):
    """Largest contact degree against any other stop at h."""
    if cap is not None and h+v > cap:
        raise ValueError('level exceeds cap')
    last = v+3 if cap is None else min(cap-h, v+3)
    # For w >= v+3 both signs give the same result as at v+3.
    return max(contact(h, v, b, w, c)[0]
               for w in range(1, last+1) for c in (1, 2) if (w, c) != (v, b))
