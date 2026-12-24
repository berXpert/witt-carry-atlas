"""The ordinary E89 tame quadratic branch and E1513 Selmer lower bound."""
from math import comb
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "cyclotomic"))
from vela.symbols import solve, path

p, m = 17, 289
P, Q = (-1088, 34680), (-1225, -31080)


def quadratic(a, q):
    assert a % q
    return 1 if pow(a, (q - 1)//2, q) == 1 else -1


def multiple(R, n, q):
    """Small multiples by repeated addition. None is infinity."""
    x, y = (z % q for z in R)
    T = None
    for _ in range(n):
        if T is None:
            T = (x, y)
            continue
        u, v = T
        if x == u and (y + v) % q == 0:
            T = None
            continue
        if x == u:
            slope = (3*x*x - 1513**2)*pow(2*y, -1, q)
        else:
            slope = (v-y)*pow(u-x, -1, q)
        w = (slope*slope - x - u) % q
        T = (w, (slope*(x-w) - y) % q)
    return [0] if T is None else list(T)


def main():
    if not __debug__:
        raise RuntimeError("Assertions required")
    assert all(y*y == x**3 - 1513**2*x for x, y in (P, Q))
    for q, expected in [(1019, [[193, 933], [0]]), (3331, [[0], [1159, 2667]])]:
        assert all(q % r for r in range(2, q))
        assert q % 4 == 3 and (q+1) % p == 0 and 2*1513 % q
        # x and -x give opposite right hand sides, hence #E(F_q) = q+1.
        images = [multiple(R, (q+1)//p, q) for R in (P, Q)]
        assert images == expected
        print("E1513 projections", q, images)

    points = 1 + sum((y*y - x**3 + 89**2*x) % p == 0
                     for x in range(p) for y in range(p))
    assert points == 16
    table = solve()
    row = [0]*p
    for a in range(1, (m+1)//2):
        if a % p == 0:
            continue
        j = ((1 - pow(a, p-1, m))//p) % p
        assert pow(a, p-1, m) == pow(1+p, (p-1)*j, m)
        symbol = sum(quadratic(v, 89)*sum(table[i] for i in path(89*a + m*v, 89*m))
                     for v in range(1, 89))
        row[j] += quadratic(a, p)*symbol
    moments = [sum(comb(j, k)*row[j] for j in range(p)) for k in range(3)]
    assert moments == [0, 408, 3640]
    for h in range(1, p):
        w = [sum(comb((j*h) % p, k)*row[j] for j in range(p)) for k in range(3)]
        assert w[0] == 0 and w[1] % p == 0 and w[2] % p == 2*h*h % p
    print("E89 trace", 1+p-points)
    print("Tame row", row)
    print("Moments", moments)
    print("All 16 primitive wild values have v17 = 2/16.")


if __name__ == "__main__":
    main()
