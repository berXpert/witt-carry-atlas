"""Classify the 17/9 entrances and check the alternating tie family.

Use the fast_suffix executable and the existing ratio_seventeen.csv.
--large adds direct entry checks through k=27648.
"""
from argparse import ArgumentParser
from fractions import Fraction as F
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path
import csv

from entry_sources import mix, prod, pw
from signed_cancellation import first, lead, require, rows
from two_units import ghosts

TABLE = Path(__file__).with_name('ratio_seventeen.csv')


def signmul(xs, b):
    return [b*x % 3 for x in xs]


def alternate(start, count):
    w = start
    for _ in range(count):
        w += '0'+str(3-int(w[-1]))
    return w


def source(t):
    i = int(t[-1])
    return t+'0'+str(i)+str(3-i)*3


def tie(exe, t, m):
    a, h = rows(exe, t, m, 2*m, 2*m)
    require(h[0] == int(t[-1]))
    f = mix(h, pw(a, 2, 2*m), 0, -h[0])
    require(not any(f[:m]), t)
    eps = f[m]*a[0] % 3
    g = mix(f[m:], pw(a, 3, m), 0, -eps)
    return a, f[m:], eps, lead(g)[0]


def check_source(exe, t, m, a, f):
    v = source(t)
    b = int(v[-1])
    x, y = rows(exe, v, 17*m, 18*m, 9*m)
    expect = mix(pw(a, 17, m), prod(pw(a, 14, m), f, m), 0, 1)
    require(x[:m] == expect, 'source A', v)
    # Only m coefficients of a are needed before taking the 9th power.
    base = a+[0]*(7*m)
    expect = mix(pw(base, 18, 9*m), pw(base, 24, 9*m), 6*m, 1)
    require(y == signmul(expect, b), 'source B', v)
    # Ninth-power classifier. The relative error in J^17 - b Z^6 is
    # three times the earlier tie excess, through the strict 3m window.
    J = next(ghosts(exe, [(v[:-1], 9*m-1, 1)]))[0]
    require(first(J) == (6*m, b))
    J = list(map(int, J[6*m:]))
    Z = mix(x, y, m, 1)
    diff = mix(pw(J, 17, 3*m), pw(Z, 6, 3*m), 0, -b)
    eps = f[0]*a[0] % 3
    r, _ = lead(mix(f, pw(a, 3, m), 0, -eps))
    require(lead(diff)[0] == 3*r, 'ninth', v)


def test_model(exe, w, k, p, s):
    # U = p*T^(7/3) + s*T^3 below 4. Use a^3 R^3 - p h^29 - s h^18 a^21.
    # The p term needs 5k/9 coefficients of h. The other terms need only l.
    l, n = 4*k//9, 4*k//3
    a, h = rows(exe, w, k, 17*k//9, 5*k//9 if p else l)
    a = a[:l]
    require(a[0] == h[0] == s, w)
    R = mix(pw(h, 9, l), pw(a, 17, l), 0, -1)
    r, _ = lead(R)
    require(r == (7*k//27 if p else k//3), w, r)
    N = prod(pw(a+[0]*(n-l), 3, n), pw(R+[0]*(n-l), 3, n), n)
    if p:
        N = mix(N, pw(h, 29, 5*k//9), 7*k//9, -p)
    N = mix(N, prod(pw(h, 18, n-k), pw(a, 21, n-k), n-k), k, -s)
    require(not any(N), 'model', w, lead(N))
    return w, k, r


def ladder(exe, data):
    start, j, other = data
    t = alternate(start, j-2)
    m = 2**j
    a, f, eps, r = tie(exe, t, m)
    require(eps == 0 and r == m-3, t, eps, r)
    check_source(exe, t, m, a, f)
    b = int(t[-1])
    c = 3-b if other else b
    w = source(t)+'0'+str(b)+str(c)
    return test_model(exe, w, 54*m, (b-c) % 3, 3-b)



def cross(exe, t, m, i, j):
    """Via 34/27. Compare R through relative degree 28m inclusive."""
    v = source(t)
    w = v+'0'+str(i)+'0'+str(j)*2+'0'+str(j)
    n = 28*m+1
    k = 324*m
    x, y = rows(exe, v, 17*m, 18*m, n)
    z = mix(x, y, m, 1)
    a, h = rows(exe, w, k, 612*m, n)
    R = mix(pw(h, 9, n), pw(a, 17, n), 0, -1)
    # Independently check the one-unit predecessor test.
    X, Y = rows(exe, w[:-2], 162*m, 204*m, n)
    single = mix(pw(Y, 27, n), pw(mix(X, Y, 42*m, 1), 34, n), 0, j)
    require(single == R, 'one-unit', w)
    g = mix(pw(y, 306, n), pw(z, 324, n), 0, -1)
    g[-1] = (g[-1]+1) % 3
    require(R == signmul(g, j), 'cross', w, lead(R), lead(g))
    return w, F(lead(R)[0], k)


def measure(exe, item):
    t, m, entries = item
    require(source(t) == entries[0]['word'][:len(t)+5])
    a, f, eps, r = tie(exe, t, m)
    check_source(exe, t, m, a, f)
    stem = t[:-2]
    A, H = next(ghosts(exe, [(stem, 3*m, 2)]))
    d, _ = first(A)
    e, beta = first(H)
    require(2*d == m and e >= m and stem[-1] != '0')
    require(eps == int(e > m) and (e > m or beta != int(t[-1])))
    theta = F(r, m)
    for row in entries:
        w = row['word']
        short = w[-2] == '0'
        if short:
            require(w[-7] == '0' and w[-5] == '0' and w[-4] == w[-3] == w[-1])
            require(theta < F(28, 81))
            predicted = fine = theta/4
        else:
            require(w[-3:-1] == '0'+t[-1])
            predicted = min(theta/2, F(1, 3) if w[-2] == w[-1] else F(7, 27))
            fine = theta/2 if theta < F(8, 9) else None
        require(predicted == F(row['lambda']) and
                fine == (F(row['fine']) if row['fine'] else None), w, theta)
    return (t, m, eps, r, theta, sum(row['word'][-2] == '0' for row in entries))


def groups():
    data = defaultdict(list)
    with TABLE.open() as src:
        for row in csv.DictReader(src):
            w = row['word']
            short = w[-2] == '0'
            t = w[:-12] if short else w[:-8]
            k = int(row['d'])
            scale = 324 if short else 54
            require(k % scale == 0 and w.startswith(source(t)))
            data[t, k//scale].append(row)
    for (t, m), entries in sorted(data.items()):
        require(sum(row['word'][-2] != '0' for row in entries) == 2)
        yield t, m, entries


def transfer(exe, row):
    """Check F_new through the strict 8m window at a one-zero opening."""
    t, m, *_ = row
    a, h = rows(exe, t, m, 2*m, 2*m)
    tau = h[0]
    f = mix(h, pw(a, 2, 2*m), 0, -tau)
    t2 = t+'0'+str(3-tau)
    A, H = rows(exe, t2, 2*m, 4*m, 4*m)
    new = mix(H, pw(A, 2, 4*m), 0, tau)
    val = mix(pw(a, 4, 2*m), pw(a, 5, 2*m), m, tau)
    expected = mix(prod(val, f, 2*m), pw(f, 3, 2*m), 0, 1)
    require(not any(new[:2*m]) and new[2*m:] == expected, 'transfer', t)
    return 1


def general(exe, start):
    """Five alternating steps from an arbitrary unit-ending tie."""
    a, h = next(ghosts(exe, [(start, 200, 2)]))
    d, _ = first(a)
    e, tau = first(h)
    require(e == 2*d, start)
    w = start+'0'+str(3-tau)
    for j in range(1, 6):
        m = 2**j*d
        transfer(exe, (w, m))
        a, f, eps, r = tie(exe, w, m)
        require(eps == 0 and 2**(j-1)*r > (2**(j-1)-1)*m, w, r)
        if j == 5:
            check_source(exe, w, m, a, f)
            return start, m, F(r, m)
        w = alternate(w, 1)


def other(exe, item):
    """An 18/17 source ending in only two units, outside the earlier cap."""
    u, b = item
    v = u+'0'+str(b)*2
    m = 72
    x, y = rows(exe, v, 17*m, 18*m, 9*m)
    z = mix(x, y, m, 1)
    J = next(ghosts(exe, [(v[:-1], 15*m-1, 1)]))[0]
    require(first(J) == (6*m, 3-b))
    J = list(map(int, J[6*m:]))
    require(y == mix(pw(J, 3, 9*m), pw(J, 4, 9*m), 6*m, b))
    diff = mix(pw(J, 17, 3*m), pw(z, 6, 3*m), 0, b)
    r, _ = lead(diff)
    require(F(r, 6*m) == F(1, 16))
    k = 54*m
    for c in (1, 2):
        a, h = rows(exe, v+'0'+str(b)+str(c), k, 17*k//9, k//16+1)
        R = mix(pw(h, 9, len(a)), pw(a, 17, len(a)), 0, -1)
        require(lead(R)[0] == 9*r and lead(R)[1] != 0)
    return 2



def main():
    cli = ArgumentParser(description=__doc__)
    cli.add_argument('ghost', type=Path)
    cli.add_argument('--jobs', type=int, default=1)
    cli.add_argument('--large', action='store_true')
    cli.add_argument('--csv', type=Path)
    args = cli.parse_args()
    exe = args.ghost.resolve()
    with ThreadPoolExecutor(args.jobs) as pool:
        results = list(pool.map(lambda x: measure(exe, x), groups()))
        require(len(results) == 2068 and sum(x[-1] for x in results) == 24)
        print('epsilon', Counter(x[2] for x in results))
        print('theta', Counter(x[4] for x in results))
        print('exceptional', [x[0] for x in results if x[4] >= F(8, 9)])
        print('transfer', sum(pool.map(lambda x: transfer(exe, x), results)), flush=True)
        starts = ['1', '2', '102', '121', '122', '1020211']
        print('arbitrary ties', list(pool.map(lambda x: general(exe, x), starts)), flush=True)
        old = ['10202111021', '10202111022', '20101222011', '20101222012']
        print('two-unit sources beyond the cap', sum(pool.map(
            lambda pair: other(exe, pair), product(old, (1, 2)))), flush=True)
        paths = [(v, j, c) for v in ['102', '201']
                 for j in range(5, 10 if args.large else 7) for c in [0, 1]
                 if j != 9 or not c]
        for row in pool.map(lambda x: ladder(exe, x), paths):
            print('alternating', row, flush=True)
        cases = [(t, m, i, j) for t, m, *_, n in results if n for i, j in product([1, 2], repeat=2)]
        cases += [(alternate(t, q), 4*2**q, i, j) for t in ['102', '201']
                  for q in range(1, 4) for i, j in product([1, 2], repeat=2)]
        print('cross', Counter(v for _, v in pool.map(lambda x: cross(exe, *x), cases)))
    if args.csv:
        with args.csv.open('w', newline='') as f:
            writer = csv.writer(f, lineterminator='\n')
            writer.writerow(['tie', 'm', 'epsilon', 'excess', 'theta', 'one_unit_entries'])
            writer.writerows(results)


if __name__ == '__main__':
    main()
