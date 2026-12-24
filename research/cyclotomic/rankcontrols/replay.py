"""13.21. Recompute exact layers and independent heights, then compare GP data."""
import json
import sys
from fractions import Fraction as Q
from math import comb, gcd, isqrt
from pathlib import Path

here = Path(__file__).resolve().parent
cyclo = here.parent
sys.path[:0] = [str(cyclo), str(cyclo.parent / "signed/atlas")]
from astra.carry import recover, residue
from audit import kernel, path, solve
from heights import bernardi as h
from vela.symbols import divide, modulus, moment

MOD = 3**10
POINTS = {5: (-4, 6), 7: (25, 120)}


def evaluate(P, m):
    """Bernardi on mP, checking smooth reduction also at 2 on odd twists."""
    x, y = P
    assert y*y == x**3 + h.A*x and m in (4, 8)
    for _ in range(m.bit_length() - 1):
        x, y = h.add((x, y), (x, y))
    b = isqrt(x.denominator)
    assert b*b == x.denominator and b**3 == y.denominator and b % 3 == 0
    assert gcd(3*x.numerator**2 + h.A*b**4, 2*y.numerator, -2*h.A) == 1
    t = -x/y
    z, S = h.formal(t)
    L = z*pow(m, -1, h.M) % h.M
    B = 2*(h.log_unit(b/t)-S)*pow(m*m, -1, h.M) % h.M
    return L, B


def height(d):
    h.A = -d*d
    P = tuple(map(Q, POINTS[d]))
    L, B = evaluate(P, 4)
    assert (L, B) == evaluate(P, 8)
    assert evaluate((P[0], -P[1]), 4) == (-L % h.M, B)
    assert L % 3 == B % 3 == 0 and L % 9
    Z = -L*L % h.M
    u = (9**5-1)//4
    v = 3*u+1
    c = residue(Q(comb(2*u, u), comb(2*v, v)), MOD)
    c = c*pow(residue(Q(d*d, 4), MOD), u-v, MOD) % MOD
    a = B//3
    b = Z//9 * pow(c, -1, MOD) % MOD
    ell = h.log_unit(Q(4))//3
    R = [w*pow(ell, -1, MOD) % MOD for w in (2*a+6*b, 2*a-2*b)]
    print("height", d, "L B -L^2 mod", h.M, L, B, Z, "c mod", MOD, c)
    return [[B, Z], c, R]


def extract(row, n, r, scale, central):
    """Divide the integer row first. Restore the 2-power denominator last."""
    q = [(-1)**(1+n//2)*x for x in row]
    for i in range(n-1, 0, -2):
        q = divide(q, i)
    levels = range(n, 0, -2)
    D = modulus(levels)
    assert len(D) == len(q) and Q(sum(q), scale) == 2*central
    rem = [a-q[-1]*b for a, b in zip(q, D)]
    value = recover(levels, r, [moment(rem, k) for k in range(r+1)])
    m = 3**len(levels)
    assert value == moment(q, r) % m
    return value*pow(scale, -1, m) % m


def layers(d, rank, D, conductor, central, table):
    if d == 1:
        delta, weights = 1, [(0, 1)]
    else:
        delta, weights = kernel(d)
    assert D == delta
    scale = 2 if D == d else 4

    def raw(a, b):
        return sum(s*sum(table[i] for i in path(a*D + u*b, b*D)) for u, s in weights)

    assert Q(raw(0, 1), 2*scale) == central
    assert bool(central) == (rank == 0)
    archive = json.loads((cyclo / "vela/theta.json").read_text()) if rank == 2 else None
    values = []
    previous = {}
    for n in range((4, 10, 8)[rank]+1):
        size = 3**n
        b = 3*size
        row = [raw(pow(4, j, b), b) for j in range(size)]
        if n == 0:
            assert Q(row[0], scale) == -2*central
        else:
            if archive:
                assert row == [scale*x for x in archive[str(n)]]
            k = next(i for i in range(size) if conductor*pow(4, i, b) % b in (1, b-1))
            assert all(x == (-1)**rank*row[(k-j) % size] for j, x in enumerate(row))
            if n >= 2:
                assert [sum(row[j::size//3]) for j in range(size//3)] == [-x for x in previous[n-2]]*3
            a = extract(row, n, rank, scale, central)
            inv = extract([row[0]] + row[:0:-1], n, rank, scale, central)
            m = 3**((n+1)//2)
            assert inv == ((-1)**rank*a) % m
            if n > 2:
                assert a % (m//3) == values[-2]
            values.append(a)
        previous[n] = row
    print("layers", d, values, "inverse final", [((-1)**rank*x) % m for x in values[-2:]])
    return values


def main():
    table = solve()
    heights = {d: height(d) for d in POINTS}
    data = [json.loads(s) for s in (here / "pari.jsonl").read_text().splitlines()]
    assert [v[0] for v in data] == [1, 10, 58, 82, 5, 7, 34]
    for d, r, D, e, N, tam, four_s, H, A, direct in data:
        assert e == (1 if D % 3 == 1 else -1) and D % 3
        assert r == (2 if d == 34 else int(d in POINTS))
        s = Q(four_s, 4)
        exact = layers(d, r, D, N, s, table)
        assert exact == [A[i % 2] % 3**(1+i//2) for i in range(len(exact))]
        if not r:
            R = [2, 2]
            assert A == [residue(2*s, MOD)]*2 and not H and not direct
        elif r == 1:
            assert heights[d] == H and direct == A
            R = H[-1]
            assert all(x % 3 for x in A)
            wrong = [A[0], e*A[1] % MOD]
            assert (wrong[1] % 3 == exact[1]) == (e == 1)
            assert ((isqrt(D//d)*A[0]) % 3 == exact[0]) == (D == d)
        else:
            old, analytic = json.loads((cyclo / "regulators/pari.json").read_text())
            assert H == [[], old[3], old[-1]] and A == analytic
            R = H[-1]
        det = (A[0]*R[1]-A[1]*R[0]) % MOD
        scalar = A[0]*pow(R[0], -1, MOD) % MOD
        factor = Q(tam, 8)
        assert det == 0 and scalar == residue(factor*(4 if d == 82 else 1), MOD)
        print("compare", d, "s", s, "A", A, "R", R, "det", det, "u", scalar, "local", factor)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    main()
