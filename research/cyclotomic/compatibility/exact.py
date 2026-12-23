"""Evaluate the odd divisor at one strict rational combination over the integers."""

from pathlib import Path
import sys
from flint import fmpz

base = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(base / "robertnorm"), str(base / "triplication")]
from orbit import A, orbit, data
from strict import P2, Q2, DIFF, log_coordinate


def pair(a):
    """Return both adjacent x-coordinates, with exact differential divisions."""

    def twice(pair):
        x, z = pair
        return (x * x - A * z * z) ** 2, 4 * x * z * (x * x + A * z * z)

    def plus(p, q, diff):
        x, z = p
        y, w = q
        h, k = diff
        u, r = divmod((x * y - A * z * w) ** 2, h)
        assert not r
        v, r = divmod(2 * (x * w + y * z) * (x * y + A * z * w) - u * k, h)
        assert not r and v * k == (x * w - y * z) ** 2
        return u, v

    p = (fmpz(1), fmpz(0))
    q, r, t = [tuple(map(fmpz, x)) for x in (P2, Q2, DIFF)]
    for bit in bin(a)[2:]:
        mid = plus(p, q, P2)
        off = plus(p, t, DIFF)
        if bit == "0":
            p, q, r, t = twice(p), mid, plus(p, r, Q2), off
        else:
            p, q, r, t = mid, twice(q), off, plus(q, t, Q2)
    return r, t


def coordinates(a):
    (X, Z), (x1, z1) = pair(a)
    assert X.gcd(Z) == 1 and X > 0 and Z > 0
    d = Z.sqrt()
    Y = (X**3 + A * X * Z**2).sqrt()
    # Determine the sign by x(2S+2P)-x(2S-2P). The slope at P is -143/12.
    xp, zp = P2
    yp = -143 * (-2 * zp - xp) - 48 * 12**3
    x0, z0 = pair(a - 1)[0]
    lhs = (x0 * z1 - x1 * z0) * (X * zp - xp * Z) ** 2
    rhs = -4 * Y * yp * d * 12 * z0 * z1
    assert abs(lhs) == abs(rhs) and lhs
    return X, d, Y if lhs == rhs else -Y


def hom(row, x, z):
    """Divide and conquer homogeneous evaluation."""
    if len(row) == 1:
        return row[0]
    k = len(row) // 2
    return z ** (len(row) - k) * hom(row[:k], x, z) + x**k * hom(row[k:], x, z)


def main():
    p, q = orbit(data(sys.argv[1])[0])
    for r in range(1, 6):
        m = 3**r
        x = log_coordinate(145, 12, r)
        y = log_coordinate(353, 60, r)
        a = y * pow(x, -1, m) % m
        X, d, Y = coordinates(a)
        u = hom(p.coeffs(), X, d * d)
        v = Y * d**3 * hom(q.coeffs(), X, d * d)
        num, den = u + v, u - v
        assert num.gcd(den) == 1 and den.gcd(204) == 1
        if den < 0:
            num, den = -num, -den
        c = 4 * ((-1) ** r * 17 * x * pow(256, -1, m) % m)
        action = pow(int(den % (3 * m)), c, 3 * m)
        assert action == pow(int(num % (3 * m)), c, 3 * m)
        # Compare to the signed exponents only after evaluating the divisor.
        print(
            "r",
            r,
            "a",
            a,
            "den bits",
            den.bit_length(),
            "residue",
            int(den % (3 * m)),
            "power",
            c,
            "action",
            action,
            flush=True,
        )


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("assertions required")
    main()
