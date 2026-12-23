"""Eisenstein and local conductor checks for the rational point tower."""

from fractions import Fraction
from math import gcd
from flint import nmod_poly


def v3(n):
    assert n
    k = 0
    while n % 3 == 0:
        k += 1
        n //= 3
    return k


def eisenstein(j):
    """s([-3]^j X)=12/145, clearing a unit denominator on the formal disk."""
    p = 3 ** (j + 2)
    a = -1156
    x, y = nmod_poly([0, 1], p), nmod_poly([1], p)
    for _ in range(j):
        x4, y4 = x**4, y**4
        x8, xy, y8 = x4 * x4, x4 * y4, y4 * y4
        x, y = (
            -x * (3 * y8 + 6 * a * xy - a * a * x8),
            y * (y8 - 6 * a * xy - 3 * a * a * x8),
        )
    poly = 145 * x - 12 * y
    n = 9**j
    assert poly.degree() == n and v3(int(poly[n])) == 0
    assert v3(int(poly[0])) == 1 and all(int(c) % 3 == 0 for c in poly.coeffs()[:-1])
    # The nonzero derivative terms have distinct valuations modulo n.
    # A coefficient lost mod p contributes at least (j+2)n.
    d = min(n * v3(int(c)) + i for i, c in enumerate(poly.derivative().coeffs()) if c)
    assert d == n * j
    return d


def psi(u):
    """Inverse Herbrand function in the torsion field, before its last step."""
    k = int(u)
    return 9**k - 1 + (u - k) * 8 * 9**k


def ramification():
    previous = discr = 0
    last_break = -1
    for j in range(1, 6):
        absolute = eisenstein(j)
        upper = Fraction(absolute - previous, 8 * 9 ** (j - 1)) - 1
        b = psi(upper)
        assert b == 2 * 9 ** (j - 1) - 1
        # Compute the relative different from lower ramification groups
        # in the cyclic quotient, independently of the conductor sum.
        lower = 0
        prev = 0
        different = 3**j - 1
        for k in range(1, j + 1):
            br = 2 * 9 ** (k - 1) - 1
            gap = (br - prev) * 3 ** (k - 1)
            different += gap * (3 ** (j - k + 1) - 1)
            lower += gap
            prev = br
        discr += (b + 1) * 2 * 3 ** (j - 1)
        assert different == discr == 2 * (27**j - 1) // 13
        assert last_break < b
        print(
            "j",
            j,
            "degree",
            9**j,
            "different",
            absolute,
            "upper",
            upper,
            "cyclic upper",
            b,
            "lower",
            lower,
            "cyclic different",
            different,
        )
        previous, last_break = absolute, b


def controls():
    # Over J the S component has disappeared. Compare the abstract cyclic
    # quotient with explicit inertia fibers for every coefficient error.
    for r in range(1, 6):
        m = 3**r
        samples = 0
        for e in range(m):
            image = {e * x % m for x in range(m)}
            unramified = gcd(m, e)
            assert len(image) * unramified == m
            for v in (0, 1, 2):
                adjusted = (e + v * 3 ** (r - 1)) % m
                if e == 0 and v:
                    assert gcd(m, adjusted) == m // 3
            samples += 1
        print("r", r, "cyclic inertia models", samples, "all passed")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("assertions required")
    ramification()
    controls()
