"""Independent of the pair recursion. Reuse the chapter's integer ghost reader."""
from pathlib import Path
from runpy import run_path

if not __debug__:
    raise RuntimeError("enable assertions")
arc = run_path(str(Path(__file__).resolve().parents[1] / 'arcs/check.py'))
read = arc['ghost_reader'](3697)
cuts = (404, 405, 406, 455, 456, 457, 458)


def row(w, m, n):
    a, b = read(w)
    x, beta = a[2*m], b[4*m]
    p = arc['power'](a[:n], 2, 3)
    e = [(beta*y-z) % 3 if i % 3 else 0 for i, (y, z) in enumerate(zip(b, p))]
    return x, beta, e


def adjoint(i, shift, scalar):
    return (i-shift, scalar) if i >= shift else (0, 0)


def path(w, ab, cd):
    x, beta, e = row(w, 81, 458)
    y, z, g = row(w+ab, 243, 1268)
    v, s, h = row(w+ab+cd, 729, 3698)
    a, b, c, d = map(int, ab+cd)
    assert x == y == v != 0 and z == (beta-a) % 3 and s == (z-c) % 3
    l, u = a*x*(1+b*z) % 3, c*x*(1+d*s) % 3
    for n in cuts:
        for i in range(n+810):
            if i % 3:
                j, r = adjoint(i, 810, l)
                assert g[i] == r*e[j] % 3
        for i in range(n+3240):
            if i % 3:
                j, r = adjoint(i, 2430, u)
                k, t = adjoint(j, 810, l)
                p, f = adjoint(i, 3240, l*u % 3)
                assert (k, r*t % 3) == (p, f)
                assert h[i] == r*g[j] % 3 == f*e[p] % 3
    first = [next(((i, a) for i, a in enumerate(poly) if a), None)
             for poly in (e, g, h)]
    print(w, ab, cd, 'multipliers', l, u, 'first', first)
    return first


def boundary(w):
    a, b = read(w)
    p = a[:488] + [0]*972
    square = arc['power'](p, 2, 3)
    y = [(v-u) % 3 for v, u in zip(b[:650]+[0]*810, square)]
    def powers(poly, exponents):
        return [sum(ts) % 3 for ts in zip(*(arc['power'](poly, i, 3) for i in exponents))]
    a0 = [(v-u) % 3 for v, u in zip(powers(p, (3, 4, 5)), powers(y, (2,)))]
    b0 = powers(y, (3, 4))
    aa, bb = read(w+'11')
    assert aa[:974] == a0[:974]
    diff = [(v-u) % 3 for v, u in zip(bb, b0)]
    assert diff == [0]*1458+[1, 0]
    assert not any(diff[i] for i in range(1460) if i % 3)
    print(w, 'A through 973 exact, B correction at 1458,1459', diff[-2:])


print('exclusive source cuts', cuts)
assert path('111212211', '22', '11') == [(404, 2), (1214, 1), (3644, 1)]
assert path('111212211', '21', '11')[1:] == [None, None]
for word in ('211112122', '0211112122'):
    boundary(word)
    for last in ('21', '22'):
        path(word, '11', last)
