"""Check the opposite-sign 5/3 seeds, the insertion continuations and the pair recurrence.

The direct checks use the independent integer Witt ghost driver. The large
repeated-pair checks use only the proposed formal coefficient recurrence.
"""
from argparse import ArgumentParser
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
import csv
from fractions import Fraction
from itertools import product
from pathlib import Path

from overflow08 import require
from two_units import first, ghosts

# The minimal seeds have U = u T - u^2 T^(8/3) below relative weight 3.
GROUPS = {
    1: '11021 011021 0011021 1222021',
    2: '22012 022012 0022012 2111012',
    0: '11022 011022 0011022 1222022 22011 022011 0022011 2111011',
}
ROOTS = {w: u for u, words in GROUPS.items() for w in words.split()}


def stem_data(exe):
    words = [''.join(v) for n in range(8) for v in product('012', repeat=n)]
    rows = ghosts(exe, [(v, 512, 2) for v in words])
    stems, depths = {}, {}
    for v, (a, h) in zip(words, rows):
        k, alpha = first(a)
        depths[v] = k
        if v.endswith('0') and v[:-1].endswith(('1', '2')):
            require(2*k < 3*depths[v[:-1]], v)
        if not v.endswith(('1', '2')):
            continue
        require(5*k <= 3*512, v, k)
        e = len(h)-len(h.lstrip('0'))
        if 3*e == 5*k and alpha+int(h[e]) == 3:
            stems[v] = k, alpha
    require(len(stems) == 32)
    require({v for v in stems if v[:-2] not in stems or '0' in v[-2:]} == set(ROOTS))
    return stems


def mul(a, b, n):
    """Truncated convolution over F3."""
    c = [0]*n
    for i, x in enumerate(a[:n]):
        if x:
            for j in range(min(len(b), n-i)):
                c[i+j] += x*b[j]
    return [x % 3 for x in c]


def frob(a, r, n):
    return [a[i//r] if i % r == 0 and i//r < len(a) else 0 for i in range(n)]


def seed_check(A, H, k, u):
    # q^5 = -H, q=T^3. Strip the known initial powers of X.
    # Coefficients of q needed here have relative degree < k.
    a = list(map(int, A[k:2*k]))
    h = [-int(c) % 3 for c in H[5*k//3:5*k//3+k]]
    q = [h[0]]+[0]*(k-1)
    for j in range(1, k):
        partial = mul(frob(q, 3, j+1), mul(q, q, j+1), j+1)[j]
        q[j] = (2*(h[j]-partial)) % 3
    require(mul(frob(q, 3, k), mul(q, q, k), k) == h)
    # a^9 = q^27 + u q^30 - u^2 q^35 through relative degrees < 3k.
    n = 3*k
    rhs = frob(q, 27, n)
    q30 = mul(rhs, frob(q, 3, n), n)
    q35 = mul(q30, h, n)
    for shift, coeff, row in [(k, u, q30), (8*k//3, -u*u, q35)]:
        for j in range(n-shift):
            rhs[j+shift] = (rhs[j+shift]+coeff*row[j]) % 3
    require(rhs == frob(a, 9, n), k, u)


def initial(u, n):
    return (u,)+(0,)*n, (0, (-u*u) % 3)+(0,)*(n-1)


def step(state, i, c, epsilon=1):
    """Full truncated series update. Use epsilon=-1 for equal signs."""
    P, Q = state
    u, L, B = P[0], epsilon*i, epsilon*c
    # f = P/(1+L Z P). Match coefficients in increasing degree.
    f, q = [], []
    for j in range(len(P)):
        f.append((P[j]-L*sum(P[t]*f[j-1-t] for t in range(j))) % 3)
        q.append((Q[j]+L*f[j]-L*sum(Q[t]*f[j-1-t] for t in range(j))
                  + ((L*u*u-B)*f[j-1] if j else 0) + (B*c if j == 1 else 0)) % 3)
    f[0] = (f[0]-c) % 3
    return tuple(f), tuple(q)


def predict(u, tail, k, alpha):
    n = len(tail)//2
    require(n >= 1 and len(tail) == 2*n)
    state = initial(u, n)
    for i, c in zip(tail[::2], tail[1::2]):
        state = step(state, int(i), int(c))
    require(any(state[0]), u, tail)
    for j, (p, q) in enumerate(zip(*state)):
        if p or q:
            r = 3-Fraction(2 if p else 1, 3**j)
            gap = k*r/9
            require(gap.denominator == 1 and 0 < gap < k/3)
            sign = 2*alpha*(p or q)*pow(alpha, r.numerator, 3) % 3
            return int(gap), sign


def residual(A, H, k):
    # D = H^3 + A^5. Strip degree 5k. Enough for every order below 40k.
    n = k
    a = list(map(int, A[k:k+n]))
    h = list(map(int, H[5*k//3:5*k//3+n]))
    a5 = mul(frob(a, 3, n), mul(a, a, n), n)
    return [(x+y) % 3 for x, y in zip(a5, frob(h, 3, n))]


def direct(exe, word, k, alpha):
    A, H = next(ghosts(exe, [(word, 3*k, 2)]))
    require(first(A) == (k, alpha) and first(H) == (5*k//3, 3-alpha), word)
    return A, H, residual(A, H, k)


def suffix(v, b):
    return v+'0'+str(3-b)+str(b)*2+'0'+str(b)*2+'0'


def full(exe, v, k, cap):
    values = [first(y) for y, in ghosts(exe, [(suffix(v, b), cap, 1) for b in (1, 2)])]
    require(values[0] == values[1], v, values)
    return values[0]


def repeated():
    # Compare the closed form at all n <= 243 with the coefficient recurrence.
    state = initial(0, 244)
    for n in range(1, 244):
        state = step(state, 1, 1)
        j = next(j for j, (p, q) in enumerate(zip(*state)) if p or q)
        r = 3-Fraction(2 if state[0][j] else 1, 3**j)
        q = 1
        while n % (3*q) == 0:
            q *= 3
        expected = 3-Fraction(2, 3**((q-1)//2))
        require(r == expected, n, r, expected)
        k = 18*3**n
        gap = 2*k//3**((q-1)//2+2)
        t = 39*k+r*k/9
        require(t == 118*k//3-gap and Fraction(t, 6*k) < Fraction(59, 9), n)
        if n in (1, 3, 9):
            print('11 pairs, depth, order, deficit', n, k, int(t), gap)


def main(args):
    exe = args.ghost.resolve()
    stems = stem_data(exe)
    records = []
    for v, (k, alpha) in stems.items():
        A, H, D = direct(exe, v, k, alpha)
        if v in ROOTS:
            seed_check(A, H, k, ROOTS[v])
        t, sign = full(exe, v, k, 48*k)
        if any(D):
            j = next(i for i, a in enumerate(D) if a)
            require((t, sign) == (39*k+j, D[j]), v)
        else:
            raise ValueError(("no residual below 40k", v))
        require(39*k < t < 48*k, v)
        if v not in ROOTS:
            require(3*t < 118*k, v)
        records.append((v, k, 6*k, suffix(v, 1), suffix(v, 2), t, sign if sign == 1 else -1,
                        t-39*k, 48*k-t, str(Fraction(t, 6*k))))
    print('seed identities', len(ROOTS), 'stems', len(stems),
          'branches by (k,t)', Counter((r[1], r[5]) for r in records for _ in range(2)))
    if args.csv:
        with args.csv.open('w', newline='') as out:
            writer = csv.writer(out, lineterminator='\n')
            writer.writerow('v k m word_b1 word_b2 t sign extra_after_39k remaining_to_48k ratio'.split())
            writer.writerows(records)

    def test(item):
        v, tail = item
        z = v+tail
        k0, alpha = stems[v]
        k = k0*3**(len(tail)//2)
        j, sign = predict(ROOTS[v], tail, k, alpha)
        D = direct(exe, z, k, alpha)[2]
        require(not any(D[:j]) and D[j] == sign, z, j, sign)
        if k <= args.full_limit:
            require(full(exe, z, k, 40*k) == (39*k+j, sign), z)
            return 2
        return 0

    cases = [(v, ''.join(tail)) for v in ROOTS
             for n in range(1, (11-len(v))//2+1)
             for tail in product('12', repeat=2*n)]
    with ThreadPoolExecutor(args.jobs) as pool:
        print('direct signed residuals', len(cases), 'full extended branches', sum(pool.map(test, cases)))
    require(max(Fraction(row[5], row[2]) for row in records) == Fraction(355, 54))
    repeated()
    print('11 repeated, recurrence vs formula through 243 pairs passed')


if __name__ == '__main__':
    cli = ArgumentParser(description=__doc__)
    cli.add_argument('ghost', type=Path)
    cli.add_argument('--jobs', type=int, default=1)
    cli.add_argument('--csv', type=Path)
    cli.add_argument('--full-limit', type=int, default=162, help='maximum extended k for full suffix checks')
    main(cli.parse_args())
