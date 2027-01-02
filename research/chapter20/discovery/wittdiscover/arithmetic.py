"""Small arithmetic tables, discovered from values on representative pairs."""
from dataclasses import dataclass
from math import gcd

import numpy as np


def _power_of_three(n):
    while n % 3 == 0:
        n //= 3
    return n == 1


def _representatives(n, sign, symmetric):
    yield 0, 0
    d = 1
    while d < n:
        q = n//d
        for t in range(q):
            if symmetric and sign == 1 and t % 3 and t > pow(t, -1, q):
                continue
            yield d, t*d
            if not symmetric and t % 3 == 0:
                yield t*d, d
        d *= 3


def _canonical(n, x, y, sign, symmetric):
    if x == y == 0:
        return 0, 0
    d = gcd(x, y, n)
    x, y, q = x//d, y//d, n//d
    flip = x % 3 == 0
    if flip:
        x, y = y, x
    t = y * (x if sign == -1 else pow(x, -1, q)) % q
    if symmetric:
        if sign == 1 and t % 3:
            t = min(t, pow(t, -1, q))
        return d, t*d
    return (t*d, d) if flip else (d, t*d)


@dataclass(frozen=True)
class Arithmetic:
    """M[i,j] = f(i*j mod n), f(i*j), f(i+j) or f(i-j) mod n."""
    n: int
    kind: str
    values: object

    @property
    def shape(self):
        return self.n, self.n

    @property
    def slots(self):
        return len(self.values) * (2 if self.kind == "integer-product" else 1)

    @property
    def T(self):
        if self.kind == "difference":
            return Arithmetic(self.n, self.kind, tuple(self.values[-i] for i in range(self.n)))
        return self

    def __getitem__(self, ij):
        i, j = ij
        if self.kind == "modular-product":
            return self.values[i*j % self.n]
        if self.kind == "integer-product":
            return self.values[i*j]
        return self.values[(i-j if self.kind == "difference" else i+j) % self.n]

    def __matmul__(self, v):
        return np.array([sum(self[i, j]*w for j, w in enumerate(v))
                         for i in range(self.n)], dtype=object)

    def compose(self, other):
        if self.kind == "modular-product" and _power_of_three(self.n):
            return _orbit_product(self, other)
        if (self.kind in ("difference", "sum") and isinstance(other, Arithmetic)
                and other.kind in ("difference", "sum")):
            kind = "difference" if self.kind == other.kind else "sum"
            return Arithmetic(self.n, kind, tuple(
                sum(self[i, j]*other[j, 0] for j in range(self.n)) for i in range(self.n)))
        return NotImplemented


@dataclass(frozen=True)
class Orbit:
    """Invariant under (x,y) -> (u*x, u**sign*y) for all units mod 3**m."""
    n: int
    sign: int
    symmetric: bool
    values: dict
    kind = "unit-orbit"

    @property
    def shape(self):
        return self.n, self.n

    @property
    def slots(self):
        return 3*len(self.values)

    def __getitem__(self, ij):
        return self.values[_canonical(self.n, *ij, self.sign, self.symmetric)]

    @property
    def T(self):
        if self.symmetric:
            return self
        return Orbit(self.n, self.sign, False, {(i,j): self[j,i] for i,j in self.values})

    def __matmul__(self, v):
        return np.array([sum(self[i, j]*w for j, w in enumerate(v))
                         for i in range(self.n)], dtype=object)

    def compose(self, other):
        return _orbit_product(self, other)


def _modular_pair(a, b, symmetric):
    """Fold a modular product down to one exact dot per simultaneous-unit orbit.

    At representative (d,d*t), all terms repeat with period q=n/d.
    Pack at most 65536 indices at a time. The same formula works for the
    reversed nonunit representatives by swapping a and b.
    """
    n = a.n
    u, v = a.values, b.values
    x, y = max(map(abs,u)), max(map(abs,v))
    dtype = np.int64 if max(x, y, n*x*y) < 2**63 else object
    u, v = np.asarray(u, dtype=dtype), np.asarray(v, dtype=dtype)
    out = {(0,0): n*a.values[0]*b.values[0]}
    d = 1
    while d < n:
        q = n // d
        stride = max(1, 65536//q)
        k = np.arange(q, dtype=np.int64)
        choices = [t for t in range(q) if not symmetric or t%3 == 0 or t <= pow(t,-1,q)]
        for reverse in range(1 if symmetric else 2):
            left, right = (v[::d], u[::d]) if reverse else (u[::d], v[::d])
            ratios = range(0,q,3) if reverse else choices
            for start in range(0,len(ratios),stride):
                batch = ratios[start:start+stride]
                ix = (np.asarray(batch,dtype=np.int64)[:,None]*k) % q
                values = right[ix] @ left
                for t, value in zip(batch, values):
                    p = (d*t,d) if reverse else (d,d*t)
                    out[p] = d*int(value)
        d *= 3
    return Orbit(n, 1, symmetric, out)


def _orbit_product(a, b):
    def sign(x):
        if isinstance(x, Orbit):
            return x.sign
        if isinstance(x, Arithmetic) and x.kind == "modular-product":
            return -1
        return 0

    s = sign(a) * sign(b)
    if not s:
        return NotImplemented
    symmetric = a == b and a.T is a
    if isinstance(a, Arithmetic) and isinstance(b, Arithmetic):
        return _modular_pair(a,b,symmetric)
    pairs = _representatives(a.n, s, symmetric)
    values = {(i,j): sum(a[i,k] * b[k,j] for k in range(a.n)) for i,j in pairs}
    return Orbit(a.n, s, symmetric, values)


def proposals(n, get, pairs, remaining):
    """Cheap necessary conditions first, then one entry per equivalence class."""
    if n > 100000 or n > remaining:
        return
    if all(get(i, j) == get(1, i*j % n) for i, j in pairs):
        yield Arithmetic(n, "modular-product", tuple(get(1, j) for j in range(n)))
    for kind, s in (("difference", -1), ("sum", 1)):
        if all(get(i, j) == get((i + s*j) % n, 0) for i, j in pairs):
            yield Arithmetic(n, kind, tuple(get(i, 0) for i in range(n)))
    if _power_of_three(n):
        for sign in (1, -1):
            for symmetric in (True, False):
                if all(get(i, j) == get(*_canonical(n, i, j, sign, symmetric))
                       for i, j in pairs):
                    values = {p: get(*p) for p in _representatives(n, sign, symmetric)}
                    yield Orbit(n, sign, symmetric, values)
    # Moving a small factor between the row and column preserves their product.
    if n <= 1024 and all(get(i,j) == get(j,i) and
                         get(2*(i//2), j//2) == get(i//2, 2*(j//2)) for i, j in pairs):
        table = {}
        for i in range(n):
            for j in range(i+1):
                if i*j not in table:
                    table[i*j] = get(i,j)
        yield Arithmetic(n, "integer-product", table)
