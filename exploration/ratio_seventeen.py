"""Three coefficient tests for the equal-sign 17/9 inequality.

Use sorted ratio_sources.cpp output and fast_suffix. All divisions are
implemented by common denominators or by dropping known initial powers.
"""
from argparse import ArgumentParser
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import csv

from entry_sources import prod, pw, mix
from signed_cancellation import rows, lead, require
from two_units import ghosts

PAIRS = list(product((1, 2), repeat=2))
STATES = list(product(range(3), repeat=3))
ZERO = (0, 0, 0)


def step(state, i, c):
    p, q, s = state
    return (p-c) % 3, (q-i*p) % 3, (s+i+p+i*q) % 3


def orbit():
    for i, c in PAIRS:
        require(len({step(x, i, c) for x in STATES}) == 27)
    diam = 0
    for x in STATES:
        reach = {x}
        for j in range(1, 28):
            reach |= {step(y, i, c) for y in reach for i, c in PAIRS}
            if len(reach) == 27:
                diam = max(diam, j)
                break
        require(len(reach) == 27)
    return diam


def precision(k):
    # n is the strict precision for the cubed residual, l for a and h.
    n = (31*k+26)//27
    l = (n+2)//3
    require(k % 9 == 0 and l >= n-7*k//9)
    return l, n


def classify(a, h, k, full=False):
    """Return lambda, pivot coefficients, residual excess and numerator."""
    l, n = precision(k)
    require(len(a) == len(h) == l and a[0] == h[0] != 0)
    R = mix(pw(h, 9, l), pw(a, 17, l), 0, -1)
    r, _ = lead(R)
    if 27*r < 7*k:
        return F(r, k), None, F(r, k), []
    N = prod(pw(a+[0]*(n-l), 3, n), pw(R+[0]*(n-l), 3, n), n)
    state = []
    for weight, ha, aa in [(7, 29, 0), (8, 28, 2), (9, 27, 4)]:
        offset = weight*k//9
        length = n-offset
        coeff = N[offset]*(a[0] if weight != 8 else 1) % 3
        state.append(coeff)
        if coeff:
            factor = pw(h, ha, length)
            if aa:
                factor = prod(factor, pw(a, aa, length), length)
            N = mix(N, factor, offset, -coeff)
            require(N[offset] == 0)
    j, _ = lead(N)
    return (F(r, k) if r < l else None, tuple(state),
            F(j, 3*k) if j < n else None, N if full else [])


def read_direct(exe, w, k):
    l, _ = precision(k)
    return classify(*rows(exe, w, k, 17*k//9, l), k, full=True)


def entries(exe, source):
    v, m, n = source
    single = 27*n == 34*m
    require(single or 17*n == 18*m)
    k = 2*m if single else 3*n
    l, _ = precision(k)
    x, y = rows(exe, v, m, n, l)
    z = mix(x, y, n-m, 1)
    b = 3-y[0]
    if single:
        a = [(-b*t) % 3 for t in pw(z, 2, l)]
        h = mix(pw(y, 3, l), pw(z, 4, l), 4*m-3*n, b)
        yield v+'0'+str(b), k, classify(a, h, k)
    else:
        a = pw(y, 3, l)
        h = [(-b*t) % 3 for t in pw(z, 6, l)]
        fourth = pw(z, 4, l)
        for c in (1, 2):
            yield v+'0'+str(b)+str(c), k, classify(
                mix(a, fourth, 4*m-3*n, b-c), h, k)


def inspect(exe, source):
    data = list(entries(exe, source))
    require(len({x[2][2] for x in data}) == 1)
    return data


def verify_edges(exe, item):
    w, k, expected = item
    value, state, obstruction, N = read_direct(exe, w, k)
    require((value, state, obstruction) == expected[:3], w, expected[:3])
    for i, c in PAIRS:
        child = w+str(i)+str(c)
        u, b, e, M = read_direct(exe, child, 3*k)
        require(e == obstruction, child)
        if state is None:
            require(u == value and b is None)
        else:
            require(b == step(state, i, c), child, state, b)
            require(M == pw(N+[0]*(len(M)-len(N)), 3, len(M)), child)
    return 4


def fine(exe, item):
    # Use actual entry rows to test the longer window whenever needed.
    w, k, (value, state, obs, _) = item
    if state is None:
        return value
    p, q, s = state
    require(q == 0)
    n = 4*k//3
    l = 4*k//9
    a, h = rows(exe, w, k, 17*k//9, n)
    R = mix(pw(h, 9, l), pw(a, 17, l), 0, -1)
    require(F(lead(R)[0], k) == value)
    N = prod(pw(a, 3, n), pw(R+[0]*(n-l), 3, n), n)
    m = 7*k//9
    if p:
        N = mix(N, pw(h, 29, n-m), m, -p)
    if s:
        N = mix(N, prod(pw(h, 18, n-k), pw(a, 21, n-k), n-k), k, -s)
    j, _ = lead(N)
    r = F(j, 3*k)
    require(obs is None or r == obs)
    if j == n:
        require(s or p)
        return None
    # A surviving exponent outside Z[1/3] cannot be a model exponent.
    b = r.denominator
    while b % 3 == 0:
        b //= 3
    require(b > 1, w, r)
    return r


def safe(exe, stems):
    queries = [(v, 1024, 1) for w in stems for v in (w, w+'0')]
    stream = iter(ghosts(exe, queries))
    for w in stems:
        a, b = next(stream)[0], next(stream)[0]
        d, t = len(a)-len(a.lstrip('0')), len(b)-len(b.lstrip('0'))
        require(t < len(b) and d < len(a) and 2*t < 3*d, w, d, t)
    return len(stems)



def main():
    cli = ArgumentParser(description=__doc__)
    cli.add_argument('sources', type=Path)
    cli.add_argument('ghost', type=Path)
    cli.add_argument('--jobs', type=int, default=1)
    cli.add_argument('--csv', type=Path)
    args = cli.parse_args()
    exe = args.ghost.resolve()
    sources = sorted((w, int(m), int(n)) for w, m, n in
                     map(str.split, args.sources.read_text().splitlines()))
    require(len({w for w, m, n in sources}) == len(sources))
    print('diameter', orbit(), flush=True)
    print('sources', Counter(F(n, m) for w, m, n in sources), flush=True)
    with ThreadPoolExecutor(args.jobs) as pool:
        stems = sorted({w[:i] for w, m, n in sources for i in range(1, len(w))
                        if w[i-1] != '0' and w[i] == '0'})
        batches = [stems[j:j+20] for j in range(0, len(stems), 20)]
        print('safe zero edges', sum(pool.map(lambda x: safe(exe, x), batches)), flush=True)
        data = [x for group in pool.map(lambda row: inspect(exe, row), sources)
                for x in group]
        require(len({w for w, k, v in data}) == len(data))
        print('lambda', Counter(v[0] for w, k, v in data), flush=True)
        print('obstruction', Counter(v[2] for w, k, v in data), flush=True)
        reps = {}
        for item in sorted(data, key=lambda a: (a[1], len(a[0]), a[0])):
            w, k, (value, state, obs, _) = item
            reps.setdefault((value, state, obs, w[-2]=='0'), item)
        print('direct pair edges', sum(pool.map(
            lambda row: verify_edges(exe, row), reps.values())), flush=True)
        bounds = list(pool.map(lambda row: fine(exe, row), data))
        print('fine bounds (None uses the primitive term)', Counter(bounds), flush=True)
    if args.csv:
        with args.csv.open('w', newline='') as f:
            writer = csv.writer(f, lineterminator='\n')
            writer.writerow(['word', 'd', 'lambda', 'p', 'q', 's', 'coarse', 'fine'])
            for (w, k, (value, state, obs, _)), bound in zip(data, bounds):
                writer.writerow([w, k, value, *(state or ('',)*3), obs, bound])
    for j, predicted in enumerate([F(1,3), F(7,27), F(7,27), F(3,8)]):
        w = '101020101222011'+'11'*j
        k = 864*3**j
        r, state, obs, _ = read_direct(exe, w, k)
        print(w, k, r, state, obs, flush=True)
        require(r == predicted and obs == F(3,8))
    for w in ['102010202111022121212', '201020101222011111111']:
        k = 23328
        l = 4*k//9
        a, h = rows(exe, w, k, 17*k//9, l)
        R = mix(pw(h, 9, l), pw(a, 17, l), 0, -1)
        require(lead(R) == (8928, 2))
        print(w, k, F(8928, k))


if __name__ == '__main__':
    main()
