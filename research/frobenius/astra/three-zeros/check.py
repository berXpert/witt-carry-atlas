"""Independent checks on the two closed families, the table and scalar endpoints."""
from collections import Counter
from csv import DictReader
from fractions import Fraction as F
from itertools import combinations
from math import comb
from pathlib import Path
from classify import Tail
from position import position, classify


def scalar(j, d):
    a = 3**j
    return F(comb(3*a,d),3*a)-F(comb(a,d),a)


def delta(j, d):
    return scalar(j+2,d)-(0 if d % 3 else scalar(j,d//3))


def negligible(x):
    return x.numerator % 3 == 0


def check(rows):
    assert negligible(delta(0,9)+F(1,3)) and negligible(delta(0,10)+1)
    assert negligible(delta(2,27)+1)
    assert all(negligible(delta(2,d)) for d in range(28,33))
    print('Scalar checks passed')
    for b, (r,s) in enumerate([(F(38,9),1),(F(110,27),1),(F(110,27),-1),(F(998,243),1)]):
        _, t = classify(2,7,10+6*b)
        assert (t.r,t.s,t.c) == (r,s,-1)
        assert t.at(t.k0+2) == (27*t.scale*r,s)
    print('Digit-rule arithmetic passed for b=0,1,2,3')
    seen = set()
    count = Counter()
    for row in rows:
        i,j,h,k0 = (int(row[a]) for a in ('i','j','h','k0'))
        seen.add((i,j,h))
        z = row['first_R']
        first = int(z[:-1]), 1 if z[-1] == '+' else -1
        args = k0,F(row['M']),F(row['r']),int(row['sign']),int(row['c'])
        t = Tail(*args, tie=first if args[2] >= 6 else None)
        assert t.at(k0) == first
        p = position(i,j,h)
        if p:
            assert p[1] == t, ((i,j,h),p,t)
            count['adjacent' if h-j == 1 else 'even'] += 1
    assert set(combinations(range(1,15),3)) <= seen
    print('Closed formulas matching table',dict(count))

    total = 0
    largest = (F(0), ())
    for i,j,h in combinations(range(1,81),3):
        p = position(i,j,h)
        if not p:
            continue
        base, tail = p
        for k in range(h//2, 41):
            d, s = base if k == h//2 else tail.at(k)
            assert d % 2 == 0 and s in (-1,1)
            assert 4*3**(k-1) <= d <= 466*3**k//81, (i,j,h,k,d)
            if d > largest[0]*3**k:
                largest = F(d,3**k), (i,j,h,k,s)
            total += 1
    print('Arithmetic checks through k=40',total,'maximum and first witness',largest)


if __name__ == '__main__':
    with Path(__file__).with_name('tails.csv').open() as src:
        check(DictReader(src))
