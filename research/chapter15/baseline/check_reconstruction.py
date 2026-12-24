"""Independent finite check for the proposed high-degree reconstruction lemma.
Run with python3 check_reconstruction.py. Uses only the standard library.
Coefficients are listed from constant to highest. No Atlas imports or tables.
"""
from itertools import combinations, product


def multiply(a, b):
    c = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                c[i+j] += x*y
    return c


def power(a, n):
    if n == 1:
        return a
    b = power(a, n // 2)
    c = multiply(b, b)
    return c if n % 2 == 0 else multiply(c, a)


def response(p, word):
    """Integral ghost recurrence for (1, word, 0) + [t]."""
    out = [[1, 1]]
    x = (1,) + word + (0,)
    for j in range(1, len(x)):
        h = [0] * (1 + p**j)
        h[-1] = 1
        h[0] = sum(p**i * v**(p**(j-i)) for i, v in enumerate(x[:j+1]))
        for i, f in enumerate(out):
            for k, b in enumerate(power(f, p**(j-i))):
                h[k] -= p**i * b
        assert h[-1] == 0 and h[-2] == -(p**j)
        assert all(b % p**j == 0 for b in h)
        out.append([b // p**j for b in h[:-1]])
    return tuple(v % p for v in out[-1])


def check(p, last):
    count = pairs = 0
    for n in range(2, last+1):
        table = {w: response(p, w) for w in product(range(p), repeat=n-1)}
        degrees = [p**n - p**i - (p-1)*(n-i) for i in range(1, n)]
        assert len({tuple(f[d] for d in degrees) for f in table.values()}) == len(table)
        count += len(table)
        for (v, f), (w, g) in combinations(table.items(), 2):
            i = next(i for i in range(1, n) if w[i-1] != v[i-1])
            d = degrees[i-1]
            assert g[d+1:] == f[d+1:], (p, v, w, d)
            assert (g[d] - f[d] - (-1)**(n-i)*(w[i-1]-v[i-1])) % p == 0, (p, v, w, d)
            pairs += 1
    print(f"p={p}, lengths 1..{last-1}: {count} words, {pairs} pairs")
    return count, pairs


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Please enable assertions.")
    results = [check(p, n) for p, n in [(2, 6), (3, 5), (5, 3), (7, 3)]]
    total = tuple(map(sum, zip(*results)))
    assert total == (268, 5788)
    print("PASS:", total[0], "words and", total[1], "same-length pairs")


def reversal(p, word, limit):
    """Compute u^(p^n) A(1/u) mod u^limit, keeping all intermediate lifts integral."""
    x = (1,) + word + (0,)
    rows = []
    for k in range(len(x)):
        h = [1] + [0]*(limit-1)
        if p**k < limit:
            h[p**k] += sum(p**i * v**(p**(k-i)) for i,v in enumerate(x[:k+1]))
        for i, row in enumerate(rows):
            b = row
            for _ in range(k-i):
                b = power(b, p)[:limit]
            for d, a in enumerate(b):
                h[d] -= p**i * a
        assert all(a % p**k == 0 for a in h)
        rows.append([a//p**k for a in h])
    return tuple(a % p for a in rows[-1])


if __name__ == "__main__":
    f, g = [reversal(3, tuple(map(int, word)), 40) for word in ("11211112", "11112112")]
    assert f[:39] == g[:39] and (f[39]-g[39]) % 3 == 1
    print("PASS: 11211112 minus 11112112 has leading term t^19644 mod 3")
