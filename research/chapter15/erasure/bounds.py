"""Finite prefix certificates and explicit sets of distinct degrees for 15.4."""
from collections import Counter, defaultdict
from functools import cache
from itertools import combinations

from coefficients import ghosts, indices, power, responses

START = 32


def backup(rows, pivots, cap):
    """Find the first valid addition in size and then lexicographic order."""
    cols = [tuple(f[d] for d in pivots) for f in rows]
    assert len(set(cols)) == len(cols)
    edges = [(x, y) for (x, a), (y, b) in combinations(zip(rows, cols), 2)
             if sum(i != j for i, j in zip(a, b)) == 1]
    choices = [j for j in range(len(rows[0])) if j not in pivots]
    for size in range(1, cap+1):
        for extra in combinations(choices, size):
            if all(any(x[d] != y[d] for d in extra) for x, y in edges):
                return extra
    raise AssertionError("prefix coverage failed")


@cache
def certificate(p):
    t, width, period, cap = {2: (4, 26, 32, 3), 3: (2, 20, 54, 2)}[p]
    pivots = [p**i-p-(p-1)*(i-1) for i in range(1, t+1)]
    assert p**(t+1)-p-(p-1)*t == width
    size = 1+(p-1)*START+width
    levels = defaultdict(list)
    for k, _, row in ghosts(p, START, t, size):
        levels[k].append(row)
    stable = levels[START][0][1:1+width]
    age = 4 if p == 2 else 2
    for k in range(START-age, START+1):
        assert all(row[1:1+width] == stable for row in levels[k])
    # The low offsets used beyond the prefix require less precision.
    low = bytes([1, 0, 1, 1] if p == 2 else [2, 2, 0, 2, 2])
    for k in range(t+1, START+1):
        assert all(row[1:1+len(low)] == low for row in levels[k])

    def differences(k):
        j = 1+k*(p-1)
        a = levels[k][0]
        assert len(levels[k]) == p**t
        return tuple(bytes((x-y) % p for x, y in zip(b[j:j+width], a[j:j+width]))
                     for b in levels[k])

    kernels = []
    for h in range(1, age+1):
        shift = p**h-1-h*(p-1)
        f = power(stable, p**h-1, p, width)
        kernels.append([(i+shift, -x) for i, x in enumerate(f[:width-shift]) if x])

    def advance(state):
        result = []
        for parts in zip(*state):
            row = [0]*width
            for f, terms in zip(parts, kernels):
                for offset, c in terms:
                    for i in range(width-offset):
                        row[offset+i] += c*f[i]
            result.append(bytes(x % p for x in row))
        return (tuple(result),)+state[:-1]

    additions = {k: backup(differences(k), pivots, cap) for k in range(t+1, START+1)}
    initial = tuple(differences(START-j) for j in range(age))
    state = initial
    for k in range(START+1, START+period+1):
        state = advance(state)
        additions[k] = backup(state[0], pivots, cap)
    assert state == initial
    return period, additions


def probes(p, m):
    """Return a robust set, or None for the two impossible binary lengths."""
    assert m >= 1
    n, l = m+1, p-1
    pivots = indices(p, m)
    out = list(pivots)
    if p == 2 and m <= 2:
        return None
    if p == 2 and m == 3:
        return pivots+(2, 5)
    if p == 3 and m == 1:
        return pivots+(3,)
    first = 1
    if p in (2, 3):
        period, table = certificate(p)
        key = n if n <= START else START+1+(n-START-1) % period
        out.extend(pivots[0]-j for j in table[key])
        first = 5 if p == 2 else 3
    for i in range(first, m+1):
        r = n-i
        if p == 2:
            shifts = [1 if r % 2 == 0 else 3]
        elif r % p:
            shifts = [1]
        elif i == 1:
            shifts = [l, l+2]
        elif r % (p*p):
            shifts = [p]
        elif i < p:
            shifts = [i*l, i*l+2]
        else:
            shifts = [l*l]
        out.extend(pivots[i-1]-d for d in shifts)
    assert len(out) == len(set(out)) and min(out) > 0
    assert len(out) <= 2*m + (1 if p >= 5 else p-3)
    return tuple(out)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("enable assertions")
    for p in (2, 3):
        period, table = certificate(p)
        print("p", p, "return after", period, "steps, additions by size",
              sorted(Counter(map(len, table.values())).items()))
        for k in range(min(table), max(table)+1):
            print(p, k, *table[k])
    for p, top in [(2, 7), (3, 5), (5, 3), (7, 2), (11, 2)]:
        for m in range(1, top+1):
            cols = probes(p, m)
            if cols:
                words = responses(p, m)
                for e in cols:
                    assert len({bytes(row[i] for i in cols if i != e)
                                for row in words.values()}) == p**m
        for m in range(1, 150):
            probes(p, m)
        print("passed", p, "full through length", top, "index checks through 149")
