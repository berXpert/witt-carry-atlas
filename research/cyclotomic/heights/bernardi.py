"""Independent 3-adic Bernardi heights on E34. Standard library only."""

from fractions import Fraction as Q
from math import comb, isqrt

A = -1156
P_POINT = Q(-2), Q(48)
Q_POINT = Q(-16), Q(120)
N = 14  # absolute precision for log and heights
M = 3**N
K = 10  # absolute precision for c where F omega = 3 c eta


def add(U, V):
    """Chord and tangent for the nonexceptional pairs in this computation."""
    x, y = U
    u, v = V
    slope = (3*x*x + A)/(2*y) if U == V else (v-y)/(u-x)
    X = slope*slope - x - u
    Y = slope*(x-X) - y
    assert Y**2 == X**3 + A*X
    return X, Y


def residue(q):
    return q.numerator * pow(q.denominator, -1, M) % M


def log_unit(q):
    """Log of a 3-adic unit, with log(-1) = 0."""
    u = residue(q)
    assert u % 3
    z = (u if u % 3 == 1 else -u) - 1
    return residue(sum((-1)**(j-1)*Q(z**j, j) for j in range(1, 2*N+1)))


def formal(t):
    """Return log_E(t), log(sigma(t)/t). See README for tail bounds."""
    w = [comb(2*j, j)*A**j for j in range(9)]
    zeta = [1] + [Q(-w[j], 2*(4*j-1)) for j in range(1, len(w))]
    L = sum(a*t**(4*j+1)/(4*j+1) for j, a in enumerate(w))
    S = sum(t**(4*j)/(4*j) * sum(zeta[i]*w[j-i] for i in range(j+1))
            for j in range(1, len(w)))
    return residue(L), residue(S)


def evaluate(U, m):
    assert U[1]**2 == U[0]**3 + A*U[0]
    V = U
    assert m in (2, 4, 8)
    for _ in range(m.bit_length()-1):
        V = add(V, V)
    x, y = V
    e = isqrt(x.denominator)
    assert e**2 == x.denominator and e**3 == y.denominator
    assert e % 3 == 0
    for prime in (2, 17):
        # Bad fibers have only (0,0) singular. A denominator gives infinity.
        assert e % prime == 0 or x.numerator % prime or y.numerator % prime
    t = -x/y
    local_log, correction = formal(t)
    global_log = log_unit(e/t)
    L = local_log * pow(m, -1, M) % M
    B = 2*(global_log-correction)*pow(m*m, -1, M) % M
    unit_e = e
    while unit_e % 3 == 0:
        unit_e //= 3
    away = log_unit(Q(unit_e))
    at_three = (-log_unit(t*unit_e/e) - correction) % M
    assert (away + at_three - global_log + correction) % M == 0
    return L, B, e, away, at_three, correction


def frobenius_unit(m, digits):
    """Unit ratio in the s=x^(-1/2) coordinate."""
    modulus = 3**digits
    u = (9**m-1)//4
    v = 3*u+1

    def unit_product(n):
        a = (-1)**(n//modulus)
        for j in range(1, n % modulus + 1):
            if j % 3:
                a = a*j % modulus
        return a

    return (unit_product(v)**2 * pow(unit_product(2*v), -1, modulus)
            * pow(-A//4, u-v, modulus)) % modulus


def main():
    if not __debug__:
        raise RuntimeError("Run without -O to retain the controls.")
    points = {
        "P": P_POINT,
        "Q": Q_POINT,
        "P+Q": add(P_POINT, Q_POINT),
        "P-Q": add(P_POINT, (Q_POINT[0], -Q_POINT[1])),
    }
    data = []
    print(f"mod 3^{N} = {M}")
    print("point L B e log(e) -log(sigma) log(sigma/t) at m=4")
    for name, U in points.items():
        row = evaluate(U, 4)
        print(name, *row)
        assert row[:2] == evaluate(U, 2)[:2] == evaluate(U, 8)[:2]
        data.append(row[:2])
    (l, a), (k, d), (plus, f), (minus, g) = data
    assert (l+k-plus) % M == (l-k-minus) % M == 0
    assert (f+g-2*a-2*d) % M == 0
    b = (f-a-d)*pow(2, -1, M) % M
    W = (l*l % M, l*k % M, k*k % M)
    B = (a, b, d)
    assert (W[0]*W[2] - W[1]**2) % M == 0
    print("W", *W)
    print("B", *B)
    Y = (a*d-b*b) % M
    Z = (2*b*l*k-a*k*k-d*l*l) % M
    assert ((a+W[0])*(d+W[2]) - (b+W[1])**2 - Y + Z) % M == 0
    print("Reg(omega,eta)", Y, Z)
    # Direct central binomials for the first six ratios, including m=5.
    for j in range(6):
        u = (9**j-1)//4
        v = 3*u+1
        exact = Q(comb(2*u, u), comb(2*v, v)*289**(v-u))
        assert residue(exact) % 3**K == frobenius_unit(j, K)
    c = frobenius_unit(K//2, K)
    assert c == frobenius_unit(K//2+1, K)
    print(f"c mod 3^{K}", c)
    assert Y % 9 == Z % 27 == 0
    assert N >= K+3
    r1 = Y//9 % 3**K
    r2 = Z//27 * pow(c, -1, 3**K) % 3**K
    print(f"Reg(omega,Fomega)/9 mod 3^{K}", r1, r2)
    print("controls OK")


if __name__ == "__main__":
    main()
