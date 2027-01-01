"""Exact low scalar coefficients and the short pair expansions in arithmetic.md.

Weights inside Jet are thirds of one unit. A dictionary key (a,b) denotes
z**(a/3) u**(b/18), where ord(z)=1 and ord(u) >= 6. Entries above the
guaranteed precision are never used to certify a leading coefficient.
"""

import collections


def prod(p, q, limit, modulus):
    """Polynomial convolution packed into a pair of nonnegative integers."""
    width = (2 * modulus.bit_length() + limit.bit_length() + 7) // 8
    assert limit * (modulus - 1) ** 2 < 1 << (8 * width)

    def encode(x):
        v = bytearray(width * limit)
        for i, c in x.items():
            assert 0 <= i < limit and 0 <= c < modulus
            v[i * width : (i + 1) * width] = c.to_bytes(width, "little")
        return int.from_bytes(v, "little")

    v = (encode(p) * encode(q)).to_bytes(2 * width * limit, "little")
    out = {}
    for i in range(limit):
        c = int.from_bytes(v[i * width : (i + 1) * width], "little") % modulus
        if c:
            out[i] = c
    return out


def scalar():
    """Integral ghost inversion for sign +1 through X^2673 at every index."""
    D = []
    lim = 2674
    for j in range(13):
        q = 3 ** (j // 2)
        m = 3**j
        # Multiply the normalized ghost equation by 3m. The needed
        # quotient modulo 3 is then fixed by its numerator modulo 9m.
        a = b = 1
        c = {}
        for i in range(1, min(lim, 3 * m)):
            a = a * (m - i + 1) // i
            b = b * (3 * m - i + 1) // i
            c[i] = (3 * a - b) % (9 * m)
        for i, x in enumerate(D):
            modulus = 3 ** (j - i + 1)
            for _ in range(j - i):
                x = prod(prod(x, x, lim, modulus), x, lim, modulus)
            for k, v in x.items():
                c[k] = c.get(k, 0) - v * 3 ** (i + 1)
        assert all(v % (3 * m) == 0 for v in c.values())
        D.append({k: (v // (3 * m)) % 3 for k, v in c.items() if v % (9 * m)})

        if j % 2:
            wanted = {4 * q: 1, 5 * q: 1}
            assert {i: t for i, t in D[j].items() if i < 7 * q} == wanted
        else:
            wanted = {2 * q: 2}
            if j >= 8:
                wanted[10 * q // 3] = 1
            if 2 <= j <= 6:
                wanted.update({10 * q // 3: 1, 11 * q // 3: 1})
            if j >= 4:
                wanted[3 * q] = 1
            cutoff = 11 * q // 3 if j >= 8 else 4 * q
            assert {i: t for i, t in D[j].items() if i < cutoff} == wanted
    assert D[2][12] == 1 and D[8][270] == 1
    assert {k for k in D[8] if k < 297} == {162, 243, 270}
    assert not D[3].get(21) and D[3][22] == D[3][23] == 2
    assert {k for k in D[10] if k < 891} == {486, 729, 810}
    assert D[1] == {4: 1, 5: 1, 7: 2, 8: 2}
    print("scalar slots 0 through 12 verified")


class Jet:
    def __init__(self, p, e):
        self.p = {i: c % 3 for i, c in p.items() if c % 3 and sum(i) < e}
        self.e = e
        self.v = min(map(sum, self.p), default=e)

    def __add__(x, y):
        c = collections.Counter(x.p)
        c.update(y.p)
        return Jet(c, min(x.e, y.e))

    def __neg__(x):
        return Jet({k: -v for k, v in x.p.items()}, x.e)

    def __sub__(x, y):
        return x + -y

    def __mul__(x, y):
        if isinstance(y, int):
            return x if y % 3 == 1 else -x if y % 3 == 2 else Jet({}, 10000)
        m = min(x.v + y.e, y.v + x.e)
        p = collections.Counter()
        for (a, b), c in x.p.items():
            for (d, f), g in y.p.items():
                if a + b + d + f < m:
                    p[a + d, b + f] += c * g
        return Jet(p, m)

    __rmul__ = __mul__

    def __pow__(x, n):
        if n == 1:
            return x
        if n % 3 == 0:
            return Jet({(a * 3, b * 3): c for (a, b), c in x.p.items()}, 3 * x.e) ** (
                n // 3
            )
        return x * x ** (n - 1)


def O(e):
    return Jet({}, e)


z = Jet({(3, 0): 1}, 10000)
u = Jet({(0, 18): 1}, 10000)
z10 = Jet({(10, 0): 1}, 10000)


def expect(value, known, precision):
    assert value.e >= 3 * precision
    assert (value - known).v >= 3 * precision, (value.p, known.p, precision)


def advance(r, beta, a, c):
    """Apply the proven two-sign formula to a list of rooted pairs."""
    A, B = r[:2]
    H = B - a * A**2
    out = []
    b = (beta - a) % 3
    E = B - beta * A**2
    for h in range(len(r) // 2 - 1):
        U, V = r[2 * h + 2 : 2 * h + 4]
        out.extend(
            (
                U**3
                + (a - c * b * b) * A**4
                + A**5
                + c * b * A**2 * E
                - c * E**2
                + O(6 * A.v),
                V**3 - a * A**6 + int(h > 0) * A**9 + c * H**4 + O(10 * A.v),
            )
        )
    return out, b


def run(r, word):
    beta = 1
    for a, c in zip(word[::2], word[1::2]):
        r, beta = advance(r, beta, int(a), int(c))
    assert beta != 0
    return r[1] - beta * r[0] ** 2


def six_signs():
    x = -(z**2)
    tail = x + z**3 + z10 + O(11)
    R = [x, x**2 + u, x + z10 + O(12), x**2 + u + O(21)] + [tail, x**2 + O(18)] * 2
    plus = [x, x**2 + z**5 + O(18), x + z10 + O(11), x**2 + z**5 + O(18)] + [
        tail,
        x**2 + z**5 + O(18),
    ] * 2
    for w in ["111111", "121111"]:
        expect(run(R, w), z**120 * u**3, 140)
        expect(run(plus, w), z**137, 138)
    for w in ["222111", "222211", "222122", "222222"]:
        value = z**138 - z**120 * u**3
        expect(run(R, w), value if w.endswith("11") else -value, 144)
    for c in [1, 2]:
        r, beta = advance(plus, 1, 1, c)
        assert beta == 0
        X, J, U, V = r[:4]
        F = X**4 * J - X**2 * (U**3 - X**3) + V**3
        expect(F, z**41, 42)
    print("six-sign and first tied-pair identities verified")


def repeat():
    """Check the X^7 coefficient in a repeated single-zero return."""
    for beta in (1, -1):
        for b in (1, -1):
            X = z
            E = Jet({(0, 9): 1}, 10000)  # auxiliary symbol of order at least 3
            J = beta * X**2 + E
            K = X**3 - X**5 + O(18)
            K0 = beta * X**6 + O(27)
            Y = X + J
            I = K - X * J * Y
            A = I - b * Y**2
            B = K0 + b * Y**4 + Y**5 - Y**7 - b * Y**8 + b * I * Y**2 * A
            expect(
                B - b * A**2, (-beta - b) * X**6 + X**4 * E + (-1 - b * beta) * X**7, 8
            )
            # The single-pair test for an opposite repeat.
            X1 = Jet({(3, 0): 1}, 10000)
            K = X1**3 - X1**5 + O(18)
            # Use the cubed even root directly to avoid fractional inputs.
            a = -beta
            H = J - a * X1**2
            A = K + a * X1**4 + X1**5 - a * H**2 + O(18)
            B = beta * X1**6 - a * X1**6 + a * H**4 + O(27)
            expect(B - a * A**2, a * X1**5 * (E + X1**3), 9)
    print("return identities verified")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions to check the certificate")
    scalar()
    six_signs()
    repeat()
