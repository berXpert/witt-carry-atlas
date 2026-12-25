"""Replay the two reset predictions from length 13 and compare archived measurements."""
from fractions import Fraction
from math import comb
from pathlib import Path
from subprocess import check_output, run
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parents[1]


def neg(w):
    return w.translate(str.maketrans('12', '21'))


def scalar():
    # Delta_2 through degree 27, including the possible denominators.
    for b in (1, -1):
        def F(j, k):
            n = 3**j
            return Fraction(comb(n, k) * b**((n-k) % 2), n)

        def D(j, k):
            return F(j+1, k) - F(j, k)

        for k in range(1, 28):
            diff = D(4, k) - (D(2, k//3) if k % 3 == 0 else 0)
            assert (diff + int(k == 27)).numerator % 3 == 0


def check_side(binary, w):
    data = check_output([binary, w, '3200'], text=True)
    rows = {k: tuple(map(int, r)) for k, *r in map(str.split, data.splitlines())}

    def W(x, j):
        T = (9, 21, 27)[j % 3] * 9**(j//3)
        if not x:
            return min(T, 3**(j+1))
        L = 3**(j+1) if x[-1] == '0' else T
        return min(W(x[:-1], j+1), L * (rows[x[:-1]][0] if len(x) > 1 else 1))

    u, v, f = w[:-4], w[:-3], w[-3]
    D, e0, p0, q0 = rows[u]
    assert D > 0 and e0 == min(p0, q0) == 2*D < rows[u][1+int(f)]
    assert [rows[w[:k]][0] for k in range(10, 14)] == [D, 2*D, 4*D, 6*D]
    assert W(v, 3) > 27*D and W(v, 4) >= 48*D
    d, e, p, q = rows[w]
    assert e == min(p, q) == 2*d and 2*max(p, q) > 5*d
    assert W(w, 1) >= 8*d
    a = '1' if p < q else '2'
    return d, p, q, a, max(p0, q0)


def main(binary):
    scalar()
    census = [r for r in map(str.split, (ROOT/'predict/results.txt').read_text().splitlines())
              if r and len(r[0]) == 13 and r[0].startswith('122')]
    assert len(census) == 210
    suffix = [r for r in census if r[0].endswith(('0211', '0122'))]
    assert len(suffix) == 13
    expected = {}
    for w, _, *fields in suffix:
        d, h, p, q, s, t = map(int, fields[:6])
        if min(2*max(p, q)-5*d, 2*max(s, t)-5*h) <= 0:
            assert 2*max(p, q) == 5*d and 2*max(s, t) == 5*h and d != h
            continue
        x, y, z, a, M = check_side(binary, w)
        X, Y, Z, b, N = check_side(binary, neg(w))
        assert (x, X, y, z, Y, Z) == (d, h, p, q, s, t)
        assert d == h and b == neg(a)
        for label, digits, fast, slow in [('0a', '0'+a, 4*d, 13*d//2),
                                           ('aa', a+a, 6*d, 15*d//2)]:
            ordered = (slow, fast) if a == '1' else (fast, slow)
            expected[w+digits, label] = ordered + ordered[::-1]
        print(w, 'd', d, 'ancestor gap', N-M, 'gap', max(s,t)-max(p,q),
              'delays', 13*d//2, 15*d//2)
    observed = {}
    for line in (ROOT/'tree/results.txt').read_text().splitlines():
        if ' FP ' in line and ' vs ' in line:
            k, label, *_ = line.split()
            observed[k, label] = tuple(map(int, line.split(' vs ')[1].split()))
    assert len(expected) == 18 and observed == expected
    print('All 18 false alarms accounted for, including signed orders.')


if __name__ == '__main__':
    with TemporaryDirectory() as tmp:
        binary = Path(tmp)/'path'
        run(['g++', '-O3', '-std=c++17', ROOT/'horizon/path.cpp', '-lgmp', '-o', binary], check=True)
        main(binary)
