from flint import fmpz
from inert.inert import P, Q, add, mul, strict


def choose(r):
    m = 3**r
    x, a = strict(r)
    for p in range(544 * m - 1, 2**43, 544 * m):
        if (p + 1) % (3 * m) == 0 or not fmpz(p).is_prime():
            continue
        d = (p + 1) // m
        V = mul(P, d, p)
        if mul(V, m // 3, p) is None or mul(Q, d, p) != mul(V, a, p):
            continue
        for aa in range(a, a + 4 * m, m):
            S = add(Q, mul((P[0], -P[1]), aa, p), p)
            k = d // 136
            while k % 2 == 0:
                k //= 2
                Y = mul(S, 2 * k, p)
                if mul(Y, 34, p) == (34, 0) and mul(Y, 4, p) is not None:
                    return p, aa, k, Y
    raise ValueError(r)


def coordinate(S, n, l):
    from functools import cache

    X, Y = S
    A = -1156

    @cache
    def psi(j):
        if j == 0:
            return 0
        if j == 1:
            return 1
        if j == 2:
            return (2 * Y) % l
        if j == 3:
            return (3 * X**4 + 6 * A * X**2 - A**2) % l
        if j == 4:
            return (4 * Y * (X**6 + 5 * A * X**4 - 5 * A**2 * X**2 - A**3)) % l
        h = j // 2
        if j % 2:
            return (psi(h + 2) * psi(h) ** 3 - psi(h - 1) * psi(h + 1) ** 3) % l
        return (
            psi(h)
            * pow(2 * Y, -1, l)
            * (psi(h + 2) * psi(h - 1) ** 2 - psi(h - 2) * psi(h + 1) ** 2)
            % l
        )

    return (X - psi(n - 1) * psi(n + 1) * pow(psi(n), -2, l)) % l, psi(2 * n) * pow(
        2 * psi(n) ** 4, -1, l
    ) % l


def pole(r, f, g):
    m = 3**r
    p, a, k, Y = choose(r)
    d = (p + 1) // m
    X, y = Y

    def evaluate(poly, x, l):
        w = 0
        for c in reversed(poly.coeffs()):
            w = (w * x + int(c)) % l
        return w

    sign = 1 if (evaluate(f, X, p) - y * evaluate(g, X, p)) % p == 0 else -1
    assert (evaluate(f, X, p) - sign * y * evaluate(g, X, p)) % p == 0
    n = sign * k + d * ((1 - sign * k) * pow(d, -1, m) % m)
    if n < 0:
        n += d * m
    assert n % m == 1
    # Determine the valuation of the actual denominator. Use the
    # division polynomials to avoid exceptional intermediate multiples.
    l = p * p
    S = add(Q, mul((P[0], -P[1]), a, l), l)
    U, V = coordinate(S, 2 * n, l)
    assert (V * V - U**3 + 1156 * U) % l == 0
    assert (U % p, V % p) == (X, sign * y % p)
    b = (evaluate(f, U, l) - V * evaluate(g, U, l)) % l
    assert b % p == 0 and b != 0 and (evaluate(f, U, p) + V * evaluate(g, U, p)) % p
    return p, a, n, b // p
