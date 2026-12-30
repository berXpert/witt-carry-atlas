"""Exact odd coefficient minor at length 69. See README.md for trimming."""
from collections import defaultdict
from itertools import permutations, product
from math import comb, prod
from pathlib import Path
from runpy import run_path

HERE = Path(__file__).resolve().parent
ROWS = ['12', '21', '01', '10']
COLS = ['22', '12', '02', '21', '11']
N, CAP = 69, 133


def seed():
    """Return weights of H_5 after extracting squares at digits 5,...,68."""
    mod = 3**(CAP+1)
    # At level l the keys index the scaled degree d and the exponents
    # of H_l, C_(l-1), C_(l-2), C_(l-3).
    obs = {(0, 1, 0, 0, 0): 1}
    peak = 1
    for l in range(N+1, 5, -1):
        def limit(a, b, c, e):
            # Earliest index still in the product, or l itself.
            return CAP-l+(4 if e else 3 if c else 2 if b else 1 if a else 0)

        # Digit-free numerator at 3s, after division by 3^l.
        scale = 3**l
        assert 2*CAP + 1 < scale
        base = []
        for d in range(CAP+1):
            coeff, rem = divmod(2*comb(scale, 2*d+1)*3**d, scale)
            assert rem == 0
            base.append(coeff % mod)

        # Horner substitution for H_l. The other exponents in the row
        # describe C_(l-1),...,C_(l-4). Work modulo 3^(CAP+1).
        rows = defaultdict(lambda: defaultdict(int))
        for (d, r, a, b, c), v in obs.items():
            rows[r][d, a, b, c, 0] = v
        for r in range(max(rows), 0, -1):
            below = rows[r-1]
            for (d, a, b, c, e), v in rows.pop(r, {}).items():
                v %= mod
                if not v:
                    continue
                for h in range(limit(a, b, c, e)-d+1):
                    below[d+h, a, b, c, e] += v*base[h]
                if d+1 <= limit(a+3, b, c, e):
                    below[d+1, a+3, b, c, e] -= v
                if d+4 <= limit(a, b+9, c, e):
                    below[d+4, a, b+9, c, e] -= v*9
                if d+13 <= limit(a, b, c+27, e):
                    below[d+13, a, b, c+27, e] -= v*3**10
                if d+40 <= limit(a, b, c, e+81):
                    below[d+40, a, b, c, e+81] -= v*3**36

        # X_n is zero. At every subsequent step extract X_(l-1)^2.
        # A constant cannot contribute the required odd prefix.
        drop = 0 if l == N+1 else 2
        obs = {}
        for (d, a, b, c, e), v in rows[0].items():
            if a >= drop and a+b+c+e > drop:
                v = v * comb(a, drop) % mod
                if v:
                    obs[d, a-drop, b, c, e] = v
        peak = max(peak, len(obs))

    # A feature of this finite computation. No higher or mixed powers
    # remain, and every scaled coefficient permits exact division.
    weights = [0]*64
    for (d, r, a, b, c), v in obs.items():
        assert (r, a, b, c) == (1, 0, 0, 0)
        assert 65 <= d <= 128
        coeff, rem = divmod(v, 3**d)
        assert rem == 0
        weights[d-65] = coeff % 3
    print('peak observer terms', peak, 'terminal terms', len(obs))
    print('weights', ''.join(map(str, weights)))
    return weights


def entry(values, exponent):
    def factor(x, e):
        return (int(x == 0), -x, -1)[int(e)]
    return sum(v*prod(factor(x, e) for x, e in zip(word, exponent))
               for word, v in values.items()) % 3


def det(m):
    return sum(prod(row[i] for row, i in zip(m, p)) *
               (-1)**sum(a > b for i, a in enumerate(p) for b in p[i+1:])
               for p in permutations(range(len(m)))) % 3


def main():
    assert __debug__
    weights = seed()
    ref = run_path(str(HERE.parents[1]/'chapter15/review/check.py'))
    values = {}
    for w in product(range(3), repeat=4):
        f = ref['translate'](ref['response'](''.join(map(str, w))), 1)
        # Z_5 = u^243 F_5(1+1/u) = u H_5(u^2) when X_5=0.
        values[w] = sum(v*f[2*k] for k, v in enumerate(weights)) % 3
    print('n', N, 'columns', *COLS)
    m = [[entry(values, a+b) for b in COLS] for a in ROWS]
    for a, row in zip(ROWS, m):
        print(a, *row)
    assert m == [[0, 1, 2, 1, 1], [0, 0, 2, 1, 2],
                 [2, 1, 1, 0, 1], [0, 1, 1, 2, 2]]
    for end in (3, 4):
        minor = [r[:3]+[r[end]] for r in m]
        print('fourth column', COLS[end], 'determinant', det(minor))
        assert det(minor) == (0 if end == 3 else 2)


if __name__ == '__main__':
    main()
