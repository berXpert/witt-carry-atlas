"""Exact E_34 signed residues. Python 3.9+, no external packages."""
from fractions import Fraction as Q
from functools import lru_cache
from math import gcd, comb

ROWS = [(1, d) for d in range(32)] + [(c, 1) for c in range(0, 32, 2)]
INDEX = {pair: i for i, pair in enumerate(ROWS)}


@lru_cache(None)
def index(c, d):
    """Index a bottom row in P^1(Z/32Z)."""
    if c % 2:
        return INDEX[1, (pow(c, -1, 32)*d) % 32]
    return INDEX[(c*pow(d, -1, 32)) % 32, 1]


def path(a, b):
    """Real symbol from infinity to a/b via consecutive convergents."""
    if b == 0:
        return
    prev, cur = 1, 0
    while b:
        q, rem = divmod(a, b)
        prev, cur = cur, (q*cur + prev) % 32
        yield index(cur, prev)
        a, b = b, rem


def hecke(a, b, p):
    yield from path(p*a, b)
    for k in range(p):
        yield from path(a + k*b, p*b)


def endpoints(c, d):
    """Give the two cusps for the matrix with given bottom row."""
    return ((-1, d), (0, 1)) if c == 1 else ((0, 1), (1, c))


def solve():
    basis = {}

    def add(positive, negative=(), value=0):
        row = [Q(0)] * len(ROWS) + [Q(value)]
        for i in positive:
            row[i] += 1
        for i in negative:
            row[i] -= 1
        for i in range(len(ROWS)):
            if row[i]:
                if i not in basis:
                    basis[i] = [r / row[i] for r in row]
                    return
                row = [r - row[i]*v for r, v in zip(row, basis[i])]
        assert row[-1] == 0

    add([index(1, 0)], value=1)
    for c, d in ROWS:
        i = index(c, d)
        add([i, index(d, -c)])
        add([i, index(d, -c-d), index(-c-d, c)])
        add([i], [index(-c, d)])
        u, v = endpoints(c, d)
        add(hecke(*v, 3), hecke(*u, 3))
    assert len(basis) == len(ROWS)
    ans = [Q(0)] * len(ROWS)
    for i in reversed(range(len(ROWS))):
        row = basis[i]
        ans[i] = row[-1] - sum(x*y for x, y in zip(row, ans))
    for i, pair in enumerate(ROWS):
        u, v = endpoints(*pair)
        for p, ap in [(5, -2), (7, 0), (13, 6)]:
            assert (sum(ans[j] for j in hecke(*v, p)) -
                    sum(ans[j] for j in hecke(*u, p))) == ap*ans[i]
    assert all(x.denominator == 1 for x in ans)
    return list(map(int, ans))


def character(u):
    if gcd(u, 136) > 1:
        return 0
    return (1 if u % 8 in (1, 7) else -1) * (1 if pow(u, 8, 17) == 1 else -1)


TWIST = [(u, character(u)) for u in range(136) if character(u)]


def symbol(table, a, b):
    acc = 0
    for u, sign in TWIST:
        acc += sign * sum(table[j] for j in path(136*a + b*u, 136*b))
    return Q(acc, 8)


def theta(table, n):
    b = 3**(n+1)
    return [2*symbol(table, pow(4, i, b), b) for i in range(3**n)]


def divide(row, level):
    """Divide by Phi_{3^level}(Y), checking the exact remainder."""
    d = 3**(level-1)
    a = row.copy()
    for j in range(len(a)-1, 2*d-1, -1):
        a[j-d] -= a[j]
        a[j-2*d] -= a[j]
    assert not any(a[:2*d])
    return a[2*d:]


def moment(seq, j):
    return sum(comb(i, j)*x for i, x in enumerate(seq))


def modulus(indices):
    d = [1]
    for i in indices:
        k = 3**(i-1)
        out = [0]*(len(d)+2*k)
        for j, x in enumerate(d):
            for shift in (0, k, 2*k):
                out[j+shift] += x
        d = out
    return d


def measure(n, row):
    eps = '+' if n % 2 else '-'
    sign = (-1)**(n//2+1)
    rep = [sign*x for x in row]
    for i in range(n-1, 0, -2):
        rep = divide(rep, i)
    d = modulus(range(n, 0, -2))
    assert len(rep) == len(d) and sum(rep) == 0
    canon = [x - rep[-1]*y for x, y in zip(rep, d)]
    d0, d1, d2 = (moment(d, j) for j in range(3))
    r0, r1, r2 = (moment(canon, j) for j in range(3))
    u0, rem0 = divmod(-r0, d0)
    u1, rem1 = divmod(-r1 - d1*u0, d0)
    assert not rem0 and not rem1
    value = (r2 + d1*u1 + d2*u0) % d0
    assert d0 == 3**((n+1)//2)
    assert value == moment(rep, 2) % d0
    print(n, eps, r0, r1, r2, u0, u1, r2 % d0, value, d0)
    return value, d0


def main():
    import argparse
    import json
    from pathlib import Path
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--save', type=Path, help='write theta rows here')
    args = parser.parse_args()
    table = solve()
    print('level 32 normalized Manin table', *table)
    assert symbol(table, 0, 1) == 0
    rows = {}
    previous = {}
    assert theta(table, 0) == [0]
    print('n sign r0 r1 r2 u0 u1 raw corrected modulus')
    for n in range(1, 9):
        rationals = theta(table, n)
        assert all(x.denominator == 1 for x in rationals)
        row = rows[n] = list(map(int, rationals))
        size = 3**n
        b = 3*size
        h = next(i for i in range(size) if 18496*pow(4, i, b) % b in (1, b-1))
        assert row == [row[(h-i) % size] for i in range(size)]
        assert sum(row) == 0 and moment(row, 1) % size == 0
        if n >= 2:
            d = size//3
            assert [row[i] + row[i+d] + row[i+2*d] for i in range(d)] == [
                -x for x in rows.get(n-2, [0])] * 3
        value, mod = previous[n] = measure(n, row)
        if n >= 3:
            old, modulus_old = previous[n-2]
            assert value % modulus_old == old
    payload = json.dumps(rows, separators=(',', ':')) + '\n'
    if args.save:
        args.save.write_text(payload)
    else:
        assert Path(__file__).with_name('theta.json').read_text() == payload


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('assertions must be enabled')
    main()
