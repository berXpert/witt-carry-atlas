"""Cycle three. Direct reduced ghosts, return states and erasure witnesses."""
from array import array
from collections import Counter
from itertools import combinations, product
from math import comb
from pathlib import Path
import sys

CHAPTER = Path(__file__).resolve().parents[1]
BINARY = {5, 8, 13, 15, 19, 24, 31, 34, 39, 40, 41, 47, 49, 53, 54, 55, 56, 62, 63}
EXCEPTIONS = {8, 14, 19, 21, 24, 32, 34, 39, 48, 49, 51}
TERNARY = {3, 6, 7, 15, 25, 42, 52, 57, 60, 61, 79}


def lift_power(f, p, length, modulus):
    """Raise to p using one 64-bit limb per coefficient, low degrees first."""
    assert len(f) >= length and array('Q').itemsize == 8
    limbs = array('Q', f[:length])
    if sys.byteorder == 'big':
        limbs.byteswap()
    packed = int.from_bytes(limbs, 'little')
    low = (packed**p) & ((1 << (64*length))-1)
    out = array('Q')
    out.frombytes(low.to_bytes(8*length, 'little'))
    if sys.byteorder == 'big':
        out.byteswap()
    return [x % modulus for x in out]


def direct(p, t, last, length):
    """Recompute each ghost. No recurrence on normalized differences is used."""
    width = last*(p-1) + length
    H = 0
    while p**(H+1) <= width:
        H += 1
    scale = p**H
    assert (width*scale)**p < 2**64
    terms = {}
    for j in range(1, min(last, 2*H+1)+1):
        q = p**j
        raw = [-comb(q, d)*scale for d in range(1, width+1)]
        assert all(x % q == 0 for x in raw)
        terms[j] = [(x//q) % (p*scale) for x in raw]

    rows = {n: [] for n in range(t+1, last+1)}
    for word in product(range(p), repeat=t):
        old = []
        for j in range(1, last+1):
            a = terms[min(j, 2*H+1)].copy()
            if j <= H:
                q = p**j
                a[q-1] += (scale//q) * sum(p**i * x**(p**(j-i))
                                           for i, x in enumerate((1,)+word[:j]))
            new = []
            for h, f in enumerate(old[:H], 1):
                e = p**h
                g = lift_power(f, p, width-e+1, p*e)
                new.append(g)
                for k, x in enumerate(g, e-1):
                    a[k] -= x*(scale//e)
            assert all(x % scale == 0 for x in a)
            F = [x//scale % p for x in a]
            old = [F]+new
            if j > t:
                rows[j].append(bytes(F))
    return rows


def differences(rows, n, p, length):
    b = n*(p-1)
    assert all(r[:b] == rows[0][:b] for r in rows)
    return tuple(bytes((x-y) % p for x, y in zip(r[b:b+length], rows[0][b:b+length]))
                 for r in rows)


def verify_return(p, t, start, period):
    offsets = tuple(p**i-1-i*(p-1) for i in range(1, t+2))
    L = offsets[-1]
    last = start+period+1
    data = direct(p, t, last, L)
    low = bytes([1, 0, 1, 1] if p == 2 else [2, 2, 0, 2, 2])
    assert all(r.startswith(low) for rows in data.values() for r in rows)
    # Stability of F through the first transition, then throughout the replay.
    assert len({r[:L] for n in range(start-t+1, last+1) for r in data[n]}) == 1
    states = {n: differences(rows, n, p, L) for n, rows in data.items()}
    for n in range(start-t+1, start+2):
        assert states[n] == states[n+period]
    print('p', p, 'digits', t, 'width', L, 'direct through level', last,
          'degree', last*(p-1)+L-1, 'return', start, start+period, 'lags', t)
    return offsets[:-1], states


def robust(rows, degrees):
    assert len(set(degrees)) == len(degrees)
    return all(len({bytes(r[i] for i in keep) for r in rows}) == len(rows)
               for keep in combinations(degrees, len(degrees)-1))


def misses(rows, pivots, p):
    assert len({tuple(r[i] for i in pivots) for r in rows}) == len(rows)
    edges = [(r, s) for r, s in combinations(rows, 2)
             if sum(r[i] != s[i] for i in pivots) == 1]
    assert len(edges) == len(rows)*len(pivots)*(p-1)//2
    return {i: sum((r[i] == s[i]) << j for j, (r, s) in enumerate(edges))
            for i in range(len(rows[0])) if i not in pivots}


def short_tables():
    archive = (CHAPTER/'erasure/bounds.txt').read_text().splitlines()
    table = [tuple(map(int, line.split())) for line in archive if line.startswith(('2 ', '3 '))]
    assert len(table) == len(set(row[:2] for row in table)) == 144
    for p, t, period in ((2, 4, 32), (3, 2, 54)):
        D, states = verify_return(p, t, 32, period)
        expected = {n: extra for prime, n, *extra in table if p == prime}
        assert set(expected) == set(range(t+1, 33+period))
        for n, extra in expected.items():
            assert len(extra) <= t-(p == 2) and robust(states[n], D+tuple(extra))
        print('archived short witnesses checked', len(expected))


def check_ternary():
    D, states = verify_return(3, 3, 40, 162)
    lines = (CHAPTER/'minima/prefix_three.txt').read_text().splitlines()
    table = [line.split() for line in lines if line[0].isdigit()]
    assert [int(row[0]) for row in table] == list(range(4, 203))
    winners = []
    for level, a, b, *answer in table:
        n = int(level)
        rows = states[n]
        assert all(misses(rows, D, 3).values())
        assert 0 < int(a) < int(b) <= 25 and robust(rows, D+(int(a), int(b)))
        # Count collisions on all word pairs. Three misses eliminate a four-set.
        balanced = [i for i, col in enumerate(zip(*rows)) if max(Counter(col).values()) == 9]
        masks = {i: sum((r[i] == s[i]) << j for j, (r, s) in enumerate(combinations(rows, 2)))
                 for i in balanced}
        best = next((ds for ds in combinations(balanced, 4)
                     if all(not (masks[x] & masks[y] & masks[z])
                            for x, y, z in combinations(ds, 3))), ())
        assert answer == (list(map(str, best)) if best else ['-'])
        assert bool(best) == (n != 7 and n % 81 in TERNARY)
        if best:
            assert robust(rows, best)
            winners.append(n)
    print('ternary levels checked', len(table), 'four-probe levels', *winners)


def four_cover(masks, edge_count):
    # Exact search through three additions. For four, branch on a missed edge.
    keys = sorted(masks, key=lambda i: masks[i].bit_count())
    assert all(masks.values())
    for a, b in combinations(keys, 2):
        assert masks[a] & masks[b]
    for a, b, c in combinations(keys, 3):
        if not (masks[a] & masks[b] & masks[c]):
            return a, b, c
    def extend(left, count, chosen):
        if not left:
            return chosen
        if not count:
            return None
        edge = left & -left
        for i in keys:
            if masks[i] & edge:
                continue
            result = extend(left & masks[i], count-1, chosen+(i,))
            if result:
                return result
    return extend((1 << edge_count)-1, 4, ())


def check_binary():
    D, states = verify_return(2, 6, 125, 128)
    assert D == (0, 1, 4, 11, 26, 57)
    print('n binary backup offsets below D1')
    costs = {}
    for n in range(7, 254):
        rows = states[n]
        extra = four_cover(misses(rows, D, 2), len(rows)*len(D)//2)
        assert extra and robust(rows, D+extra)
        costs[n] = len(extra)
        assert (len(extra) == 3) == ((n % 64 in BINARY) != (n in EXCEPTIONS))
        print(n, *sorted(extra))
    print('binary costs for levels 126..253', sorted(Counter(costs[n] for n in range(126, 254)).items()))


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Enable assertions')
    short_tables()
    check_ternary()
    check_binary()
