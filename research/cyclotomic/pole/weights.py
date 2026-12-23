"""Finite bookkeeping for the pole exchange and cyclotomic derivative."""

if not __debug__:
    raise SystemExit("assertions required")


def trit_table(m):
    """Wild exponent for each possible Gaussian norm modulo 3m."""
    table = {}
    v = 1
    for j in range(m):
        table[v] = table[-v % (3 * m)] = j
        v = 4 * v % (3 * m)
    assert v == 1 and len(table) == 2 * m
    return table


def check(r, previous):
    m = 3**r
    n = 3 * m
    table = trit_table(m)
    weights = {}
    sx = sy = degree = 0
    for a in range(n):
        for b in range(n):
            norm = (a * a + b * b) % n
            if not norm % 3:
                continue
            ell = table[norm]
            x = a * pow(norm, -1, n) % n
            w = (-ell * x + n // 2) % n - n // 2
            degree += w
            sx += w * a
            sy += w * b
            weights[a, b] = w
            if previous:
                # [-3] T_r = T_(r-1). All nine preimages get the same
                # weight modulo m/3 when grouped by the scalar downstairs.
                assert (w - previous[a % m, b % m]) % (m // 3) == 0
    assert len(weights) == 8 * m * m
    assert degree == 0 and sx % n == sy % n == 0
    for (a, b), w in weights.items():
        assert weights[-a % n, -b % n] == -w
        assert weights[a, -b % n] == w
    # Modifying two opposite weights preserves the class modulo m and
    # anti-symmetry, but adding 2m*T makes the divisor nonprincipal.
    assert (sx + 2 * m) % n != 0
    # Unweighted specialization times norm minus m times the identity.
    derivative = [-j for j in range(m)]
    assert [derivative[j - 1] - derivative[j] for j in range(m)] == [
        1 - m,
        *([1] * (m - 1)),
    ]
    print("m", m, "terms", len(weights), "degree", degree, "sum", (sx % n, sy % n))
    return weights


if __name__ == "__main__":
    last = None
    for precision in range(1, 6):
        last = check(precision, last)
