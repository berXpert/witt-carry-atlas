"""Compare a Frobenius correction and the actual complementary action at a pole."""

from pathlib import Path
import sys

from flint import fq_default_ctx

base = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(base))
from inert.inert import strict, strict_pair
from robertnorm.orbit import orbit, data

from flint import fmpz_mod_poly_ctx, fq_default_poly_ctx
from search import pole
from tame import check, tame


def plus(P, Q):
    if P is None:
        return Q
    if Q is None:
        return P
    x, y = P
    u, v = Q
    if x == u and y == -v:
        return None
    s = (3 * x * x - 1156) / (2 * y) if x == u else (v - y) / (u - x)
    w = s * s - x - u
    return w, s * (x - w) - y


def multiple(P, n):
    Z = None
    for b in bin(n)[2:]:
        Z = plus(Z, Z)
        if b == "1":
            Z = plus(Z, P)
    return Z


def field(p, m):
    R = fmpz_mod_poly_ctx(p)
    for t in range(1, 500):
        f = R([t * t + 1, 0, 0, -2 * t, 0, 0, 1])
        if f.is_irreducible():
            break
    K = fq_default_ctx(modulus=f, fq_type="FQ_NMOD")
    z = K.gen()
    i = z**3 - t
    assert i * i == -1
    u = z + z.frobenius(3)
    assert u.frobenius(3) == u and u.frobenius() != u
    for j in range(100):
        x = u + j
        v = x**3 - 1156 * x
        y = v.sqrt()
        if y.frobenius(3) != y:
            continue
        if y.to_list() > (-y).to_list():
            y = -y
        W = multiple((x, y), (p**3 + 1) // (3 * m))
        if multiple(W, m) is None:
            continue
        assert multiple(W, 3 * m) is None
        T = (-W[0], i * W[1])
        assert tuple(c.frobenius(2) for c in T) == multiple(T, (-p) % (3 * m))
        return K, i, T, t
    raise AssertionError("no point")


def miller(B, m, p):
    # The x-coordinates lie in F_p. All vertical factors are real.
    def line(U, V):
        x, y = U
        u, v = V
        if x == u and y == -v:
            return x**0
        s = (3 * x * x - 1156) / (2 * y) if x == u else (v - y) / (u - x)
        return (13872 - y - s * (578 - x)) / (s * x - y)

    U = B
    z = B[0] ** 0
    for b in bin(m)[3:]:
        z = z * z * line(U, U)
        U = plus(U, U)
        if b == "1":
            z *= line(U, B)
            U = plus(U, B)
    assert U is None
    return z ** ((p * p - 1) // m)


def evaluate(K, i, T, p, m, f, g):
    poly = fq_default_poly_ctx(K)
    F, G = [poly([int(c) % p for c in h.coeffs()]) for h in (f, g)]
    N = 3 * m
    T1 = multiple(T, m)
    if (m % 4) == 3:
        T1 = T1[0], -T1[1]
    rho = tame(*T1)
    table = {s * pow(4, j, N) % N: j for j in range(m) for s in (1, -1)}
    t = table[p * p % N] // (m // 3)
    assert t in (1, 2) and table[p * p % N] == t * (m // 3)
    A = [None]
    for _ in range(1, N):
        A.append(plus(A[-1], T))
    B = [None] + [(-x, i * y) for x, y in A[1:]]
    U = C = V = K.one()
    count = 0
    for a in range(1, N // 2 + 1):
        for b in range(N):
            norm = (a * a + b * b) % N
            if norm % 3 == 0:
                continue
            R = (a * pow(norm, -1, m) + m // 2) % m - m // 2
            R0 = (R + 1) % 3 - 1
            ell = table[norm]
            x, y = plus(A[a], B[b])
            v, z = F(x), y * G(x)
            H = ((v + z) / (v - z)) ** 2
            U *= H ** (-ell * R)
            V *= H**R0
            C *= H ** (t * ((R - R0) // 3) - R * (ell < t * (m // 3)))
            count += 1
    assert count == 4 * m * m - m
    assert V == rho**3
    # C is the distinguished m-th root, before reduction.
    C *= rho**t
    q = p * p
    assert C**m == U.frobenius(2) / U
    L = U ** ((q - 1) // m) / C
    M = miller(A[3], m, p)
    assert M**m == 1 and M ** (m // 3) != 1 and L**m == 1
    assert U ** ((q**3 - 1) // m) == L**3
    return L, M


def witness(r, f, g):
    m = 3**r
    x, a = strict(r)
    p, aa, n, b = pole(r, f, g)
    assert (aa - a) % m == 0
    print("r", r, "p", p, "a", aa, "n", n, "pole quotient", b, flush=True)
    K, i, T, t = field(p, m)
    L, M = evaluate(K, i, T, p, m, f, g)
    num, z = strict_pair(a, 3 * m)
    assert z == 0
    c = 4 * (((-1) ** r * 17 * x * pow(256, -1, m)) % m)
    total = pow(num, 256 * c, 3 * m)
    own = pow(p, c, 3 * m)
    other = total * pow(own, -1, 3 * m) % (3 * m)

    def exp(v):
        k = 0
        for j in range(r):
            (k,) = [
                h
                for h in (k, k + 3**j, k + 2 * 3**j)
                if pow(-2, h, 3 ** (j + 2)) == v % 3 ** (j + 2)
            ]
        return k

    k = exp(total)
    ko = exp(other)
    assert own != 1 and pow(own, 3, 3 * m) == 1
    s = (-((p + 1) // m)) % 3
    digit = s * c % 3
    assert (ko - k) % m == digit * (m // 3)
    assert L * M**ko == M ** (digit * (m // 3))
    assert all(L * M ** (k + j * m // 3) != 1 for j in (1, 2))
    print(
        "field",
        t,
        "own",
        own,
        "other",
        other,
        "k",
        k,
        "other k",
        ko,
        "digit",
        digit,
        "L",
        L,
        "M",
        M,
        flush=True,
    )
    assert L * M**k == 1 and L * M**ko != 1 and (L * M**ko) ** 3 == 1


if __name__ == "__main__":
    if not __debug__ or len(sys.argv) != 2:
        raise SystemExit("usage: python3 -B test.py /path/to/gp")
    f, g = orbit(data(sys.argv[1])[0])
    check(sys.argv[1], f, g)
    for r in range(1, 6):
        witness(r, f, g)
