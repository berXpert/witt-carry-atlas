"""Independent Chapter 15 check using complete ternary polynomials."""
from itertools import combinations, product
from pathlib import Path
import sys


def cube(f, modulus):
    # An output index and the first two input indices fix the third.
    bound = len(f)**2 * (modulus - 1)**3
    width = (bound.bit_length() + 7) // 8
    digits = b"".join(x.to_bytes(width, "little") for x in f)
    data = (int.from_bytes(digits, "little")**3).to_bytes((3*len(f)-2)*width, "little")
    return [int.from_bytes(data[i:i+width], "little") % modulus
            for i in range(0, len(data), width)]


def response(word):
    """Keep row i and all its powers modulo 3^(n+1-i)."""
    n = len(word)+1
    modulus = 3**(n+1)
    powers = [[1, 1]]
    # Balanced lifts have unchanged odd powers in every input ghost.
    constant = 1
    for k, digit in enumerate(word+"0", 1):
        scale = 3**k
        constant += scale * (0, 1, -1)[int(digit)]
        row = [constant] + [0]*(scale-1) + [1]
        for i, f in enumerate(powers):
            weight = 3**i
            powers[i] = cube(f, modulus // weight)
            for j, x in enumerate(powers[i]):
                row[j] -= weight*x
        assert all(x % scale == 0 for x in row)
        assert row[-1] % modulus == 0
        powers.append([(x % modulus)//scale for x in row[:-1]])
    return powers[-1]


def translate(f, a):
    """Translate by a in F_3, one ternary digit of the exponent at a time."""
    size = 1
    while size < len(f):
        size *= 3
    g = f + [0]*(size-len(f))
    stride = 1
    while stride < len(g):
        for start in range(0, len(g), 3*stride):
            for j in range(start, start+stride):
                x, y, z = g[j], g[j+stride], g[j+2*stride]
                g[j] = (x + a*y + a*a*z) % 3
                g[j+stride] = (y + 2*a*z) % 3
        stride *= 3
    return g[:len(f)]


def order(f):
    return next(i for i, x in enumerate(f) if x)


def cartier(f):
    # Extract the 2 mod 3 section of (t^3-t) f(t) globally.
    g = [0]*(len(f)+3)
    for j, x in enumerate(f):
        g[j+3] += x
        g[j+1] -= x
    return [x % 3 for x in g[2::3]]


def profile(w):
    f = response(w)
    assert f[0] == 0 and f[-1] == 2
    return [f, translate(f, -1), translate(f, 1)]


def compare(left, right):
    diffs = [[(x-y) % 3 for x, y in zip(f, g)] for f, g in zip(left, right)]
    assert any(diffs[0]), "identical responses"
    r, s, t = map(order, diffs)
    assert r == s and t % 2 == 0
    u = order(reversed(diffs[0]))
    d = len(diffs[0])-1-u
    return r, s, t, u, d-r-s-t, diffs[0][d]


def decode(f, words, n):
    prefix = ""
    for i in range(1, n):
        d = 3**n - 3**i - 2*(n-i)
        reference = words[prefix + "0"*(n-i)][0]
        prefix += str((-1)**(n-i)*(f[d]-reference[d]) % 3)
    return prefix


def ledger_row(w, v, i, result):
    r, s, t, u, residual, sign = result
    n = len(w)+1
    return "\t".join(map(str, (n, n-1, w, v, i, 3**n-1-u, sign, r, s, t, u, residual)))


def census(n, ledger):
    words = {"".join(w): profile("".join(w)) for w in product("012", repeat=n-1)}
    for w, rows in words.items():
        assert decode(rows[0], words, n) == w
    exact = []
    groups = {i: [] for i in range(1, n)}
    for w, v in combinations(words, 2):
        i = next(i for i in range(1, n) if w[i-1] != v[i-1])
        result = compare(words[w], words[v])
        if n <= 5:
            ledger.append(ledger_row(w, v, i, result))
        r, s, t, u, residual, sign = result
        assert residual >= 0 and residual % 2 == 0
        assert u == 3**i-1+2*(n-i)
        assert sign == (-1)**(n-i)*(int(w[i-1])-int(v[i-1])) % 3
        groups[i].append(residual)
        if residual == 0:
            exact.append((w, v))
    assert exact == {2: [("0", "2"), ("1", "2")],
                     3: [("01", "02"), ("01", "10")],
                     4: [("001", "002")]}.get(n, [])
    return [(len(x), min(x), max(x), x.count(0)) for x in groups.values()]


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions")
    ledger = []
    assert census(1, ledger) == []
    for n in range(2, 7):
        print(n, census(n, ledger))
    pair = []
    for w, expected in [("11211112", ([108]*3, [47, 47, 53])),
                        ("11112112", ([108]*3, [46, 46, 51])),
                        ("1122", ([12]*3, [6, 6, 5])),
                        ("112112", ([45, 45, 36], [17, 17, 17]))]:
        rows = profile(w)
        q = cartier(rows[0])
        for a, row in zip((0, -1, 1), rows):
            assert translate(q, a) == cartier(row)
        c = [order(cartier(row)) for row in rows]
        d = list(map(order, rows))
        assert (d, c) == expected
        print(w, d, c,
              [(row[3*j-1], row[3*j+1]) for row, j in zip(rows, c)])
        if len(w) == 8:
            pair.append(rows)
    result = compare(*pair)
    assert result == (132, 132, 126, 38, 19254, 1)
    print("difference", result)
    if len(sys.argv) > 1:
        ledger.append(ledger_row("11211112", "11112112", 3, result))
        assert ledger == Path(sys.argv[1]).read_text().splitlines()[1:]
        print("All 3631 contact rows agree")
