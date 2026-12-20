"""Symbolic weighted identities and a direct test of the full short polynomial."""
from argparse import ArgumentParser
from itertools import product
from pathlib import Path
from sympy import Poly, binomial, prod, symbols

from overflow08 import require
from two_units import ghosts, load_tree, seeds


def symbolic():
    def D(i, k):
        n = 3**i
        return binomial(3*n, k)/(3*n)-binomial(n, k)/n

    for k in range(1, 36):
        delta = D(4, k) - (D(2, k//3) if k % 3 == 0 else 0)
        require((delta + int(k == 27)).as_numer_denom()[0] % 3 == 0, k)

    def cut(f, weights, stop):
        return sum(int(c)*prod(x**n for x, n in zip(weights, ex))
                   for ex, c in Poly(f, *weights, modulus=3).terms()
                   if sum(i*w for i, w in zip(ex, weights.values())) < stop)

    A, F, L = symbols('A F L')
    for b in [1, -1]:
        H = b*A**2+F
        x, j = A+H, A**3+L-A*H*(A+H)
        y = H**3+x**5-x**7-x**4*j-x**2*j-b*j**2-b*x**6
        jet = A**4*(1-b*A)*F+F**3-A**2*(1+b*A)*L+A*F*L
        require(cut(y-jet, {A: 2, F: 4, L: 9}, 16) == 0, b)
    x, N = symbols('x N')
    for c, a in product([1, -1], repeat=2):
        P, Q = x**2+N, x**3+c*x**4
        F = P**3-Q**2-a*P**2*Q+(a-1)*P**4
        expected = N**3+(c-a)*x**7+a*N*x**5-a*N**2*x**3
        require(cut(F-expected, {x: 2, N: 4}, 16) == 0, c, a)
    print('scalar through 35, both signed expansions and four opening expansions passed')


def add(*terms):
    return [sum(col) % 3 for col in zip(*terms)]


def scale(n, v):
    return [n*i % 3 for i in v]


def cube(v):
    return [v[i//3] if i % 3 == 0 else 0 for i in range(len(v))]


def mul(x, y):
    # Keep this small independent calculation free of packing and division.
    z = [0]*len(x)
    for i, a in enumerate(x):
        if a:
            for j in range(len(z)-i):
                z[i+j] += a*y[j]
    return scale(1, z)


def compare(tree, exe, length):
    d = load_tree(tree, length+2)
    tests = []
    for p, s, digit in seeds(d, length):
        for a in '12':
            w = p+a
            u = p[:-2] if p[-2] != '0' and not p[:-2].endswith(('1', '2')) else None
            tests.append((w, s, digit, u))
    requests = []
    for w, s, digit, u in tests:
        requests.extend([(w, 24*s-1, 3), (w+'0'+digit*2+'0', 24*s-1, 1)])
        if u is not None:
            requests.append((u, 24*s-1, 1))
    rows = ghosts(exe, requests)
    for w, s, digit, u in tests:
        b = int(digit)
        A, H, C = [list(map(int, col)) for col in next(rows)]
        Y = list(map(int, next(rows)[0]))
        L = add(C, scale(-1, cube(A)))
        target = [0]*len(L)
        if u is not None:
            target = cube(cube(cube(list(map(int, next(rows)[0])))))
        require(L[:18*s] == target[:18*s], w, 'defect')
        A2 = mul(A, A)
        F = add(H, scale(-b, A2))
        lead = mul(mul(A2, A2), F)
        aux = mul(A2, L)
        jet = add(lead, scale(-b, mul(A, lead)), cube(F), scale(-1, aux),
                  scale(-b, mul(A, aux)), mul(A, mul(F, L)))
        require(Y == jet, w, 'short polynomial')
    print('all coefficients below 8m and defect below 6m passed', len(tests))


if __name__ == '__main__':
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('tree', type=Path)
    parser.add_argument('ghost', type=Path)
    parser.add_argument('--length', type=int, default=6, choices=range(2, 11))
    args = parser.parse_args()
    symbolic()
    compare(args.tree, args.ghost.resolve(), args.length)
