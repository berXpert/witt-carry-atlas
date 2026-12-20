"""Finite ternary Witt witness check. Python 3.9+, standard library. Keep asserts on."""
from collections import defaultdict
from fractions import Fraction
from functools import cache
from math import comb
from pathlib import Path

A = '0101101'
C = '01010110101'
W = '12' + C + '1' + A
tail = C + '1'
scale = 1296  # one unit of weight represents this many degrees in t
assert W == '120101011010110101101'
lines = Path('verified.txt').read_text().splitlines()
assert len(lines) == len(W) + 3
orders = []
for j, line in enumerate(lines[:-1]):
    i, d, lead = map(int, line.split())
    assert i == j and 0 < d <= 66096 and lead in (1, 2)
    orders.append(d)
assert lines[-1] == 'change 66096'
assert orders[-2:] == [22032, 31104]
assert 8*66096 == 17*orders[-1]
assert orders[2] == 4 and orders[13:15] == [456, 864]

@cache
def coefficient(b, i, k):
    """Coefficient of z^k in f_{b,i}. Drop only multiples of 3."""
    def f(j):
        if k > 3**j or (b == '0' and k != 3**j):
            return Fraction(0)
        sign = -1 if b == '2' and k % 2 == 0 else 1
        return Fraction(sign*comb(3**j, k), 3**j)
    x = f(i+1) - f(i)
    return x if x.numerator % 3 else 0

def degree(b, i):
    """Lower bound proved in the note."""
    return 3**i if b == '0' else (4 if i % 2 else 2)*3**(i//2)

# Direct checks on all correction exponents used in the tail polynomials.
for i in range(len(tail)+1):
    for b in '01':
        for k in range(1, min(340, degree(b, i))):
            assert not coefficient(b, i, k)

# Required weights for all actual responses through the last digit and the
# remaining row 1. The putative orders are checked in the forward pass.
expected = [17, 17, 34, 34, 68, 68, 136, 408, 480, 960, 960, 1920, 3672, 5760]
size = len(expected)
cut = [0]*(size-2) + expected[-2:]
for j in reversed(range(len(tail))):
    cut[j] = expected[j]
    for k in range(j+1, size):
        p = degree(tail[j], k-j-1)
        cut[j] = max(cut[j], cut[k] - (p-1)*expected[j])
assert max(cut) < 340*17
print('Inclusive cutoffs', cut)

# Incoming carry rows at W. The unique minimum for row 3 proves exact
# weight 72 because the exponent-54 coefficient is a unit.
lower = [orders[len(W)]//scale]
assert orders[len(W)] == 17*scale
for i in range(1, size):
    terms = [(degree(b, i+len(W)-1-j)*orders[j], j, b)
             for j, b in enumerate(W)]
    terms.extend((degree(b, i+len(W)), -1, b) for b in '01')
    terms.sort()
    lower.append(terms[0][0]//scale)
    if i == 3:
        assert terms[0] == (72*scale, 17, '1')
        assert terms[1][0] > terms[0][0]
        assert coefficient('1', 6, 54) % 3 in (1, 2)
print('Incoming weights', lower)

# A monomial key is (weight, exponent vector packed in base 65536).
# Total exponents are below 340, so addition cannot carry across fields.
def multiply(left, right, cap):
    product = defaultdict(int)
    for (a, p), c in left.items():
        for (b, q), d in right.items():
            if a+b <= cap:
                product[a+b, p+q] += c*d
    return product

def label(p):
    return ' '.join(f'z{i}^{p >> (16*i) & 65535}' for i in range(size)
                    if (p >> (16*i)) & 65535)

rows = [defaultdict(int) for _ in cut]
for j in range(size):
    response = {}
    for key, c in rows[j].items():
        c = Fraction(c)
        if c.numerator % 3 == 0:
            continue
        if c.denominator != 1:
            # Group fractional terms with the incoming unknown. This
            # aggregate is integral, and cannot change the row 3 lead.
            assert key[0] >= lower[j] and (j != 3 or key[0] > lower[j])
        else:
            response[key] = int(c) % 3
    if lower[j] <= cut[j]:
        response[lower[j], 1 << (16*j)] = 1
    d = min(a for a, p in response)
    leading = [(p, c) for (a, p), c in response.items() if a == d]
    assert d == expected[j] and len(leading) == 1
    p, c = leading[0]
    assert p & ~(65535 | (65535 << 48)) == 0  # z0 and z3 alone
    assert d == 17*(p & 65535) + 72*(p >> 48)
    print(j, d, d*scale, c, label(p))
    if j >= len(tail):
        continue
    for k in range(j+1, size):
        i = k-j-1
        start = degree(tail[j], i)
        if start*d > cut[k]:
            continue
        power = response
        for l in range(1, min(3**(i+1), cut[k]//d)+1):
            if l > 1:
                # Before the first surviving power the remaining factors
                # must still contribute at least (start-l)*d.
                power = multiply(power, response, cut[k]-max(0, start-l)*d)
            f = coefficient(tail[j], i, l)
            if f:
                for key, value in power.items():
                    if key[0] <= cut[k]:
                        rows[k][key] -= value*f

u, v, h = (n*scale for n in expected[-3:])
assert v < 2*u and h < 3*v
assert (u, v, h) == (2488320, 4758912, 7464960)
assert (Fraction(v,u), Fraction(h,v)) == (Fraction(153,80), Fraction(80,51))
assert Fraction(orders[22],orders[21]) == Fraction(24,17)
for s, x, y in [(W,orders[21],orders[22]), (W+'1',orders[22],66096),
                (W+C,u,v), (W+C+'1',v,h)]:
    print(s, len(s), x, y, Fraction(y,x))
