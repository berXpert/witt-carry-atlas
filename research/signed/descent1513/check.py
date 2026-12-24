"""E1513 split 2-descent and Cassels tangent checks. Python standard library."""
from itertools import product
from math import gcd, isqrt

n = 17 * 89
roots = (0, n, -n)
O = (1, 1, 1)
T0 = (-1, -n, n)
Tn = (n, 2, 2*n)
A = (17, 1, 17)
B = (1, 17, 17)


def strip(a, p):
    assert a
    odd = 0
    while a % p == 0:
        a //= p
        odd ^= 1
    return odd, a


def sf(a):
    s = 1
    for p in (2, 17, 89):
        odd, a = strip(a, p)
        s *= p**odd
    assert isqrt(abs(a))**2 == abs(a)
    return s if a > 0 else -s


def times(x, y):
    return tuple(sf(a*b) for a, b in zip(x, y))


def span(*columns):
    result = {O}
    for x in columns:
        result |= {times(y, x) for y in result}
    return result


def kummer(x, y):
    assert y*y == x*(x-n)*(x+n)
    return tuple(sf(x-r if x != r else 3*x*x-n*n) for r in roots)


def normalize(x):
    if x[0] < 0:
        x = times(x, T0)
    if x[1] % 2 == 0:
        x = times(x, Tn)
    return x


def odd_classes(rows, p):
    def local(a):
        odd, unit = strip(a, p)
        return odd, pow(unit, (p-1)//2, p)
    return {tuple(map(local, x)) for x in rows}


def selmer():
    assert kummer(0, 0) == T0 and kummer(n, 0) == Tn
    torsion = span(T0, Tn)
    D = (1, 17, 89, n)
    support = [a*b for a, b in product((-2, -1, 1, 2), D)]
    triples = {(a, b, sf(a*b)) for a, b in product(support, repeat=2)}
    real = {x for x in triples if x[2] > 0}
    at2 = {x for x in real if x[0] % 2}
    reduced = {normalize(x) for x in at2}
    assert tuple(map(len, (triples, real, at2, reduced))) == (256, 128, 64, 16)
    assert reduced == {(a, b, sf(a*b)) for a, b in product(D, repeat=2)}
    assert all(a % 8 == 1 for x in reduced for a in x)
    for p in (17, 89):
        assert all(p % d for d in range(2, isqrt(p)+1))
        assert odd_classes(reduced, p) == odd_classes(torsion, p)
    assert {times(x, t) for x, t in product(reduced, torsion)} == at2
    P = kummer(-1088, 34680)
    Q = kummer(-1225, -31080)
    assert normalize(P) == (17, n, 89) and normalize(Q) == (n, n, 1)
    assert len(span(T0, Tn, P, Q)) == 16
    assert span(T0, Tn, P, Q, A, B) == at2
    print("supported, real, parity at 2, normalized:", len(triples), len(real),
          len(at2), len(reduced))
    print("normalized P,Q:", normalize(P), normalize(Q))
    print("dimensions of spans (T0,Tn,P,Q), (+A,B): 4 6")


# For each i use the cyclic variables (u_j,u_k,t). Each row gives a tangent
# point, the tangent coefficients, and optionally (s, W) in s*L*L' - W^2.
# Here L' reverses the t coefficient. W uses just the first two variables.
data = {
    A: [((289, 75, 2), (17, -75, 356), None),
        ((45, 44, 1), (45, -44, -89), (1, (-44, 45))),
        ((19, 68, 1), (19, -4, -89), (17, (-68, 19)))],
    B: [((87, 91, 2), (-87, 91, -356), (1, (91, -87))),
        ((19, 68, 1), (-19, 4, 89), None),
        ((51, 8, 1), (3, -8, -89), (17, (8, -51)))],
}


def proportional(u, v):
    assert all(u) and all(v)
    assert all(x*v[0] == y*u[0] for x, y in zip(u, v))


def pairing(X, Y, local, expected):
    residue = 1
    values = []
    for i, (point, L, identity) in enumerate(data[X]):
        j, k = (i+1) % 3, (i+2) % 3
        H = (X[j], -X[k], roots[j]-roots[k])
        polar = tuple(a*b for a, b in zip(H, point))
        assert sum(a*b for a, b in zip(polar, point)) == 0
        proportional(polar, L)
        u, v = local[j], local[k]
        assert (H[0]*u*u + H[1]*v*v + H[2]) % 17 == 0
        # Cancel any common factor 17 in H before checking the local point.
        assert ((H[0]*u*u + H[1]*v*v + H[2]) // gcd(*H)) % 17 == 0
        a, b, c = L
        value = (a*u+b*v+c) % 17
        assert value
        values.append(value)
        if Y[i] == 1:
            assert identity is None
            continue
        assert Y[i] == 17
        residue = residue*value % 17
        s, (d, e) = identity
        assert s in (1, 17) and abs(c) in (89, 356)
        assert abs(a*e-b*d) in (89, 712)
        assert s*a*b == d*e
        proportional((s*a*a-d*d, s*b*b-e*e, -s*c*c), H)
    assert residue == expected and pow(residue, 8, 17) == 16
    print("tangents at 17:", tuple(values), "product:", residue, "symbol: -1")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("assertions required")
    selmer()
    # Lift zero coordinates by keeping them zero. The others are simple roots.
    assert ((-2)**2-89) % 17 == (5**2-178) % 17 == 0
    assert ((-8)**2+89) % 17 == ((-2)**2-89) % 17 == 0
    pairing(A, B, (-2, 0, 5), 10)
    pairing(B, A, (0, -8, -2), 11)
