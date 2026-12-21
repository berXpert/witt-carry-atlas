"""Check the seed, coefficient cycle and optional genuine-word tests. Python 3.10+."""
import argparse
import subprocess
import sys
from functools import lru_cache
from struct import pack, unpack

def mul(a, b):
    # Pack coefficients in disjoint 32-bit slots for exact convolution.
    n = len(a)
    assert n == len(b) and 4 * n < 2 ** 32
    fmt = '<%dI' % n
    x, y = [int.from_bytes(pack(fmt, *u), 'little') for u in (a, b)]
    buf = (x * y % (1 << 32 * n)).to_bytes(4 * n, 'little')
    return [v % 3 for v in unpack(fmt, buf)]

def pw(a, n):
    if n == 0:
        return [1] + [0] * (len(a) - 1)
    if n == 1:
        return a
    assert n > 0
    y = pw(a, n // 2)
    z = mul(y, y)
    return z if n % 2 == 0 else mul(z, a)

def minus(a, b):
    assert len(a) == len(b)
    return [(x - y) % 3 for x, y in zip(a, b)]

def lead(a):
    return next(((i, 1 if c == 1 else -1) for i, c in enumerate(a) if c), (len(a), 0))

@lru_cache(None)
def raw(w, cap, count=1):
    lines = subprocess.check_output([args.driver], input=f'{w} {cap} {count}\n', text=True).split()
    assert len(lines) == count and all((len(s) == cap + 1 for s in lines))
    return [list(map(int, s)) for s in lines]

def unit(w, d, n, sign=-1):
    a = raw(w, d + n - 1)[0]
    assert lead(a) == (d, sign), (w, lead(a))
    return [sign * c % 3 for c in a[d:]]

def seed():
    assert lead(raw('1210', 40)[0]) == (6, -1)
    assert lead(raw('12101', 40)[0]) == (12, -1)
    x, j, u, v = raw('121010', 287, 4)
    assert lead(x) == (12, -1)
    assert lead(minus(j, minus(pw(x, 3), pw(x, 4))))[0] >= 60
    assert lead(minus(u, pw(x, 6)))[0] >= 84
    assert lead(minus(v, pw(x, 9)))[0] >= 144
    x = unit('121010', 12, 15)
    h = unit('121010110', 84, 15)
    X = unit('12101010', 24, 15)
    H = unit('12101010110', 180, 15)
    ze = unit('12101012220', 204, 15)
    assert not any(minus(ze, mul(pw(x, 10), h))[:12])
    assert x[:3] == [1, 0, 1] and h[:3] == [1, 0, 0]
    assert minus(X, pw(x, 2)) == mul(pw(x, 2), [0] * 12 + [1, 0, 1])
    assert minus(H, mul(pw(x, 8), h)) == [0] * 14 + [2]
    print('Seed, row bounds and initial ratios passed.', file=sys.stderr)

def expected(k, v):
    if k == 1:
        return (216, 1 if v == 1 else -1)
    l = 2 ** (k - 1)
    a, b = (l * (1 - k), l * (k - 2)) if v == 1 else (-2 * l * (k + 1), 2 * l * k)
    j, c = (12, a) if a % 3 else (14, b)
    assert c % 3
    return (27 * j, 1 if c % 3 == 2 else -1)

def run():
    # Compare fractions by cross multiplication. All denominators are units.
    n = 1150
    results = {}
    prefixes = {}
    x = unit('121010', 12, n)
    h = unit('121010110', 84, n)
    print('k,family,stage,J,first_error,sign,precision')
    for k in range(1, args.prefix + 1):
        l = 2 ** (k - 1)
        m = 12 * l
        w = '1210' + '10' * k
        nx = n if k <= args.full else 150
        X = unit(w, m, nx)[:150]
        H = unit(w + '110', 8 * m - 12, 150)
        if k >= 3:
            r = min(150, 12 + m // 4)
            y = minus(mul(H, pw(oldX, 8)), mul(oldH, pw(X, 8)))
            t = [0] * 12 + mul(pw(oldX, 8), pw(X, 8))[:-12]
            assert not any(minus(y, [-c % 3 for c in t])[:r])
        oldX, oldH = (X, H)
        for s, p, v in [('12220', 18 * l - 1, 1), ('11010', 16 * l - 2, 2)]:
            z = unit(w + s, 12 * p, nx)[:150]
            if k >= 2:
                U = mul(pw(z, l), pw(x[:150], 7 * l * v))
                V = mul(pw(X, p), pw(h[:150], l * v))
                r, c = lead(minus(U, V))
                assert (27 * r, -c) == expected(k, v)
                prefixes[k, v] = (U, V)
                if k >= 9:
                    # Compare a three-step product before the 54th power.
                    u0, v0 = prefixes[k - 3, v]
                    diff = minus(mul(U, u0), mul(V, v0))
                    degree, sgn = lead(diff)
                    e0, c0 = expected(k - 3, v)
                    assert (27 * degree, -sgn) == (9 * e0, c0)
                    print(f'Prefix product {k - 3},{k} family {v}: before power 54, degree {degree}, sign {sgn}', file=sys.stderr)
            if k > args.full:
                print(k, 'EF'[v - 1], 'prefix', '', 27 * r, -c, 150, sep=',')
                continue
            a, b = raw(w + s + '11', 72 * p + n - 1, 2)
            assert lead(a) == (54 * m, -1) and lead(b) == (72 * p, -1)
            A = [-c % 3 for c in a[54 * m:54 * m + n]]
            B = [-c % 3 for c in b[72 * p:]]
            ax = lead(minus(A, pw(unit(w, m, n), 54)))
            if 18 * m < n:
                assert ax == (18 * m, 1 if v == 1 else -1)
            else:
                assert ax == (n, 0)
            assert lead(minus(B, pw(unit(w + s, 12 * p, n), 6)))[0] >= min(n, (126 if v == 1 else 108) * m - 72 * p)
            L, R = (pw(B, 9 * l), pw(A, p))
            U = mul(L, pw(x, 7 * 54 * l * v))
            V = mul(R, pw(h, 54 * l * v))
            J = lead(minus(L, R))[0]
            r, c = lead(minus(U, V))
            assert J == 54 and (r, c) == expected(k, v)
            print(k, 'EF'[v - 1], 'full', J, r, c, n, sep=',')
            results[k, v] = (U, V)
            steps = [(3, 8), (6, 64)]
            if v == 2:
                steps.append((1, 4))
            for step, power in steps:
                i = k - step
                if i < 2:
                    continue
                a1, b1 = results[i, 1 if step == 1 else v]
                cut = min(n, 18 * (6 << i), 27 * (12 + (3 << i)))
                assert not any(minus(mul(U, pw(b1, power)), mul(V, pw(a1, power)))[:cut])
if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    ap = argparse.ArgumentParser()
    ap.add_argument('--driver', default='./ghost')
    ap.add_argument('--full', type=int, default=3)
    ap.add_argument('--prefix', type=int, default=4)
    args = ap.parse_args()
    assert 1 <= args.full <= 8 and args.full <= args.prefix <= 10
    seed()
    run()
