"""Ternary Witt ghost check. Integer packing, no Atlas dependency."""
from collections import Counter


def cube(f, modulus):
    # No carries between packed coefficients in the integer cube.
    width = (len(f)**2 * max(f)**3).bit_length() // 8 + 1
    packed = int.from_bytes(b''.join(x.to_bytes(width, 'little') for x in f), 'little')
    data = (packed**3).to_bytes((3*len(f)-2)*width, 'little')
    return tuple(int.from_bytes(data[i:i+width], 'little') % modulus
                 for i in range(0, len(data), width))


def responses(n, cap=160):
    """Yield words of length n, their responses and three child responses."""
    last = n + 2
    # At depth i, residuals for j>=i are already divided by 3**i.
    # Lifts mod 3 suffice because the 3**k power keeps k+1 digits.
    def visit(w, residuals):
        i = last+1-len(residuals)
        if i == last:
            yield w[:-1], w[-1], residuals[0]
            return
        for x in range(3):
            y = ((x + residuals[0][0]) % 3,) + residuals[0][1:]
            new = []
            for k, residual in enumerate(residuals[1:], 1):
                modulus = 3**(k+1)
                y = cube(y, modulus)[:cap]
                delta = [(-a) % modulus for a in y] + [0]*(len(residual)-len(y))
                delta[0] += pow(x, 3**k, modulus)
                for j, a in enumerate(residual):
                    delta[j] += a
                assert all(a % 3 == 0 for a in delta[:cap])
                new.append(tuple((a % modulus)//3 for a in delta[:cap]))
            if i == last-1 and x == 0:
                yield w, -1, residuals[0]
            yield from visit(w+(x,), new)

    initial = []
    y = (1, 1)
    for j in range(1, last+1):
        modulus = 3**(j+1)
        y = cube(y, modulus)[:cap]
        assert y[0] == 1
        if 3**j < cap:
            assert y[-1] == 1
            z = y[:-1]
        else:
            z = y
        assert all(a % 3 == 0 for a in z[1:])
        initial.append((0,)+tuple((-a % modulus)//3 for a in z[1:]))
    yield from visit((), initial)


def order(f):
    return next(i for i, a in enumerate(f) if a)


def samples(n, cap=160):
    for w, x, f in responses(n, cap):
        if x == -1:
            A = f
        elif x == 0:
            B = tuple((a-A[i])%3 if i<len(A) else a for i,a in enumerate(f))
        elif x == 1:
            plus = f
        else:
            yield ''.join(map(str,w)), A, B, plus, f


def rank(edges):
    """Bipartite incidence rank over every field."""
    vertices = {(i, a) for edge in edges for i, a in enumerate(edge)}
    comp = {v: {v} for v in vertices}
    for p, m in edges:
        merged = comp[0, p] | comp[1, m]
        for v in merged:
            comp[v] = merged
    return len(vertices) - len({frozenset(c) for c in comp.values()})


LEFT = ('10202', '10121', '20201')
RIGHT = ('10101', '10212', '10102')


def check_cycle(witness):
    for sign in (0, 1):
        def orders(words):
            return sorted(order(witness[w][sign]) for w in words)

        def histogram(words, k):
            return Counter(witness[w][sign][k] for w in words)

        assert orders(LEFT) == orders(RIGHT) == [16, 24, 28]
        first = next(k for k in range(160) if histogram(LEFT, k) != histogram(RIGHT, k))
        assert first == 18
        expected = ([2, 0, 0, 0, 0, 1], [0, 0, 0, 2, 0, 0])
        assert [witness[w][sign][first] for w in LEFT+RIGHT] == expected[sign]


def report(n):
    hist = Counter()
    edges = set()
    witness = {}
    for w, A, B, P, M in samples(n):
        d, e, p, m = map(order, (A, B, P, M))
        hist[(e > 2*d) - (e < 2*d)] += 1
        assert min(p, m) == min(2*d, e) and (p != m) == (e == 2*d)
        edges.add((p, m))
        if w in LEFT+RIGHT:
            witness[w] = (P, M)
    assert sum(hist.values()) == 3**n
    if n == 5:
        check_cycle(witness)
    ties = {(p, m) for p, m in edges if p != m}
    return (hist[-1], hist[0], hist[1], len(ties), rank(ties), len(edges), rank(edges))


if __name__ == '__main__':
    expected = [
        (0, 0, 1, 0, 0, 1, 1),
        (0, 2, 1, 2, 2, 3, 3),
        (4, 2, 3, 2, 2, 5, 5),
        (4, 10, 13, 10, 10, 16, 15),
        (32, 18, 31, 14, 14, 21, 19),
        (56, 86, 101, 40, 39, 54, 45),
        (256, 194, 279, 54, 51, 71, 55),
        (560, 714, 913, 134, 111, 165, 117),
    ]
    print("n below tie above tie_pairs tie_rank pairs rank")
    for n, target in enumerate(expected):
        result = report(n)
        print(n, *result)
        assert result == target
