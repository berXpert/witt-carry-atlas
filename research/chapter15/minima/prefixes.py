"""Direct integral ghost check of the two short prefix certificates.

Run from the repository root with Python 3.10+ and assertions enabled.
Optionally supply the cycle-two bounds.txt as the sole argument.
"""
from itertools import combinations, product
from math import comb
from pathlib import Path
import sys


def multiply(a, b, length, modulus):
    c = [0] * length
    for i, x in enumerate(a[:length]):
        if x:
            for j, y in enumerate(b[:length-i]):
                c[i+j] += x*y
    return [x % modulus for x in c]


def direct(p, t, last, length):
    """Compute F_j and its leading difference window by ordinary convolution."""
    width = last*(p-1) + length
    modulus = p**(last+1)
    rows = {j: [] for j in range(t+1, last+1)}
    heads = {j: set() for j in rows}
    for word in product(range(p), repeat=t):
        old = []
        for j in range(1, last+1):
            q = p**j
            a = [-comb(q, d+1) for d in range(width)]
            if q <= width:
                a[q-1] += sum(p**i * x**(p**(j-i))
                              for i, x in enumerate((1,)+word[:j]))
            new = []
            for h, f in enumerate(old, 1):
                shift = p**h-1
                if shift >= width:
                    break
                g = multiply(f, f, width-shift, modulus)
                if p == 3:
                    g = multiply(g, f, width-shift, modulus)
                new.append(g)
                for u, c in enumerate(g):
                    a[shift+u] -= p**(j-h)*c
            assert all(x % q == 0 for x in a)
            F = [(x % modulus)//q for x in a]
            old = [F]+new
            if j > t:
                start = (p-1)*j
                rows[j].append(bytes(x % p for x in F[start:start+length]))
                heads[j].add(bytes(x % p for x in F[:length]))
    return rows, heads


def normalize(rows, p):
    return tuple(bytes((x-y) % p for x, y in zip(r, rows[0])) for r in rows)


def backup(rows, pivots, cap):
    # Test all distances directly, including pairs differing in several pivots.
    masks = [sum((x != y) << j for j, (x, y) in enumerate(combinations(col, 2)))
             for col in zip(*rows)]
    full = (1 << comb(len(rows), 2))-1
    zero, one = full, 0
    for d in pivots:
        one, zero = (one & ~masks[d]) | (zero & masks[d]), zero & ~masks[d]
    assert zero == 0
    choices = [i for i in range(len(masks)) if i not in pivots]
    for count in range(1, cap+1):
        for extra in combinations(choices, count):
            missing = one
            for d in extra:
                missing &= ~masks[d]
            if not missing:
                return extra
    raise AssertionError("missing backup")


def check(p, t, length, lag, period, cap):
    last = 32+period+1
    rows, heads = direct(p, t, last, length)
    assert len(set.union(*(heads[j] for j in range(32-lag, last+1)))) == 1
    pivots = [p**i-1-i*(p-1) for i in range(1, t+1)]
    table = {}
    for j, rs in rows.items():
        extra = backup(rs, pivots, cap)
        if j == last:
            assert extra == table[p, 33]
        else:
            table[p, j] = extra
        assert min(sum(x[d] != y[d] for d in [*pivots, *extra])
                   for x, y in combinations(rs, 2)) >= 2
        if 32-lag < j <= 33:
            assert normalize(rs, p) == normalize(rows[j+period], p)
    print("direct ghosts", p, "through level", last,
          "width", last*(p-1)+length, "prefixes", p**t, "rows", len(table))
    return table


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions")
    table = check(2, 4, 26, 4, 32, 3) | check(3, 2, 20, 2, 54, 2)
    if len(sys.argv) == 2:
        parsed = [tuple(map(int, line.split())) for line in
                  Path(sys.argv[1]).read_text().splitlines()
                  if line.startswith(("2 ", "3 "))]
        assert len(parsed) == len(table)
        assert {(p, j): tuple(xs) for p, j, *xs in parsed} == table
        print("matched all", len(table), "published rows")
    elif len(sys.argv) > 2:
        raise SystemExit("At most one reference table is accepted")
    print("PASS distance, stability windows, lagged returns and next steps")
