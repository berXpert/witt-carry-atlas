"""Weighted polynomial checks for the two-run restart in s=x-1."""
from fractions import Fraction
from math import comb


class Poly(dict):
    """Monomial keys store (weight, sorted variable names), with an exclusive cap."""
    cap = 144

    def __add__(self, other):
        result = Poly(self)
        for key, value in other.items():
            result[key] = result.get(key, 0) + value
            if not result[key]:
                del result[key]
        return result

    def __sub__(self, other):
        return self + (-1)*other

    def __neg__(self):
        return (-1)*self

    def __rmul__(self, number):
        return Poly({k: number*v for k, v in self.items() if number*v})

    def __mul__(self, other):
        result = Poly()
        for (w, m), a in self.items():
            for (v, n), b in other.items():
                if w+v < self.cap:
                    key = w+v, tuple(sorted(m+n))
                    result[key] = result.get(key, 0) + a*b
        return Poly({k: v for k, v in result.items() if v})

    def __pow__(self, power):
        assert power > 0
        if power == 1:
            return self
        p = self**(power//2)
        return p*p if power%2 == 0 else (p*p)*self

    def jet(self, end):
        """Reduce only combined coefficients in Z_(3) below end."""
        assert end <= self.cap
        out = Poly()
        for key, a in self.items():
            if key[0] < end:
                assert a.denominator%3
                c = (a.numerator * a.denominator) % 3
                if c:
                    out[key] = c
        return out


def variable(name, weight):
    return Poly({(weight, (name,)): 1})


def divided(b, j, z, end):
    """F_(j+1) - F_j, expanded over the rationals."""
    q = 3**j
    degree = min(3*q, (end-1)//min(z)[0])
    out = Poly()
    for i in range(1, degree+1):
        def coeff(n):
            if n < i:
                return 0
            return Fraction(comb(n, i)*b**(n-i), n)
        out += (coeff(3*q)-coeff(q)) * z**i
    return out


def delta(b, j, z, end):
    return divided(b, j+2, z, end) - divided(b, j, z**3, end)


def first_rows():
    Poly.cap = 36
    A, W = variable('A', 1), variable('W', 2)
    L = W-A**2
    Z = A+L
    X = (A**3 - divided(0, 1, A, 6) - divided(1, 0, Z, 6)).jet(6)
    assert X == (-Z**2 + A**3 - A**2*L - A*L**2).jet(6)
    X += variable('eX', 6)
    Y = (Z**3 - divided(1, 1, Z, 7) - divided(1, 0, X, 7)
         - delta(0, 0, A, 7)).jet(7)
    assert Y == (W**3 + A**4*W).jet(7)
    print('Rational restart: X below 6, Y below 7')

    X, Y, Z = variable('X', 2), variable('Y', 6), variable('Z', 1)
    x = (X**3 - divided(1, 1, X, 9) - divided(1, 0, Y, 9)).jet(9)
    assert x == (X**3+X**4).jet(9)
    x += variable('ex', 9)
    y = (Y**3 - divided(1, 1, Y, 20) - divided(1, 0, x, 20)
         - delta(1, 0, X, 20)).jet(20)
    assert (y+x**2).jet(20) == Y**3
    print('Rational restart: x below 9, R below 20')

    x, R = variable('x', 6), variable('R', 18)
    y = -x**2+R
    z = (x**3 - divided(1, 1, x, 36) - divided(1, 0, y, 36)
         - delta(1, 2, Z, 36)).jet(36)
    assert z == (x**3+Z**27+x**5-x**2*R).jet(36)
    print('Rational restart: z below 36, including coefficient +1 on Z^27')


def third_pair(old_row, cutoff):
    Poly.cap = 144
    Z, R = variable('Z', 1), variable('R', 18)
    x = -Z**6 + variable('ex', 8)
    y = -x**2 + R
    z = (x**3 + old_row*Z**27 + x**5 - x**2*R).jet(cutoff) + variable('ez', cutoff)
    t = (y**3 + y**4 - z**2).jet(54) + variable('et', 54)
    xx = (z**3 + z**4 - t**2).jet(90) + variable('e3', 90)
    yy = (t**3 + t**4 - xx**2).jet(144)
    gap = (yy-x**20*R).jet(144)
    if cutoff == 33:
        assert min(gap)[0] == 141
        assert gap.jet(142) == (-Z**108*variable('ez', 33)).jet(142)
    else:
        assert cutoff == 36 and not gap
    S = (t-z**2).jet(54)
    assert (S + old_row*x**3*Z**27-x**5*R).jet(18+cutoff) == {}
    assert min(S)[0] == (45 if old_row else 48) and min(yy)[0] == 138
    print('z cutoff', cutoff, 'old term multiplier', old_row, 'first weights S,Y3:',
          min(S)[0], min(yy)[0], 'error:', min(gap)[0] if gap else '>=144')


def kernel(b, j, u, end):
    """(b+u)^(q-1) - (b+u)^(3q-1) for b in {1,-1}."""
    q = 3**j
    result = Poly()
    assert b in (1, -1)
    for i in range(1, min(3*q, (end-1)//min(u)[0]+1)):
        # Both exponents of b are congruent to i modulo two.
        c = b**(i%2)
        value = (c*(comb(q-1,i)-comb(3*q-1,i)))%3
        if value:
            result += value * u**i
    return result.jet(end)


def derivatives():
    Poly.cap = 87
    X = variable('X', 2)
    x = X**3+variable('ex', 8)
    R = variable('R', 18)
    y = -x**2+R
    z = x**3+variable('ez', 27)
    t = z**2+variable('et', 45)
    U0 = variable('U0', 1)
    U1 = (kernel(1, 1, X, 9)*U0).jet(9)+variable('e1', 9)
    assert U1.jet(9) == X**3*U0
    V1 = (kernel(1, 0, x, 21)*U1 + kernel(1, 2, X, 21)*U0).jet(21)+variable('f1', 21)
    assert V1.jet(21) == (x*U1).jet(21)
    U2 = {}
    for b in (1, -1):
        U2[b] = (kernel(1, 1, x, 33)*U1 + kernel(b, 0, y, 33)*V1).jet(33)
    assert U2[-1].jet(26) == (-x**3*U1).jet(26)
    assert U2[1] == ((x*R-x**4)*U1).jet(33)
    print('First derivative weights after a: U1, U2 internal, U2 terminal:',
          min(U1)[0], min(U2[1])[0], min(U2[-1])[0])
    U = U2[1]+variable('e2', 33)
    V = (kernel(1, 0, z, 51)*U + kernel(1, 1, y, 51)*V1).jet(51)+variable('f2', 51)
    assert V.jet(51) == (z*U-x**7*U1).jet(51)
    for b in (1, -1):
        result = (kernel(1, 1, z, 87)*U + kernel(b, 0, t, 87)*V).jet(87)
        expected = (-x**4*R if b == 1 else x**7)*z**2*U1
        assert result == expected.jet(87)
        print('U3 sign', b, 'first formal weight after a:', min(result)[0],
              'R-dependent:', any('R' in m for _, m in result))


def omitted_bounds():
    def L(j):
        return (9, 21, 27)[j%3]*9**(j//3)

    def before(i):
        return min(Fraction(L(i+r-1) * (2 if r%2 else 1), 3**((r+1)//2))
                   for r in range(1, 7))

    def direct(i, h0):
        return min(Fraction(L(2*h+i), 2*3**h) for h in range(h0, h0+3))

    print('i, minimum pre-zero bound, minimum direct bound, required bound')
    for i, target in enumerate([6, 7, 9, 20, 36, 54, 108, 162, 324, 486, 972, 1458]):
        d = direct(i, 3 if i < 6 else 1)
        assert min(before(i), d) >= target
        if i >= 6:
            assert min(3**i, L(i-2)) >= target
        print(i, before(i), d, target)


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Enable assertions')
    omitted_bounds()
    first_rows()
    for multiplier in (1, 0, -1):
        for end in (33, 36):
            third_pair(multiplier, end)
    derivatives()
