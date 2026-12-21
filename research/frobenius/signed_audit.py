"""Reproduce the local coefficient checks. No three-step recurrence in the driver."""
import argparse
import csv
from pathlib import Path
from subprocess import check_output


def run(binary, w, cap):
    return check_output([binary, w, str(cap)])


def read(data, cap):
    rows = data.splitlines()
    assert len(rows) == cap//2+1
    assert all(len(row) == 3 and row.strip(b'012') == b'' for row in rows)
    return rows


def discrepancy(rows, k):
    base = 9*3**k
    terms = {2*h-base: row[2]-48 for h, row in enumerate(rows) if row[2] != 48}
    assert min(terms) >= 0
    return terms


def predicted(u, cutoff):
    r = {}
    def accumulate(h, c):
        if h < cutoff:
            r[h] = (r.get(h, 0)+c) % 3
    for i, a in u.items():
        for stride, sign in [(3, 1), (9, -1), (27, 1)]:
            accumulate(i*stride, a*sign)
    return {h: c for h, c in r.items() if c}


def corrected(r, u, q):
    # Add s^(3q) U^6 = s^(3q) (U^3)^2 strictly below 5q.
    out = r.copy()
    items = sorted(u.items())
    for i, a in items:
        for j, b in items:
            h = 3*q+3*(i+j)
            if h >= 5*q:
                break
            out[h] = (out.get(h, 0) + a*b) % 3
    return {h: c for h, c in out.items() if c}


def below(f, stop):
    return {i: c for i, c in f.items() if i < stop}


def check_forecast(u):
    base = 9*3**11
    with Path(__file__).with_name('predicted-k11.csv').open() as source:
        rows = list(csv.DictReader(source))
    f = {int(r['shift']): int(r['residue']) for r in rows}
    assert len(f) == len(rows) == 419
    assert all(base+int(r['shift']) == int(r['degree']) for r in rows)
    assert f == below(u, 13122)
    print('k=11 forecast: 419 nonzero, 12703 zero, no earlier term')


def compare(k, u, v):
    q = 3**k
    e = 3**((k+4)//3)
    a = predicted(u, 5*q)
    b = below(v, 5*q)
    mismatch = sorted(i for i in a.keys() | b.keys() if a.get(i, 0) != b.get(i, 0))
    if k == 2:
        assert not mismatch
    else:
        h = 3*q+6*e
        assert mismatch[0] == h and (b.get(h, 0)-a.get(h, 0)) % 3 == 1
    assert corrected(a, u, q) == b
    print(f'{k}->{k+3}: first linear mismatch below {5*q} =',
          mismatch[0] if mismatch else 'none', f'corrected mismatches = 0, nonzero = {len(b)}')


def seed_v(driver):
    # A=1+x, B=1+y+(1+x)^2, so y-x^2=B+1+x+x^2.
    rows = read(run(driver, '1111', 60), 60)
    x = [int(r[:1]) for r in rows]
    x[0] -= 1
    v = [int(r[1:2]) for r in rows]
    v[0] += 1
    for i, a in enumerate(x):
        v[i] += a
        for j, b in enumerate(x[:len(x)-i]):
            v[i+j] += a*b
    assert {2*i: a%3 for i,a in enumerate(v) if a%3} == {54: 2, 60: 1}
    print('y_2-x_2^2 through degree 60: -s^54+s^60')


def main():
    if not __debug__:
        raise RuntimeError('Enable assertions')
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('driver')
    ap.add_argument('--through', type=int, choices=[5, 8, 11], default=11)
    args = ap.parse_args()
    seed_v(args.driver)
    prev = None
    for k, cap in [(2, 150), (5, 2800), (8, 71000), (11, 1660000)]:
        if k > args.through:
            break
        w = '1'*(2*k)+'2'
        rows = read(run(args.driver, w, cap), cap)
        u = discrepancy(rows, k)
        e = 3**((k+4)//3)
        j = (k-2)//3
        early = {e: 1, 5*e//3: 1, 19*e//9: 1, 31*e//9: 1, 3*e: (-1-j) % 3}
        assert below(u, 31*e//9+1) == {h: c for h, c in early.items() if c}
        print('k', k, 'leading absolute terms', [(9*3**k+i,u[i]) for i in sorted(u)[:4]])
        if k == 11:
            check_forecast(u)
        if prev is not None:
            compare(k-3, prev, u)
        prev = u


if __name__ == '__main__':
    main()
