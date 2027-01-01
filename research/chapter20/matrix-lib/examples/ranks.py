"""Exact ranks of K_(243+r)^e over F3 for 0 <= r <= 7 at depth nine.

Run from the matrix-lib root with PYTHONPATH=. python3 -B examples/ranks.py.
K = U_P U_Q.T, with U_P and U_Q mapping slope keys to word rows. Since both
maps cover every key, rank(K^e) = rank((U_Q.T U_P)^(e-1)). The simultaneous
slope period at depth nine divides 243 (the first power of 3 above 2*9**2).
Thus the middle table counts only the residual r-letter words modulo three.
This checks the residual ranks independently of the library's Bridge and
Matrix power implementations. It assumes the period argument.
"""
from time import perf_counter

from wittmatrix import Words

DEPTH = 9
PERIOD = 243
MAX_POWER = 100
SQUARE_RANKS = (1, 3, 9, 33, 129, 507, 1929, 6492)


def add_scaled(row, other, factor):
    for k, value in other.items():
        new = (row.get(k, 0) + factor * value) % 3
        if new:
            row[k] = new
        else:
            row.pop(k, None)


def multiply(left, right):
    out = {}
    for i, row in left.items():
        result = {}
        for k, value in row.items():
            if k in right:
                add_scaled(result, right[k], value)
        if result:
            out[i] = result
    return out


def rank(matrix):
    """Sparse elimination. Both nonzero elements of F3 are self-inverse."""
    pivots = {}
    for row in sorted(matrix.values(), key=len):
        v = row.copy()
        while v:
            k = min(v)
            p = pivots.get(k)
            if p is None:
                pivots[k] = v
                break
            add_scaled(v, p, -v[k]*p[k] % 3)
    return len(pivots)


def middle(r):
    q = Words(r, DEPTH, "suffix").keys()
    p = Words(r, DEPTH, "prefix").keys()
    rows = {}
    for x, y in zip(q.tolist(), p.tolist()):
        row = rows.setdefault(x, {})
        row[y] = (row.get(y, 0) + 1) % 3
        if not row[y]:
            del row[y]
    return {x: row for x, row in rows.items() if row}


def trajectory(r):
    """Sequence from e=1 through the first repeated rank, inclusive."""
    b = middle(r)
    ranks = [3**DEPTH]
    power = b
    for d in range(1, MAX_POWER+1):
        ranks.append(rank(power))
        if d == 1:
            assert ranks[-1] == SQUARE_RANKS[r]
        assert ranks[-1] <= ranks[-2]
        if ranks[-1] == ranks[-2]:
            # Equal dimensions of nested images imply stable rank forever.
            # Check whether the matrices, as well as ranks, stabilize here.
            if r < 7:
                assert power == previous == {0: {0: 1}}
            else:
                assert d == 37 and ranks[-1] == 73 and power != previous
            return ranks
        previous, power = power, multiply(power, b)
    raise RuntimeError(f"no stable rank for r={r} through B^{MAX_POWER}")


def trillion():
    """Power the original sparse table directly, bypassing every library shortcut."""
    exponent = 10**12 - 1
    factor = middle(7)
    result = None
    while exponent:
        if exponent & 1:
            result = factor if result is None else multiply(result, factor)
        exponent //= 2
        if exponent:
            factor = multiply(factor, factor)
    assert rank(result) == 73 and result[13][25] == 2
    sums = [sum(c*j for j, c in result.get(i, {}).items()) % 3 for i in range(3**DEPTH)]
    assert sums[13] == 2 and sum(bool(x) for x in sums) == 148
    print("direct trillionth power, nonempty rows", len(result),
          "nonzero key pairs", sum(map(len, result.values())))

    # Decode the optimized plan separately and verify every pair, including zeros.
    from wittmatrix import Matrix
    fast = Matrix.cancellation(250, modulus=3)**(10**12)
    assert fast.plan() == ("WalkCore(83)",)
    assert fast.apply_bins([j % 3 for j in range(3**DEPTH)]).values.tolist() == sums
    step, = fast._steps
    def unpack(triples, transpose):
        matrix = {}
        for i, j, v in zip(*(v.tolist() for v in triples)):
            if transpose:
                i, j = j, i
            matrix.setdefault(i, {})[j] = v
        return matrix
    core = {i: {j: x for j, x in enumerate(row) if x}
            for i, row in enumerate(step.core.tolist())}
    actual = multiply(multiply(unpack(step.left, True), core), unpack(step.right, False))
    assert actual == result
    print("all 19,683 by 19,683 key pairs agree")


def main():
    if not __debug__:
        raise RuntimeError("run with assertions enabled")
    start = perf_counter()
    # C fixes zero. Pad prefixes at the beginning and suffixes at the end.
    for side in ("prefix", "suffix"):
        counts = Words(10, DEPTH, side).counts()
        assert counts.sum() == 4**10 and counts.min() > 0
        print(side, "keys at length 10:", len(counts), "minimum count:", counts.min())
    for r in range(8):
        ranks = trajectory(r)
        print(f"L={PERIOD+r}, ranks K^1..K^{len(ranks)}:", *ranks)
        print(f"  stable rank {ranks[-1]} from K^{len(ranks)-1}")
    trillion()
    print(f"elapsed {perf_counter()-start:.3f} s, cutoff B^{MAX_POWER}")


if __name__ == "__main__":
    main()
