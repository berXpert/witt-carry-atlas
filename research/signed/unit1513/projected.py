"""Project the E1513 lift onto the raw Bernardi determinant."""
from functools import lru_cache
from pathlib import Path
import sys

research = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(research / "signed/atlas"))
sys.path.insert(0, str(research / "cyclotomic"))
from audit import kernel
from independent.lift import moments, pieces


N = 81
K = 70


def projected():
    D, terms = kernel(1513)
    assert D == 1513 and dict(terms)[3] == 1
    n = N
    reps, index, x, y = moments(n)
    m = 3**n
    den = pow(D, -1, m)
    factors = []
    for k in range(1, 2*n+1):
        p = 1
        while k % (3*p) == 0:
            p *= 3
        factors.append((p, (-1)**(k+1)*pow(k//p, -1, m)))

    @lru_cache(maxsize=4096)
    def expansion(r, stop):
        assert r % 3 == 0
        return [(pow(r, j, m*p)//p)*v % m
                for j, (p, v) in enumerate(factors[:stop], 1)]

    def log3(v):
        r = (v if v % 3 == 1 else -v)-1
        return sum(expansion(r % m, 2*n)) % m

    total = 0
    diagonal = [(a+b) % m for a, b in zip(x,y)]
    width = ((n+1)*m**2).bit_length()
    mask = (1 << width)-1
    assert (n+1)*m**2 <= mask
    for u, chi in terms:
        for j in range(3):
            if (u*den+j) % 3 == 0:
                continue
            for sign, key, (a,b,c,d) in pieces((u,1,D,0), j, reps):
                inv = pow(a, -1, m)
                v = (u*den+b*inv) % m
                r = (d*D+u*c)*pow(b*D+u*a, -1, m) % m
                t = c*inv % m
                # Pack nonnegative log coefficients. The square has no inter-block carries.
                packed = log3(v)
                for i, (s, h) in enumerate(zip(expansion(r,n), expansion(t,n)), 1):
                    packed += ((s-h) % m) << (width*i)
                square = packed*packed
                off = index[key]
                for i in range(off, off+n+1):
                    w, rem = divmod(square & mask, 9)
                    assert rem == 0
                    total -= sign*chi*w*diagonal[i]
                    square >>= width

    return total % (3**K)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("assertions required")
    print("projected sum mod 3^%d =" % K, projected())
