"""Independent exact ternary rank replay via integer ghost coordinates."""
from itertools import product


def cube(f):
    square = [0] * (2 * len(f) - 1)
    for i, a in enumerate(f):
        for j, b in enumerate(f):
            square[i+j] += a*b
    out = [0] * (3 * len(f) - 2)
    for i, a in enumerate(square):
        for j, b in enumerate(f):
            out[i+j] += a*b
    return out


def response(word):
    """Solve integral ghost equations for (1, word, 0) + [t]."""
    digits = (1,) + word + (0,)
    powers = [[1, 1]]
    for j in range(1, len(digits)):
        q = 3**j
        powers = [cube(f) for f in powers]
        g = [0] * (q + 1)
        g[q] = 1
        for i, f in enumerate(powers):
            g[0] += 3**i * digits[i]**(3**(j-i))
            for k, a in enumerate(f):
                g[k] -= 3**i * a
        assert g[-1] == 0 and g[-2] == -q
        assert all(a % q == 0 for a in g)
        powers.append([digits[j] + g[0]//q] + [a//q for a in g[1:-1]])
    return [a % 3 for a in powers[-1]]


def threshold(columns, dimension):
    """Earliest N giving full row rank using all columns with k < N."""
    basis = {}
    for k, column in columns:
        while any(column):
            i = next(i for i, a in enumerate(column) if a)
            scale = column[i]  # each nonzero ternary value is its own inverse
            if i not in basis:
                basis[i] = [(scale*a) % 3 for a in column]
                if len(basis) == dimension:
                    return k+1
                break
            column = [(a-scale*b) % 3 for a, b in zip(column, basis[i])]
    raise AssertionError(f"rank {len(basis)} < {dimension}")


def thresholds(n):
    table = {w: response(w) for w in product(range(3), repeat=n)}
    assert all(len(y) == 3**(n+1) for y in table.values())
    for cut in range(n+1):
        prefixes = list(product(range(3), repeat=cut))
        suffixes = list(product(range(3), repeat=n-cut))

        def columns():
            for k in range(3**(n+1)):
                for v in suffixes:
                    yield k, [table[u+v][k] for u in prefixes]

        indicators = ((k, [int(a == c) for a in col])
                      for k, col in columns() for c in range(3))
        yield threshold(columns(), len(prefixes)), threshold(indicators, len(prefixes))


if __name__ == '__main__':
    expected = {
        1: [(2, 1), (5, 3)],
        2: [(2, 1), (5, 3), (14, 9)],
        3: [(2, 1), (5, 3), (7, 7), (29, 17)],
        4: [(2, 1), (5, 3), (7, 7), (14, 12), (83, 43)],
    }
    for n, reference in expected.items():
        result = list(thresholds(n))
        print(n, result)
        assert result == reference
