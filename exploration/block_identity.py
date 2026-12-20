"""Check the two-digit polynomial identity with exact rational arithmetic.

Run with Python 3 and SymPy. We discard high *weights* as we go, but
reduce coefficients modulo three only after combining rational terms.
"""
from sympy import Poly, Rational, binomial, prod, symbols

x, j, u, v, l = symbols("x j u v l")
variables = (x, j, u, v, l)
weights = (1, 3, 6, 9, 18)


def truncate(expr, limit, reduce=False):
    result = 0
    for powers, coeff in Poly(expr, *variables).terms():
        if sum(a * b for a, b in zip(powers, weights)) > limit:
            continue
        if reduce:
            num, den = coeff.as_numer_denom()
            if den % 3 == 0:
                raise ArithmeticError(f"uncancelled denominator at {powers}")
            value = int(num) * pow(int(den), -1, 3) % 3
            coeff = -1 if value == 2 else value
        result += coeff * prod(z**i for z, i in zip(variables, powers))
    return result


def delta(b, i, z, count):
    """Normalized difference F_(i+1) - F_i, omitting degrees above count."""
    def coefficient(n, k):
        return Rational(binomial(3**n, k), 3**n)
    return sum((coefficient(i + 1, k) - coefficient(i, k)) *
               b**((k + 1) % 2) * z**k for k in range(1, count + 1))


def check(b):
    # Input entries x,j,u,v,l are Witt coordinates of the difference row.
    # First compute the exact one-digit B polynomial. No term exceeds weight 9.
    X = j - b * x**2
    J = truncate(u + j**3/3 + x**9/9 - delta(b, 1, x, 9) - X**3/3, 9, True)
    formula = u + b*x**4 + x**5 - x**7 - b*x**8 + b*x**2*j**2 - x**4*j
    assert J == formula.expand()
    W = truncate(J - b * X**2, 7)
    assert truncate(W, 4, True) == 0
    # G has order >=6. Terms of weight >=10 in G cannot affect G^3 through 21.
    # W vanishes below 5 after reduction. Choose that lift in W^3/3.
    G = truncate(v - delta(b, 2, x, 9) - delta(b, 1, X, 4), 9)
    assert truncate(G, 6, True) == -b * x**6
    W = truncate(W, 7, True)
    G = truncate(G, 9, True)
    assert G == v - j*x**6 + b*x**8 - b*x**6
    # Choose integral lifts for W and G after the indicated reductions.
    # The other powers are divided, so use exact rational coefficients.
    C = l - delta(b, 3, x, 21) - delta(b, 2, X, 10) - G**3 / 3
    actual = truncate(C - W**3, 21, True)
    predicted = l - u**3 + x**12 * (j**3 - v + x**9)
    assert actual == predicted.expand(), (b, actual, predicted)
    print(f"b={b:+d} through weight 21 verified: {actual}")

    # Fourth coordinate D through weight 27. The sixth input h enters
    # additively. Compute D-h, then subtract G^3. Since the cube is
    # undivided, only G through weight 9 contributes modulo three.
    assert truncate(W, 4, True) == 0 and truncate(C, 14, True) == 0
    D_minus_h = truncate(-delta(b, 4, x, 27) - delta(b, 3, X, 13), 27, True)
    assert D_minus_h == -j**3*x**18 + x**27 + b*x**24 - b*x**18
    gap = truncate(D_minus_h - G**3, 27, True)
    assert gap == x**27 - v**3, (b, gap)
    print(f"b={b:+d} through weight 27 verified: D - G^3 - h = {gap}")

    # Fifth coordinate E at weight 54. The seventh input I enters
    # additively. D starts at weight 18, so only its first term is
    # needed in the divided cube. C^3 is an ordinary cube.
    d18 = truncate(D_minus_h, 18, True)
    assert d18 == -b*x**18
    c18 = truncate(C, 18, True)
    assert c18 == l - b*j**6 - j**3*x**6 + x**15
    E_minus_i = truncate(-delta(b, 5, x, 54) - delta(b, 4, X, 27) - d18**3/3, 54, True)
    assert E_minus_i == -b*j**18 - j**9*x**18 + x**45 - b*x**54
    fifth_gap = truncate(E_minus_i - c18**3, 54, True)
    assert fifth_gap == -l**3 - b*x**54
    print(f"b={b:+d} through weight 54 verified: E - C^3 - I = {fifth_gap}")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable Python assertions.")
    for sign in (1, -1):
        check(sign)
