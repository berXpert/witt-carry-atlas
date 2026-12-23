"""Exact convention checks. No arithmetic or analytic E34 data as inputs."""

from fractions import Fraction as Q


def determinant(h):
    a, b, c = h
    return a * c - b * b


def shifted(h, z, t):
    a, b, c = h
    x, y = z
    return a + t * x * x, b + t * x * y, c + t * y * y


def coordinates(h, z, u, v):
    # F omega = u omega + v eta. The second PARI height matrix is -z z^t.
    a = determinant(h)
    r2 = (determinant(shifted(h, z, -1)) - a) / v
    return a - u * r2, r2


def check_prime(p):
    p = Q(p)

    def signed(a, b):
        return (p - 1) * a + 2 * p * b, 2 * a - (p - 1) * b

    def euler_step(a, b):
        # 1 - F/p in the (omega, F omega) basis.
        return a + b, b - a / p

    assert signed(1, 0) == (p - 1, 2)
    for u, v in [(0, 2 * p), (p, -p)]:
        h, z = (3, 6, 15), (3, -6)
        r = coordinates(h, z, u, v)
        assert r[1] != 0
        for c in [-1, 2]:
            assert coordinates(shifted(h, z, c), z, u - c * v, v) == r
        for a, b in [(1, 0), (0, 1), r]:
            x, y = euler_step(*euler_step(a, b))
            assert signed(a, b) == (p * x, -p * y)
            assert signed(*signed(a, b)) == ((p + 1)**2 * a, (p + 1)**2 * b)
        # Independently evaluate both normalized directional determinants.
        directions = [(-2 * p / (p - 1), p - 1), ((p - 1) / 2, 2)]
        assert tuple(k * determinant(shifted(h, z, (u + t) / v))
                     for t, k in directions) == signed(*r)


def check_generator():
    # log_3(4)/3 through j=12. For j>=13, v_3(j)<=j/3,
    # so j-1-v_3(j) >= 4. The omitted terms vanish modulo 81.
    s = sum(Q((-3)**(j - 1), j) for j in range(1, 13))
    residue = s.numerator * pow(s.denominator, -1, 81) % 81
    assert (residue, pow(residue, -2, 81)) == (16, 25)


if __name__ == "__main__":
    for prime in (3, 5, 7):
        check_prime(prime)
    check_generator()
    print("OK: rank zero, height translation, Euler and directional formulas, log_3(4)/3")
