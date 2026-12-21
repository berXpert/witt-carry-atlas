"""Equal-sign counterpart to opposite_stems.py. Test the two-zero response directly."""
from argparse import ArgumentParser
from concurrent.futures import ThreadPoolExecutor
from fractions import Fraction
from itertools import product
from pathlib import Path

from opposite_stems import ROOTS, first, frob, ghosts, mul
from overflow08 import require


def paired(word):
    return word[:-2]+word[-2:].translate(str.maketrans('12','21'))


def seed(A, H, k, u):
    # q = T^3, q^5 = H after removing leading monomials.
    a = list(map(int, A[k:2*k]))
    h = list(map(int, H[5*k//3:5*k//3+k]))
    q = [h[0]]+[0]*(k-1)
    for j in range(1, k):
        term = mul(frob(q, 3, j+1), mul(q, q, j+1), j+1)[j]
        q[j] = (2*(h[j]-term)) % 3
    require(mul(frob(q, 3, k), mul(q, q, k), k) == h)
    n = 3*k
    rhs = frob(q, 27, n)
    q30 = mul(rhs, frob(q, 3, n), n)
    q35 = mul(q30, h, n)
    for shift, coeff, row in [(k, u, q30), (8*k//3, u*u, q35)]:
        for j in range(n-shift):
            rhs[j+shift] = (rhs[j+shift]+coeff*row[j]) % 3
    require(rhs == frob(a, 9, n), k, u)


def step(state, i, c):
    P, Q = state
    u, v = P[0], Q[0]
    J = -c+i*(u*u-v)
    p, q = [(u-c) % 3], [(v-i*u) % 3]
    for n in range(1, len(P)):
        p.append((P[n]+i*u*(p[n-1]+(c if n == 1 else 0))) % 3)
        q.append((Q[n]-i*p[n]-J*p[n-1]-(i*c*(u*u-v) if n == 1 else 0)) % 3)
    return tuple(p), tuple(q)


def predict(u, tail, k, alpha):
    n = len(tail)//2
    state = (u,)+(0,)*n, (0, u*u % 3)+(0,)*(n-1)
    for i,c in zip(tail[::2],tail[1::2]):
        state = step(state, int(i), int(c))
    require(any(state[0]), u, tail)
    for j,(p,q) in enumerate(zip(*state)):
        if p or q:
            r = 3-Fraction(2 if p else 1,3**j)
            gap = k*r/9
            require(gap.denominator == 1 and 0 < 3*gap < k)
            return 5*k+int(gap), alpha*(p or q)*pow(alpha,r.numerator,3) % 3


def run(exe, pool):
    seeds = {}
    for old, c in ROOTS.items():
        w, u = paired(old), (-c) % 3
        a,h = next(ghosts(exe, [(w,180,2)]))
        k, alpha = first(a)
        require(first(h) == (5*k//3, alpha), w)
        seed(a,h,k,u)
        seeds[w] = k,alpha,u
    def test(pair):
        v, tail = pair
        k0,alpha,u = seeds[v]
        k = k0*3**(len(tail)//2)
        e, sign = predict(u,tail,k,alpha)
        a,h = next(ghosts(exe, [(v+tail+'00', e, 2)]))
        require(first(a) == (k,alpha) and first(h) == (e,sign),v,tail,e,sign,first(h))
        return 1
    cases = [(v,''.join(tail)) for v in seeds for n in range(1,(11-len(v))//2+1)
             for tail in product('12',repeat=2*n)]
    print('equal roots',len(seeds),'signed predictions',sum(pool.map(test,cases)))
    state = (0,)*245, (0,)*245
    for n in range(1,244):
        state = step(state,2,1)
        j = next(j for j,(p,q) in enumerate(zip(*state)) if p or q)
        r = 3-Fraction(2 if state[0][j] else 1,3**j)
        q = 1
        while n % (3*q) == 0:
            q *= 3
        expected = 1 if q == 1 else Fraction(7,3) if q == 3 else 3-Fraction(1,3**(2*q//3-2))
        require(r == expected,n,r,expected)
    print('21 recurrence vs formula through 243 pairs passed')


if __name__ == '__main__':
    cli = ArgumentParser(description=__doc__)
    cli.add_argument('ghost',type=Path)
    cli.add_argument('--jobs',type=int,default=1)
    args = cli.parse_args()
    with ThreadPoolExecutor(args.jobs) as pool:
        run(args.ghost.resolve(), pool)
