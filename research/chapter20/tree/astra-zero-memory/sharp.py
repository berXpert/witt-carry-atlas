"""Sharp uniform growth per sign for the sufficient graph, including infinite fibers.

No saved potential table is needed. Search by decreasing integer iteration,
then independently recheck every inequality, without the search shortcuts.
The rational discount in the auxiliary matrices is an upper bound on the
exact fourteenth root. Only five contexts need a change of scale.
"""

from fractions import Fraction as F
from pathlib import Path

import numpy as np

from certificate import graph, log_bounds, unit
from fibers import fold

TARGET = 13056
WORD = (2, 1, 2, 1, 8)
END = 40
CEILING = F(196782485, 10**8)
Q = 1 << 26
SCALE = 1 << 24
LETTERS = tuple(range(16)) + tuple(range(17, 38, 2)) + (END,)


def sharp_example(D):
    """All surviving assignments return to folded state 0 after four zeros."""
    counts = {0: 1}
    mask = "0".join("s" * j for j in WORD)
    assert mask == "ss0s0ss0s0ssssssss" and mask.count("s") == 14
    for b in mask + "0000":
        dest = {}
        for i, m in counts.items():
            for j in D[i, 1:] if b == "s" else D[i, :1]:
                if j >= 0:
                    dest[j] = dest.get(j, 0) + m
        counts = dest
        if b == "s":
            last = sum(counts.values())
    assert last == TARGET and counts == {0: TARGET}
    assert F("1.9678248412") ** 14 < TARGET < F("1.9678248413") ** 14
    assert CEILING**14 > TARGET and CEILING < 2
    # TARGET = 2^13 * 51/32. Use the lower log of the factor >1.
    assert (13 + log_bounds(F(51, 32))[0] / log_bounds(2)[1]) / 14 > F("0.97660181")
    print(mask, "and four zeros,", last, "assignments, exact return verified")


def contexts(name="contexts.txt", extremal=True):
    """A finite prefix code on runs. All factors of the list are internal."""
    internal = {()}
    for line in Path(__file__).with_name(name).read_text().splitlines():
        seq = tuple(map(int, line.split()))
        assert all(j in LETTERS for j in seq)
        internal.update(seq[i:j] for j in range(1, len(seq) + 1) for i in range(j))
    leaves = sorted({s + (j,) for s in internal for j in LETTERS} - internal)
    index = {w: i for i, w in enumerate(leaves)}
    assert len(leaves) == 1 + (len(LETTERS) - 1) * len(internal)

    def prepend(j, w):
        s = (j,) + w
        # Internal nodes are suffix closed. This word cannot be internal.
        assert s not in internal
        while s[:-1] not in internal:
            s = s[:-1]
        return index[s]

    ix = {p: np.array([prepend(p, w) for w in leaves]) for p in LETTERS}
    route = np.array([ix[max(p for p in LETTERS if p <= j)] for j in range(END + 2)])
    assert np.array_equal(route[END], route[END + 1])
    power = np.zeros(len(leaves), dtype=np.int64)
    if not extremal:
        return leaves, route, power
    assert len(internal) == 688 and len(leaves) == 18577
    for i in range(len(WORD)):
        w = WORD[i:] + (0,)
        power[index[w]] = sum(w)
    for j, row in enumerate(route):
        hit = power[row] > 0
        if hit.any():
            assert j in (1, 2, 8)
            assert np.all(power[row[hit]] - power[hit] == j)
    return leaves, route, power


def kernels(D, R, discount=CEILING):
    """Discounted lower matrices and exact small powers before discounting."""
    n, r = len(D), len(R)
    Z = np.zeros((n + 1, r), dtype=np.int64)
    for i, (z, _, _) in enumerate(D):
        if z >= 0:
            Z[i, np.searchsorted(R, z)] = 1
    assert not Z[-1].any()
    num, den = discount.numerator, discount.denominator

    def signs(A):
        B = np.zeros_like(A)
        B[:-1] = A[D[:, 1]] + A[D[:, 2]]
        return B

    def advance(A):
        assert 0 <= A.min() <= int(A.max()) <= 3 * Q
        assert 2 * 3 * Q * max(den, num) < 2**63
        return signs(A) * den // num

    P = {}
    Y = Z
    for j in range(9):
        if j in (1, 2, 8):
            P[j] = Y[R]
        Y = signs(Y)

    H = Q * Z
    tables = []
    for j in range(END):
        tables.append(H[R])
        H = advance(H)
    old = H
    for _ in range(512):
        B = advance(H)
        new = np.minimum(H, advance(B))
        if np.array_equal(new, H):
            break
        H = new
    assert np.all(H <= old) and np.all(H * num <= signs(B) * den)
    assert np.all(B * num <= signs(H) * den)
    tables.extend((H[R], B[R]))
    tables = np.array(tables)
    # This also bounds all subsequent nonnegative dot products, including
    # verification. A row sum is at most 3Q, a proposed weight at most 4S.
    assert tables.min() >= 0 and tables.sum(axis=2).max() <= 3 * Q
    assert 4 * SCALE * 3 * Q < 2**63
    return tables, P


def unscale(v, power):
    """Floor a lower bound on v/alpha^e. The cases e=0 and e=14 are exact factors."""
    assert v.dtype == np.int64 and 0 <= v.min() <= v.max() <= 3 * SCALE
    x = v.copy()
    for i in np.flatnonzero(power):
        e = int(power[i])
        c = F(64, 51) if e == 14 else F(int((2 / CEILING) ** e * (1 << 30)), 1 << 30)
        assert c**14 * F(51, 64) ** e <= 1
        assert 3 * SCALE * c.numerator < 2**63
        x[:, i] = v[:, i] * c.numerator // c.denominator
    assert x.max() <= 4 * SCALE
    return x


def sparse_rows(A):
    """Compress equal rows for the search only."""
    u, inv = np.unique(A, axis=0, return_inverse=True)
    a, b = np.nonzero(u)
    wh, first = np.unique(a, return_index=True)
    lookup = np.zeros(len(u), dtype=int)
    lookup[wh] = np.arange(1, 1 + len(wh))
    return b, u[a, b, None], first, lookup[inv.flatten()]


def search(leaves, route, power, tables, exact, discount=CEILING):
    """Integer iteration. Caps, small-value pruning and the iteration limit
    have no role in the proof. Skip unchanged input columns after each pass.
    """
    caps = [SCALE]
    for _ in range(max(map(sum, leaves))):
        caps.append(
            min(3 * SCALE, caps[-1] * 2 * discount.denominator // discount.numerator)
        )
    initial = [SCALE if e else caps[sum(w)] for w, e in zip(leaves, power)]
    v = np.tile(np.array(initial, dtype=np.int64), (tables.shape[1], 1))
    ops = list(map(sparse_rows, tables))
    change = np.arange(len(leaves))
    for it in range(350):
        x = unscale(v, power)
        new = v.copy()
        for j, (cols, coeff, first, rows) in enumerate(ops):
            dst = route[j, change]
            special = power[dst] > 0
            for h in np.unique(dst[special]):
                z = (exact[j] @ v[:, change[dst == h]]).min(axis=1) >> j
                new[:, h] = np.minimum(new[:, h], z)
            if special.all():
                continue
            order = dst[~special].argsort()
            p = change[~special][order]
            g = dst[~special][order]
            starts = np.flatnonzero(np.diff(g, prepend=-1))
            loc = g[starts]
            z = np.zeros((len(first) + 1, len(starts)), dtype=np.int64)
            # The routes with the same destination are contiguous.
            for l in range(0, len(starts), 1200):
                span = starts[l : l + 1200]
                end = starts[l + 1200] if l + 1200 < len(starts) else len(g)
                t = x[:, p[span[0] : end]].T.copy().T
                values = np.add.reduceat(t[cols] * coeff, first, axis=0)
                z[1:, l : l + len(span)] = (
                    np.minimum.reduceat(values, span - span[0], axis=1) // Q
                )
            new[:, loc] = np.minimum(new[:, loc], z[rows])
        new[new < SCALE // 100] = 0
        change = np.flatnonzero((new != v).any(axis=0))
        if len(change) == 0:
            print("potentials found after", it + 1, "passes")
            return v
        v = new
    raise ValueError("search did not finish")


def verify(leaves, route, power, tables, exact, v):
    """Direct check in input order, no compression, grouping or iteration."""
    x = unscale(v, power)
    assert x[0].min() >= SCALE
    (terminal,) = [i for i, w in enumerate(leaves) if not any(w)]
    assert power[terminal] == 0 and v[:, terminal].max() <= SCALE
    checks = 0
    for j, dst in enumerate(route):
        special = power[dst] > 0
        if special.any():
            assert exact[j].min() >= 0 and exact[j].sum(axis=1).max() <= 2**j
            assert np.all(exact[j] @ v[:, special] >= (1 << j) * v[:, dst[special]])
        # The other columns may have any source exponent.
        for i, row in enumerate(tables[j]):
            b = np.flatnonzero(row)
            total = (row[b, None] * x[b]).sum(axis=0)
            assert np.all(total[~special] >= Q * v[i, dst[~special]])
        checks += v.size
    print(len(leaves), "contexts,", checks, "inequalities verified")


def main():
    D = fold(unit(graph()[1]))
    R = np.unique(D[:, 0])
    R = R[R >= 0]
    assert R[0] == 0 and len(R) == 97
    sharp_example(D)
    args = (*contexts(), *kernels(D, R))
    verify(*args, search(*args))
    print("all masks, sharp number of choices per sign = 13056^(1/14)")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions to check the certificate")
    main()
