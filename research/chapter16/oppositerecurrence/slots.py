"""Check the two-slot rule on every odd basis monomial below the degree cap."""
from pathlib import Path
from runpy import run_path


if __name__ == '__main__':
    assert __debug__
    cubic = run_path(str(Path(__file__).resolve().parents[1]/'prefix30/cubic.py'))
    for n in range(3, 7):
        q = 3**n
        row = ([1], [0], [0])
        terms = []
        for k in range(3*q+6):
            # Small u powers may reach h after T=-w-w^3-... substitution.
            padded = tuple(v+[0]*max(0, q+3-len(v)) for v in row)
            terms.append(cubic['read'](padded, q+2))
            row = cubic['times_u'](row)
        components = list(zip(*terms))
        count = 0
        for k in range(1, 3*q, 2):
            c, a, b = ((v[k+7]+v[k+6]-v[k+1]-v[k]) % 3 for v in components)
            assert c == 0
            assert a == (-int(k in (1, 2*q+1))) % 3
            assert b == int(k in (1, q+2, 2*q+1))
            count += 1
        print('n', n, 'odd basis monomials checked', count)
