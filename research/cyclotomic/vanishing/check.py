"""Cubic local symbols in Phi(E[9]) by Steinberg reduction, up to common sign."""
from functools import cache
from pathlib import Path
import sys

base = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(base / "local"), str(base / "robertnorm")]
import local as L
import orbit

L.configure(1)
L.f = L.field()
s, i = L.s, L.i
cut = L.cut
# Index Teichmueller units by powers of the lift of 1+i.
g = (1 + i) ** 9
assert g**8 == 1 and g**4 == -1
teich = [g**j for j in range(8)]
index = {tuple(x % 3 for x in t.coeff(0)): j for j, t in enumerate(teich)}
assert len(index) == 8
limit = 108


@cache
def uniform(j, a):
    """{s,1-[g^a]s^j}, with {s,1-i*s^108} set to 1."""
    if j > limit or j % 3:
        return 0
    if j == limit:
        return teich[a].coeff(0)[1] % 3
    # Remove a cube. Remaining factors are all at depths > 72.
    d, b = j // 3, (3 * a) % 8
    return -sum(t * uniform(72 + t * d, (t * b) % 8)
                for t in range(1, 36 // d + 1)) % 3


@cache
def pair(j, a, k, b):
    """{1-X,1-Y} with X=[g^a]s^j, Y=[g^b]s^k."""
    if j + k > limit:
        return 0
    d, c = j + k, (a + b) % 8
    return (-j * uniform(d, c) - pair(k, b, d, c) + pair(j, a, d, c)) % 3


@cache
def factor_inverse(j, a):
    return cut((1 - teich[a] * s**j).inv())


def factors(u):
    u = cut(u)
    out = []
    assert tuple(x % 3 for x in u.coeff(0)) == (1, 0)
    while True:
        j, _ = L.leading(u.a - 1)
        k, _ = L.leading(u.b)
        d = min(j, k)
        if d >= limit:
            return out
        v = (u - 1).coeff(d % 72)
        a = index[tuple((- (x // 3**(d // 72))) % 3 for x in v)]
        assert d > 0 and (not out or d > out[-1][0])
        out.append((d, a))
        u = cut(u * factor_inverse(d, a))


def symbol(u, v):
    return sum(pair(j, a, k, b) for j, a in u for k, b in v) % 3


def main(gp):
    p, q = orbit.orbit(orbit.data(gp)[0])
    h = cut(orbit.odd_series(L, p, q))
    assert int(h.a[7]) % 3 == 2
    c = next(n for n in (1, 4, 7) if (n*n - 34) % 9 == 0) * i
    f = factors((1 + c*s)/(1 - c*s))
    M = symbol(factors(L.miller()), f)
    assert M
    print("order 9, e=72, cube cutoff 108, {M,f} =", M)
    # Remainder check for 3/s^72, including the critical last coefficient.
    assert L.leading(cut(3 - s**72).a)[0] >= 108
    pts = [L.R(0), s]
    for _ in range(7):
        pts.append(cut(L.add(pts[-1], s)))
    assert cut(L.add(pts[-1], s)) == 0
    values = {}
    for x in range(9):
        for y in range(9):
            if x % 3 == y % 3 == 0:
                continue
            z = cut(L.add(pts[x], i*pts[y]))
            row = factors(L.act(z, h))
            v = symbol(row, f)
            assert (v + symbol(f, row)) % 3 == 0
            values[x, y] = (v * M) % 3
    print("symbols {h([x+iy]T),f}/{M,f} in additive coordinates, rows x, columns y")
    for x in range(9):
        print(" ".join(str(values.get((x, y), ".")) for y in range(9)))
    blocks = [0, 0, 0]
    for (x, y), v in values.items():
        assert values[x, -y % 9] == v
        assert (values[-x % 9, -y % 9] + v) % 3 == 0
        norm = (x*x + y*y) % 9
        ell = next(j for j in range(3) if pow(4, j, 9) in (norm, 9 - norm))
        blocks[ell] = (blocks[ell] + v * x * pow(norm, -1, 3)) % 3
    k = sum(j * b for j, b in enumerate(blocks)) % 3
    print("blocks", blocks, "mass", sum(blocks) % 3, "first moment", k)
    assert sum(blocks) % 3 == 0 and k == 2


if __name__ == "__main__":
    if not __debug__ or len(sys.argv) != 2:
        raise SystemExit("python3 -B check.py /path/to/gp (assertions required)")
    main(sys.argv[1])
