"""Replay last-trit interpolation through six and the quadratic collision at ten."""
from itertools import product
from math import comb
from pathlib import Path
from runpy import run_path

from audit import Elimination, digits, linear, prior_rows, split


chapter = Path(__file__).resolve().parents[1]
ref = run_path(str(chapter.parent/'chapter15/review/check.py'))


def coefficient_data():
    # For h^i the pure-P term after clearing denominator nine.
    pure = []
    for i in range(1, 9):
        num = -comb(9, i)
        if 3 <= i <= 6:
            num += 3*comb(3, i-3)
        assert num % 9 == 0
        pure.append(num//9)
    assert [c % 3 for c in pure] == [2, 2, 0, 2, 2, 0, 2, 2]
    print('P^(9-i) h^i coefficients', *pure)


def z(word):
    f = ref['response'](word)
    return [0] + ref['translate'](f, 1)[::-1]


def changes(p, q):
    # Exact integer packing before reduction. Each product coefficient
    # is bounded by the product of the sums of its input coefficients.
    n = len(p)-1
    assert len(p) == n+1 and len(q) == 3*n+1
    width = ((sum(p)+sum(q)+1)**8).bit_length()
    a, b = (sum(c << (i*width) for i, c in enumerate(r)) for r in [p, q])

    def slot(k, r):
        return (r >> (k*width)) & ((1 << width)-1)

    l1, l2 = b*b*a**2, a**8
    t1, t2, t3 = b*b*a, a**7, b*a**4

    def l(k):
        return slot(k, l1) - slot(k, l2)

    def t(k):
        return slot(k, t1) - slot(k, t2) - slot(k, t3)

    u1 = l(2*n+2)
    u2 = t(n+2)
    v1 = l(5*n+1) + slot(3*n+1, b*a**3) - slot(n+1, a**4)
    v2 = t(4*n+1) - slot(2*n+1, b*a**2) - slot(2*n+1, a**5)
    first = bytes(n) + bytes(l(i) % 3 for i in range(2*n+1))
    second = bytes(2*n) + bytes(t(i) % 3 for i in range(n+1))
    # Derivatives at the two adjustable high coefficients of q.
    d = -slot(n+3, a*b) - slot(n+3, a**4)
    e = -slot(2*n+3, a**2*b) + slot(3, a**3)
    f = -slot(2*n+5, a**2*b) + slot(5, a**3)
    return [x % 3 for x in (u1, u2, v1, v2)], first, second, (d % 3, e % 3, f % 3)


def coefficients(triple):
    zero, pos, neg = triple
    return [(neg-pos) % 3, (-zero-pos-neg) % 3]


def verify(n):
    lines = (chapter/'opposite32'/f'{n}.txt').read_text().splitlines()
    assert len(lines) == 3**(n-1)
    early = {}
    first, second = [], []
    for i, word in enumerate(product('012', repeat=n-2)):
        u, v = [], []
        for line in lines[3*i:3*i+3]:
            a, b, f = map(int, line.split())
            assert (a+b-1) % 3 == f
            u.append((a+b) % 3)
            v.append((1-a) % 3)
        w = ''.join(word)
        p, q = z(w), z(w+'0')
        coeffs, l, t, _ = changes(p, q)
        assert coeffs == coefficients(u) + coefficients(v)
        first.append(l)
        second.append(t)
        early[w] = (p, q, u[0], v[0], coeffs)
    N = 3**(n-1)
    # The rightmost pivot positions on coefficient-reversed rows
    # are precisely the leftmost scheduled losses on the originals.
    schedule = []
    for e in product(range(3), repeat=n-2):
        d = 1
        if any(e):
            r = next(i for i, x in enumerate(e, 1) if x)
            d += sum(x*(3**i-1) for i, x in enumerate(e, 1)) + 2*(n-1-r)
        schedule.extend((N+d+3, 2*N+d+2))
    proof = Elimination([row[::-1] for row in first+second])
    assert proof.cols == sorted(3*N-i for i in schedule)
    count = controls(n, early) if n <= 5 else 0
    print('n', n, 'earlier words', len(early), 'coefficients', 4*len(early),
          'polynomial rank', proof.rank, 'control tests', count)


def controls(n, early):
    N, j, count = 3**(n-1), (n-1)//2, 0
    for w, (p, q, u0, v0, old) in early.items():
        opposite = ''.join(str(-int(x) % 3) for x in w[:j])+w[j:]
        if w >= opposite:
            continue
        a, b, uopp, vopp, other = early[opposite]
        # At three test all four nonconstant targets, then test three choices
        # on every pair through five. Constants are separately adjustable.
        targets = (product(range(3), repeat=4) if n == 3 else
                   [(0,0,0,0), (1,2,1,2), (2,1,0,1)])
        for target in targets:
            count += 1
            row = q[:]
            def add(i, x):
                row[i] = (row[i]+x) % 3

            h = (target[1]-old[1]+other[1]) % 3
            add(N, h)
            neg = b[:]
            neg[N] = (neg[N]-h) % 3
            wanted = [(x+y) % 3 for x, y in zip(target, changes(a, neg)[0])]
            add(N+2, 1-changes(p, row)[3][0])
            add(2*N-1, wanted[0]-changes(p, row)[0][0])
            add(2*N+1, changes(p, row)[3][1])
            add(2*N+3, changes(p, row)[3][2]-1)
            assert changes(p, row)[3] == (1, 0, 1)
            add(3*N-4, wanted[2]-changes(p, row)[0][2])
            add(3*N-2, wanted[3]-changes(p, row)[0][3])
            assert changes(p, row)[0] == wanted
            # A separate increment in each slot of the constant polynomial.
            for x, y in [(u0, uopp), (v0, vopp)]:
                for c in range(3):
                    inc = (c-x+y) % 3
                    assert (x+inc-y) % 3 == c
    return count


def collision():
    u, v = prior_rows(10)
    l, q, _ = split(u)
    r, t, _ = split(v)
    proof = Elimination(q+t, track=True)
    assert proof.rank == 79 and len(proof.relations) == 1
    d = proof.relations[0]
    common = linear(d[:40], q)
    assert any(common) and common == linear(bytes(-c % 3 for c in d[40:]), t)
    residual = linear(d, l+r)
    assert any(residual)
    print('n 10 quadratic relation', digits(d))
    print('common row', digits(common))
    print('linear residual', digits(residual))


if __name__ == '__main__':
    assert __debug__
    coefficient_data()
    for n in range(3, 7):
        verify(n)
    collision()
