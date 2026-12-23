"""Elementary witnesses only. Run descent.gp for the class group and prime data."""

from itertools import product

DEN = 19652
A = (496213, 280041, 59245, 2601, -935, -51, -47, 1)
B = (12759061, -1606551, 132651, -2601, 91035, -14025, 2193, -343)


def mul(a, b):
    """Multiply integral coefficient vectors modulo z^8 - 1734*z^4 - 250563."""
    c = [0] * 15
    for i, j in product(range(8), repeat=2):
        c[i+j] += a[i] * b[j]
    for i in range(14, 7, -1):
        c[i-4] += 1734 * c[i]
        c[i-8] += 250563 * c[i]
    return tuple(c[:8])


def verify_unit(a):
    # Traces of powers of the multiplication matrix for a/DEN, then Newton sums.
    columns = [tuple(int(i == j) for i in range(8)) for j in range(8)]
    traces, coeff = [0], [1]
    for k in range(1, 9):
        columns = [mul(a, col) for col in columns]
        trace, rem = divmod(sum(col[i] for i, col in enumerate(columns)), DEN**k)
        assert rem == 0
        traces.append(trace)
        value, rem = divmod(-sum(coeff[k-i]*traces[i] for i in range(1, k+1)), k)
        assert rem == 0
        coeff.append(value)
    assert coeff[-1] == 1  # integral characteristic polynomial and unit norm


def conjugate(a):
    return tuple(c * (-1)**i for i, c in enumerate(a))


def depth(num, den):
    """v(num/den - 1) for a local unit denominator. v(z) = 1 and v(3) = 8."""
    assert den[0] % 3
    values = []
    for i, (a, b) in enumerate(zip(num, den)):
        d = a-b
        if d:
            while d % 3 == 0:
                d //= 3
                i += 8
            values.append(i)
    return min(values)  # distinct modulo 8


def reduction(p):
    def add(P, Q):
        if P is None or Q is None:
            return Q if P is None else P
        x, y = P
        a, b = Q
        if x == a:
            if (y+b) % p == 0:
                return None
            slope = (3*x*x - 34**2) * pow(2*y, -1, p)
        else:
            slope = (y-b) * pow(x-a, -1, p)
        t = (slope**2-x-a) % p
        return t, (slope*(x-t)-y) % p

    pts = {(x,y) for x,y in product(range(p), repeat=2)
           if (y*y - x**3 + 34**2*x) % p == 0} | {None}
    triples = {add(add(T,T),T) for T in pts}
    P, Q = (-2 % p, 48 % p), (-16 % p, 120 % p)
    assert P in pts and Q in pts
    lines = (P, Q, add(P,Q), add(P,(Q[0], -Q[1] % p)))
    return len(pts), tuple(int(T in triples) for T in lines)


def main():
    if not __debug__:
        raise RuntimeError("Run with Python assertions enabled")
    for x, y in ((-2,48), (-16,120)):
        assert y*y == x**3 - 34**2*x
    verify_unit(A)
    verify_unit(B)
    C = mul(A,B)
    h = (1,0,0,1,0,0,0,0)
    w_den = mul(conjugate(C), mul(h,mul(h,h)))
    depths = tuple(depth(a,conjugate(a)) for a in (A,B,C)) + (depth(C,w_den),)
    assert depths == (7, 7, 9, 11)
    print("Unit norm and integrality verified, local depths", depths)
    assert reduction(3) == (4,(1,1,1,1))
    assert reduction(11) == (12,(0,0,1,0))
    assert reduction(23) == (24,(1,0,0,0))
    print("Enumerated [3]E at 3, 11, 23. All four rational lines detected.")
    print("Run descent.gp separately to certify class group and prime decomposition.")


if __name__ == "__main__":
    main()
