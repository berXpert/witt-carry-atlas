"""Audit local ghost terms and exact dimension inequalities. Run from chapter root."""
from fractions import Fraction as Q
from math import comb
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent / "replay"))


def scalar(a):
    """Recover D_{a,j}, j=0..3 over the integers, mod X^14."""
    def product(f, g):
        return [sum(f[i] * g[k-i] for i in range(k+1)) for k in range(14)]
    D = []
    for j in range(4):
        n = 3**j
        out = [Q(0)] * 14
        for k in range(1, 14):
            if k <= n:
                out[k] += Q(comb(n, k) * a**(n-k), n)
            if k < 3*n:
                out[k] -= Q(comb(3*n, k) * a**(3*n-k), 3*n)
        for i, t in enumerate(D):
            for _ in range(j-i):
                t = product(product(t, t), t)
            out = [v - Q(u, 3**(j-i)) for v,u in zip(out,t)]
        assert all(v.denominator == 1 for v in out)
        D.append([int(v) for v in out])
    for d,hi,wanted in zip(D, [13,6,9,13],
                           [{2:-a}, {4:a,5:1}, {6:-a}, {12:a}]):
        assert [v%3 for v in d[:hi+1]] == [wanted.get(k,0)%3 for k in range(hi+1)]


def log_bounds(x):
    # ln x = 2 atanh((x-1)/(x+1)). Bound the positive tail geometrically.
    z = (x-1)/(x+1)
    assert 0 < z < 1
    low = sum(2*z**i/i for i in range(1, 43, 2))
    return low, low + 2*z**43/(43*(1-z*z))


def certify(G, checkpoint, n, ratio, dim, upper):
    G.cap = 5
    states = [G.start]
    ids = {G.start:0}
    graph = []
    for state in states:
        row = []
        for digit in range(3):
            child, _ = G.edge(state, digit, checkpoint)
            if child is None:
                continue
            if child not in ids:
                ids[child] = len(states)
                states.append(child)
            row.append(ids[child])
        assert row
        graph.append(row)
    assert len(states) == n
    def apply(v):
        return [sum(v[j] for j in row) for row in graph]
    v = [1]*n
    for _ in range(96):
        v = apply(v)
    a,b = ratio.numerator,ratio.denominator
    gaps = [b*y - a*x for x,y in zip(v,apply(v))]
    l,u = log_bounds(ratio)
    L,U = log_bounds(Q(3))
    if upper:
        assert max(gaps)<0 and u/L < dim
    else:
        assert min(gaps)>0 and l/U > dim
    print("old upper" if upper else "refined lower",
          "checkpoint" if checkpoint else "strict", n, ratio, dim, flush=True)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions for this audit")
    for a in [-1,1]:
        scalar(a)
    print("Scalar jets agree through the stated orders.", flush=True)
    import optimistic
    import stronger
    certify(optimistic, False, 64634, Q("2.9221149462"), Q("0.97605649"), True)
    certify(optimistic, True, 64912, Q("2.9782555825"), Q("0.99337844"), True)
    certify(stronger.R, False, 64244, Q("2.9244003147"), Q("0.97676810"), False)
    certify(stronger.R, True, 64925, Q("2.9784023535"), Q("0.99342328"), False)
