"""Small independent checks of the adaptive paired-row inequality over F3."""
from itertools import combinations, product
from random import Random
from check import eliminate, rank, sub


def plus(x, y):
    return bytes((a+b) % 3 for a, b in zip(x, y))


def adaptive(a, b):
    # Enumerate projective row functionals for small synthetic examples only.
    assert len(a[0]) <= 4
    pairs, s = [], []
    for u in product(range(3), repeat=len(a)):
        if next((x for x in u if x), 0) != 1:
            continue
        def combine(m):
            return bytes(sum(i*j for i, j in zip(u, c)) % 3 for c in zip(*m))
        pair = [combine(a), combine(b)]
        if rank(pair) == 2:
            pairs.append(pair)
        if rank(s + pair) == len(s) + 2:
            s.extend(pair)
    k = len(s)//2
    lo, mid, hi = sorted(rank(m) for m in [a, b, list(map(sub, a, b))])
    delta = hi - lo
    j = rank(list(map(plus, a, b)))
    assert max(k, delta) <= j <= max(2*k+1, 3*k+mid-lo)
    assert j <= max(1, 4*max(k, mid-lo))
    # Width at most four, so one only needs to look for two pairs.
    m = int(bool(pairs)) + int(any(rank(x+y) == 4 for x, y in combinations(pairs, 2)))
    assert m == min(rank(a+b)//2, lo, j)
    assert max(m, delta) <= j <= 2*m + max(1, mid-lo)
    return k, delta, j


def main():
    assert __debug__
    all2 = [[bytes(v[:2]), bytes(v[2:])] for v in product(range(3), repeat=4)]
    for a in all2:
        assert eliminate(a)[1] == (a[0][0]*a[1][1]-a[0][1]*a[1][0]) % 3
        for b in all2:
            adaptive(a, b)
    print('checked', len(all2)**2, 'ordered pairs')
    rng = Random(1655)
    for _ in range(100):
        a, b = [[bytes(rng.randrange(3) for _ in range(4)) for _ in range(4)]
                for _ in range(2)]
        adaptive(a, b)
    print('checked 100 four-by-four pairs, seed 1655')
    # Entries per tuple are k, rank spread, sum rank.
    examples = [
        (['1','0'], ['0','1'], (0, 0, 1)),
        (['10','01'], ['10','01'], (0, 2, 2)),
        (['10','01'], ['20','02'], (0, 0, 0)),
        (['10'], ['01'], (1, 0, 1)),
        (['110','120','000'], ['100','100','001'], (1, 0, 3)),
        (['1100','1200','0000','0000'], ['1000','1000','0010','0001'], (1, 1, 4)),
    ]
    for a, b, expected in examples:
        def rows(m):
            return [bytes(map(int, r)) for r in m]
        observed = adaptive(rows(a), rows(b))
        assert observed == expected
        print('A', *a, 'B', *b, 'k delta J', *observed)


if __name__ == '__main__':
    main()
