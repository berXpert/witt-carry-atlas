"""Two poles for the same strict lift. Distinguish their Artin and residue roles."""

from pathlib import Path
import json
import sys
import subprocess
from math import gcd, lcm

from flint import fmpz

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from inert.inert import P, Q, mul, add, strict, miller, product, times, power
from robertnorm.orbit import data, orbit
from triplication.strict import strict_pair, twice, plus

q = 196927
D = 1088
# p = D * 3m * t - 1. b is the lifted logarithm ratio for this prime.
examples = [(227, 1), (815, 16), (2209, 52), (6167, 25)]


def crt(x, d, y, e):
    return x % d + d * ((y - x % d) * pow(d, -1, e) % e)


def scale(pair, t, mod):
    lo, hi = (1, 0), pair
    for bit in bin(t)[2:]:
        mid = plus(lo, hi, pair, mod)
        lo, hi = (twice(lo, mod), mid) if bit == "0" else (mid, twice(hi, mod))
    return lo


def action(a, n, c, N):
    X, Z = scale(strict_pair(a, N), n, N)
    assert Z == 0
    return pow(X, 256 * c, N)


def pole(gp, prime, a, n, e, f, g):
    # Check the actual rational point to e+1 digits at the selected prime.
    source = f"""p={prime};z=O(p^{e + 10});E=ellinit([-1156+z,0]);
U=ellmul(E,ellsub(E,[-16+z,120+z],ellmul(E,[-2+z,48+z],{a})),{2 * n});
print([padicprec(U[1],p),padicprec(U[2],p),lift(U[1]),lift(U[2])])
"""
    s = subprocess.check_output([gp, "-fq"], input=source.encode())
    j, k, x, y = json.loads(s)
    assert min(j, k) > e
    mod = prime ** (e + 1)
    assert (x**3 - 1156 * x - y * y) % mod == 0
    u, v = int(f(x % mod)) % mod, y * int(g(x % mod)) % mod
    assert (u + v) % prime and (u - v) % mod and (u - v) % prime**e == 0
    return x % prime, y % prime


def main(gp, program):
    f, g = orbit(data(gp)[0])
    assert q == 181 * D - 1 and fmpz(q).is_prime() and q % 9 == 7
    C = mul(add(Q, (-2, -48), q), 2 * 181 * (-233 * pow(181, -1, D) % D), q)
    assert C == (43607, 30405)
    assert (int(f(C[0])) - C[1] * int(g(C[0]))) % q == 0
    print("fixed pole", q, C)
    last = 0
    for r, (t, b) in enumerate(examples, 1):
        m = 3**r
        N = 3 * m
        p = D * N * t - 1
        assert fmpz(p).is_prime() and gcd(t, 102) == 1
        x, rat = strict(r)
        assert b % m == rat
        a = crt(1, D, b, N)
        n = crt(crt(-233, D, 1, m), D * m, 0, lcm(t, 181))
        T = mul(P, D * t, p)
        assert mul(Q, D * t, p) == mul(T, b, p)
        assert mul(T, m, p) is not None and mul(T, N, p) is None
        assert pole(gp, q, a, n, 1, f, g) == C
        W = pole(gp, p, a, n, 1, f, g)
        print("r", r, "a", a, "n", n, "p", p, "pole", W)
        c = 4 * ((-1) ** r * 17 * x * pow(256, -1, m) % m)
        A = action(a, n, c, N)
        assert A == action(rat, 1, c, N) and pow(p, c, N) == 1
        U, _ = product(program, f, g, T, m, p)
        M = miller(T, m, p)
        assert power(M, m, p) == (1, 0) and power(M, m // 3, p) != (1, 0)
        # Test the signed predictions recorded before these primes were chosen.
        k = [2, 7, 2, 25][r - 1]
        assert pow(-2, k, N) == A
        assert times(U, power(M, k, p), p) == (1, 0)
        assert all(times(U, power(M, k + j * m // 3, p), p) != (1, 0) for j in (1, 2))
        print("action", A, "k", k, "U", U, "M", M)
        seen = set()
        for e in range(1, m + 1):
            s = q ** (e - 1) * pow(q, 1 - e, 68 * m)
            assert s % (68 * m) == 1 and s % p
            assert action(a, n * s, c, N) == A
            seen.add(pow(q, c * e, N))
            if pow(q, c * e, N) == A:
                # Act with the q part alone. All other factors together act trivially.
                assert pole(gp, q, a, n * s, e, f, g) == C
                assert pole(gp, p, a, n * s, 1, f, g) == W
                assert (e - last) % (m // 3) == 0
                last = e
                print("q valuation carrying full action", e)
        assert len(seen) == m and 1 in seen and A in seen
        print("distinct q actions", len(seen))


if __name__ == "__main__":
    if not __debug__ or len(sys.argv) != 3:
        raise SystemExit("usage: python3 -B replay.py /path/to/gp /path/to/product")
    main(*sys.argv[1:])
