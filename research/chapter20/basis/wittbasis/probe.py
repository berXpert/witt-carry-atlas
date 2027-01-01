"""Learn an affine cycle basis from a deterministic real entry function."""
from dataclasses import dataclass
from operator import index
from random import Random, SystemRandom
from typing import Optional

import numpy as np

from .cycles import Cyclic, Layout
from .symmetry import affine, _cost


@dataclass(frozen=True)
class Probe:
    plan: Optional[Cyclic]
    fit_queries: int
    checked: int
    reason: str = ""
    witness: Optional[tuple] = None

    @property
    def queries(self):
        return self.fit_queries + self.checked


class _Limit(Exception):
    pass


def probe(entry, n, *, checks=512, budget=None, seed=None):
    """Fit one candidate, freeze it and test on distinct unseen coordinates.

    Unlike dense discovery this searches only small affine permutations.
    Exact comparisons are on the original values, before Fourier roundoff.
    A partial check cannot certify unobserved entries or the product error.
    """
    n, checks = index(n), index(checks)
    budget = min(n*n, index(budget) if budget is not None else 8*n+4096)
    if not 2 <= n <= 100000 or checks < 1 or budget < 1:
        raise ValueError("expected side 2..100000 and positive budget and checks")
    limit = budget if budget == n*n else budget-checks
    if limit < 1:
        return Probe(None,0,0,"budget")
    seen = {}

    def read(i,j):
        value = entry(int(i),int(j))
        if isinstance(value, (int,np.integer)) and abs(int(value)) > 2**53:
            raise ValueError("integer too large for float64")
        value = float(value)
        if not np.isfinite(value):
            raise ValueError("nonfinite entry")
        return value

    def get(i,j):
        if (i,j) not in seen:
            if len(seen) >= limit:
                raise _Limit
            seen[i,j] = read(i,j)
        return seen[i,j]

    def find():
        rng = SystemRandom() if seed is None else Random(index(seed))
        ids = np.arange(n)
        pairs = [(0,0),(0,1),(1,1),(1,0),(n-1,n-1)]
        for _ in range(48):
            i = rng.randrange(n)
            pairs.extend(((i,rng.randrange(n)), (i,i), (1,i)))
        if len({get(i,j) for i,j in pairs}) == 1:
            return None
        best, score = None, min(8*n+1, n*n)
        for p, label in affine(ids):
            inv = np.empty_like(p)
            inv[p] = ids
            for sign,q in ((1,p),(-1,inv)):
                if all(get(i,j) == get(int(p[i]),int(q[j])) for i,j in pairs):
                    cost = _cost(p)
                    if cost < score:
                        best, score = (p.copy(),sign,label), cost
                    break
            if score == n:
                break
        if best is None:
            return None
        p, sign, label = best
        layout = Layout(p)
        if len(layout.cycles) > 128:
            return None
        waves = {}
        for k, x in enumerate(layout.cycles):
            for l, y in enumerate(layout.cycles):
                g = len(layout.pair(k,l)[0])
                waves[k,l] = [get(int(i),int(y[0])) for i in x[:g]]
        return layout, sign, label, waves

    try:
        match = find()
    except _Limit:
        return Probe(None,len(seen),0,"budget")
    if match is None:
        return Probe(None,len(seen),0,"no compact affine symmetry")
    layout, sign, label, waves = match

    def predict(i,j):
        x, y = layout.inverse[i], layout.inverse[j]
        k, l = layout.which[x], layout.which[y]
        h = waves[k,l]
        return h[(x-layout.offsets[k]-sign*(y-layout.offsets[l])) % len(h)]

    for (i,j),v in seen.items():
        if predict(i,j) != v:
            return Probe(None,len(seen),0,"training mismatch",(i,j,v,predict(i,j)))
    rng = SystemRandom() if seed is None else Random(f"validation:{index(seed)}")
    count = min(n*n-len(seen),checks)
    if count == n*n-len(seen):
        held = ((i,j) for i in range(n) for j in range(n) if (i,j) not in seen)
        status = "verified"
    else:
        held = set()
        while len(held) < count:
            p = rng.randrange(n),rng.randrange(n)
            if p not in seen:
                held.add(p)
        status = "sampled"
    for k,(i,j) in enumerate(held,1):
        v = read(i,j)
        if predict(i,j) != v:
            return Probe(None,len(seen),k,"validation mismatch",(i,j,v,predict(i,j)))
    plan = layout.encode(lambda rows,j: [seen[int(i),j] for i in rows], sign, label, status)
    return Probe(plan,len(seen),count)
