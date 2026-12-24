"""Conductor 89^2, quadratic tame component. Python 3.9+, standard library."""
from math import comb
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "cyclotomic"))
from vela.symbols import path, solve

p, q = 89, 17
m = p**2


def chi(a, prime):
    assert a % prime
    return 1 if pow(a, (prime-1)//2, prime) == 1 else -1


def main():
    if not __debug__:
        raise RuntimeError("Assertions required")
    table = solve()
    points = 1 + sum((y*y-x**3+q*q*x) % p == 0
                     for x in range(p) for y in range(p))
    assert points == 80

    def symbol(a):
        # Four times the normalized real symbol of E17 at a/m.
        return sum(chi(r, q) * sum(table[i] for i in path(a*q + r*m, m*q))
                   for r in range(1, q))

    assert symbol(0) == 16
    row = [0]*p
    for a in range(1, (m+1)//2):
        if a % p:
            j = ((1-pow(a, p-1, m))//p) % p
            assert pow(a, p-1, m) == pow(1+p, (p-1)*j, m)
            row[j] += chi(a, p) * symbol(a)

    def moments(h):
        return [sum(comb((j*h) % p, k)*v for j, v in enumerate(row))
                for k in range(3)]

    assert moments(1) == [0, -13528, -420544]
    for h in range(1, p):
        assert [w % p for w in moments(h)] == [0, 0, 70*h*h % p]
    print("E17 trace", 1+p-points)
    print("Tame row", row)
    print("Moments", moments(1))
    print("Every primitive wild value has normalized valuation 2/88.")


if __name__ == "__main__":
    main()
