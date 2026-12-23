"""Exact tame branch via the level-32 Hecke table and a discriminant-8 twist."""
from math import comb
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from vela.symbols import solve, path

p = 17
m = p**2


def main():
    if not __debug__:
        raise RuntimeError("Assertions required")
    table = solve()
    # s(a/m) = sum chi_8(r) M(a/m + r/8) / 8.
    v = [0]*p
    points = 1 + sum((y*y-x**3+4*x) % p == 0 for x in range(p) for y in range(p))
    assert points == 16
    for a in range(1, (m+1)//2):
        if a % p == 0:
            continue
        delta = 1 if pow(a, 8, p) == 1 else -1
        j = ((1 - pow(a, p-1, m))//p) % p
        assert pow(a, p-1, m) == pow(1+p, (p-1)*j, m)
        v[j] += delta * sum(sign * sum(table[i] for i in path(8*a+r*m, 8*m))
                            for r, sign in [(1,1), (3,-1), (5,-1), (7,1)])
    moments = [sum(comb(j,k)*v[j] for j in range(p)) for k in range(3)]
    assert moments == [0, 544, 4712] and moments[2] % p == 3
    # For every primitive wild character, expand at a primitive p-th root.
    for h in range(1, p):
        w = [sum(comb((j*h) % p,k)*v[j] for j in range(p)) for k in range(3)]
        assert [z % p for z in w] == [0, 0, 3*h*h % p]
    print("E2 trace", 1+p-points)
    print("Tame row", v)
    print("Moments", moments)
    print("Every primitive wild value has normalized valuation 2/16.")


if __name__ == "__main__":
    main()
