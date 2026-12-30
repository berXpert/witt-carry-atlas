"""Top binomial indices for signed minors. No large ghost table is generated."""
from itertools import product, permutations
from math import factorial


def weight(row, j):
    c = [row//3**i%3 for i in range(j)]
    r = next(i for i, x in enumerate(c, 1) if x < 2)
    return 2*r + sum(x*(3**(i+1)-1) for i, x in enumerate(c))


def multiplier(indices):
    # Ternary Lucas factors of the highest binomial index in a product.
    counts = []
    result = 1
    for x in indices:
        k = 0
        while x:
            x, digit = divmod(x, 3)
            if k == len(counts):
                counts.append(0)
            counts[k] += digit
            if counts[k] >= 3:
                return 0
            if digit == 1 and counts[k] == 2:
                result = 3-result
            k += 1
    return result


def top(heights, widths):
    total = 0
    survives = 0
    for perm in permutations(range(len(widths))):
        term = multiplier([heights[p]+w for p, w in zip(perm, widths)])
        if term:
            survives += 1
            inversions = sum(x > y for i, x in enumerate(perm) for y in perm[i+1:])
            total += (-1)**inversions*term
    return factorial(len(widths)), survives, total%3


def construct(j, pairs):
    K = 3**j
    heights = [weight(c, j) for c in range(K-1)]
    assert sum(heights) == 3*K*(K-1)//2-j*K
    J = sum(4-a-b for a, b in pairs)
    assert J%2 == 0
    use = [h for h in heights if h >= J]
    d = j
    widths = []
    for h in use:
        zeros, ones = divmod(h-J, 4)
        order = pairs+[(0, 0)]*zeros+[(1, 1)]*(ones//2)
        # Enumerate both orientations in each unequal pair.
        candidates = []
        for swap in product(range(2), repeat=len(pairs)):
            exponents = []
            for k, (a, b) in enumerate(order):
                exponents.extend((b, a) if k < len(pairs) and swap[k] else (a, b))
            drops = [2-x for x in exponents]
            assert sum(drops) == h
            candidates.append(sum(x*(3**k-1) for k, x in enumerate(drops, d+1)))
        assert candidates[-1] == max(candidates) and candidates.count(max(candidates)) == 1
        widths.append(candidates[-1])
        d += 2*len(order)
    D = sum(use)+sum(widths)
    assert D%3**(j+1) == 0 and D%2 == 0 and D < 3**(d+1)
    assert multiplier([h+w for h, w in zip(use, widths)]) == 1
    print('cut', j, 'pairs', pairs, 'rows', len(use), 'last position', d)
    if len(use) <= 8:
        stats = top(use, widths)
        assert stats[1:] == (1, 1)
        print('permutations, surviving, signed multiplier', *stats)
    if j == 1:
        print('D', D, 'sufficient length', d+1+2*D)


def equal_drops():
    # Two or three disjoint columns, each using the same number of zeros.
    for j, rows, digits in [(1, [0, 1], 2), (2, [0, 2, 3], 4)]:
        heights = [weight(c, j) for c in rows]
        widths = [sum(2*(3**(j+1+b*digits+k)-1) for k in range(digits))
                  for b in range(len(rows))]
        stats = top(heights, widths)
        assert stats == ((2, 1, 1) if j == 1 else (6, 2, 0))
        print('fixed drop', 2*digits, 'heights', heights, 'permutations, surviving, signed', *stats)


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Use Python with assertions enabled')
    for j in (1, 2):
        construct(j, [(0, 2)])
    construct(2, [(0, 2)]*3)
    construct(3, [(0, 1), (0, 2), (1, 2)]*2)
    equal_drops()
