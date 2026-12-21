"""Check the unit factor in the nonlinear correction against individual trits."""
from argparse import ArgumentParser
from pathlib import Path
from subprocess import check_output


def product(a, b, end):
    c = {}
    items = sorted(b.items())
    for i, x in a.items():
        for j, y in items:
            if i+j >= end:
                break
            c[i+j] = (c.get(i+j, 0)+x*y) % 3
    return {i: x for i, x in c.items() if x}


def coefficients(driver, k, raw=None):
    q = 3**k
    cap = 9*q+2*q-1 if k < 11 else 9*q+6*(q//27)-1
    # Even cap immediately below the strict endpoint.
    cap -= cap % 2
    data = raw.read_bytes() if raw else check_output([driver, '1'*(2*k)+'2', str(cap)])
    rows = data.splitlines()
    assert len(rows) >= cap//2+1
    u, xi = {}, {}
    for h, row in enumerate(rows[:cap//2+1]):
        assert len(row) == 3 and not row.strip(b'012')
        if row[2] != 48:
            assert 2*h >= 9*q
            u[2*h-9*q] = row[2]-48
        # A=x+O(4q), so -A/s^(2q) suffices here.
        if row[0] != 48 and 2*h < 3*q:
            assert 2*h >= 2*q
            xi[2*h-2*q] = (48-row[0]) % 3
    assert xi[0] == 1
    return u, xi


def check(driver, raw11):
    prev, xi = coefficients(driver, 2)
    for k in (2, 5, 8):
        q = 3**k
        u, new_xi = coefficients(driver, k+3, raw11 if k == 8 else None)
        end = 6*q
        linear = [0]*end
        for d, c in prev.items():
            for power, sign in ((3, 1), (9, -1), (27, 1)):
                if power*d < end:
                    linear[power*d] += c*sign
        plain = linear.copy()
        full = linear.copy()
        square = product(prev, prev, q)
        # xi^14 = xi^2 modulo s^q since xi-1 starts at or beyond 2q/3.
        weighted = product(square, product(xi, xi, q), q)
        for output, terms in ((plain, square), (full, weighted)):
            for i, c in terms.items():
                output[3*q+3*i] += c
        def mismatch(row):
            return next(((i, (u.get(i, 0)-c) % 3) for i, c in enumerate(row)
                         if (u.get(i, 0)-c) % 3), None)
        assert mismatch(full) is None
        assert mismatch(plain) is None or mismatch(plain)[0] >= 5*q
        print(f'{k}->{k+3} shifts <{end}', 'linear', mismatch(linear),
              'plain', mismatch(plain), 'weighted', mismatch(full))
        prev, xi = u, new_xi


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('driver')
    parser.add_argument('--raw11', type=Path)
    args = parser.parse_args()
    check(args.driver, args.raw11)
