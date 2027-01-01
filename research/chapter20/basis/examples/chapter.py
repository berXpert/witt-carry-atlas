"""Chapter 20 one-step partner controls, independent of the basis search.

At width w encode x by exactly w low-first ternary digits. The two local
orders (d,e) of the chapter polynomial at 0 and 1 change to (D,E) after
appending 1. Store f[x] = [d*E == e*D]. The modular partner test at (i,j)
is f[i*j % 3**w]. For the ordinary minimum-width-four control we instead
read the existing 7000.csv, which retains the higher trits of i*j.

This implementation follows the integral ghost recurrence in
../replay/census.cpp, with plain polynomial convolution and no special
last-digit formulas. Precomputation belongs outside the model timers.
"""
from functools import lru_cache
from operator import index
from pathlib import Path

import numpy as np


_WIDTHS = {3**w: w for w in range(4, 9)}
_DATA = Path(__file__).resolve().parents[2] / "data"


def _orders(width, place):
    """Return first nonzero trit indices before and after a stop.

    H_j starts at t**(3**j) + 1 - (t+1)**(3**j), t = place + u.
    After consuming lower digits, H_i/3**i modulo 3 gives the response at
    level i. To append x, subtract 3**i times the difference between
    (H_i/3**i+x)**(3**(j-i)) and x**(3**(j-i)) from each higher H_j.
    Working modulo 3**(width+3) retains the last response trit, since a
    division by 3**i inside this update is followed by scaling by 3**i.
    """
    n = 3**width
    top = width + 2
    modulus = 3**(top+1)
    out = np.full((2,n), -1, dtype=np.int64)

    def cube(f, m):
        # After each multiplication discard powers of u above the cutoff.
        # Even the largest coefficient is <= 1024*(3**11-1)**2 < 2**63.
        square = np.convolve(f, f)[:len(f)] % m
        return np.convolve(square, f)[:len(f)] % m

    def response(h, q):
        if np.any(h[0] % q):
            raise ArithmeticError("ghost division was not exact")
        return h[0] // q

    def step(h, level, digit):
        q = 3**level
        m = modulus // q
        y = response(h,q)
        y[0] = (y[0]+digit) % m
        z = digit
        rest = []
        for hj in h[1:]:
            y = cube(y, m)
            z = z**3 % m
            item = hj - q*y
            item[0] += q*z
            rest.append(item % modulus)
        return rest

    def visit(h, level, code):
        if level == width+1:
            for k, state in enumerate((h, step(h, level, 1))):
                nz = np.flatnonzero(response(state, 3**(level+k)) % 3)
                if nz.size:
                    out[k,code] = nz[0]
            return
        for digit in range(3):
            child = code + digit*3**(level-1)
            if pending is None or child in pending[level]:
                visit(step(h,level,digit), level+1, child)

    pending = None
    for terms in (64,128,256,512,1024):
        a = np.zeros(terms, dtype=np.int64)
        a[:2] = place, 1
        b = a.copy()
        b[0] += 1
        h = []
        for _ in range(top):
            a, b = cube(a, modulus), cube(b, modulus)
            value = a-b
            value[0] += 1
            h.append(value % modulus)
        visit(h, 1, 0)
        missing = np.flatnonzero(np.any(out < 0, axis=0))
        if not missing.size:
            return out
        # Recompute only ancestors of unresolved addresses. A detected
        # leading coefficient is independent of all higher coefficients.
        pending = [set((missing % 3**i).tolist()) for i in range(width+1)]
    raise ArithmeticError("orders unresolved at 1024 local coefficients")


@lru_cache(maxsize=len(_WIDTHS))
def _bits(width):
    d, D = _orders(width, 0)
    e, E = _orders(width, 1)
    return (d*E == e*D).astype(np.uint8)


def table(n):
    """Return n binary pass values in residue order, without building the matrix."""
    n = index(n)
    if n not in _WIDTHS:
        raise ValueError("use a power of three from 81 through 6561")
    return _bits(_WIDTHS[n]).copy()


def _rows(bits):
    """Contiguous blocks of <= 262144 binary entries for the reference actions."""
    n = len(bits)
    ids = np.arange(n, dtype=np.int64)
    rows = max(1, 262144//n)
    for start in range(0, n, rows):
        batch = slice(start, min(start+rows,n))
        addresses = ids[batch,None]*ids
        addresses %= n
        yield batch, bits[addresses]


def partner(n, *, ordinary=False):
    """Construct a dense float64 control only for benchmarks that need it."""
    n = index(n)
    if ordinary:
        if n != 81:
            raise ValueError("ordinary control is only available at 81")
        return np.loadtxt(_DATA / "7000.csv", dtype=np.float64, delimiter=",")
    bits = table(n)
    out = np.empty((n,n), dtype=np.float64)
    for rows, block in _rows(bits):
        out[rows] = block
    return out


def action(n, x):
    """Direct float64 modular reference without retaining a square matrix."""
    n = index(n)
    v = np.asarray(x, dtype=np.float64)
    if v.shape != (n,):
        raise ValueError("one value per column required")
    bits = table(n)
    out = np.empty(n, dtype=np.float64)
    for rows, block in _rows(bits):
        out[rows] = block.astype(np.float64) @ v
    return out
