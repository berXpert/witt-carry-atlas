"""Direct integer ghosts and ordinary mod-three polynomials."""
from pathlib import Path
from runpy import run_path

if not __debug__:
    raise RuntimeError("enable assertions")
read = run_path(str(Path(__file__).resolve().parents[2]/'arcs/check.py'))['ghost_reader'](143)


def mul(a, b):
    out = [0]*144
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b[:144-i]):
                out[i+j] = (out[i+j]+x*y) % 3
    return out


def power(a, n):
    v = [1]+[0]*143
    for _ in range(n):
        v = mul(v, a)
    return v


def add(*rows):
    return [sum(col) % 3 for col in zip(*rows)]


def neg(v):
    return [-x % 3 for x in v]


def sparse(v, m=0):
    return [(i, x) for i, x in enumerate(v) if x and (not m or i % m)]


def graph(w):
    a, b = read(w)
    x, s = a[18], b[36]
    assert (x, s) == (2, 1)
    g = add(a, b)
    e = add(b, neg(mul(a, a)))
    h = add(power(g, 7), mul(power(g, 5), e), power(e, 3))
    return e[:54], h


def subst(a, f):
    v = [0]*144
    for i, x in sparse(a):
        term = power(f, i)
        v = [(y+x*z) % 3 for y, z in zip(v, term)]
    return v[:len(a)]


def compare(a, b, m):
    return sparse(add(a, neg(b)), m)


e, h = graph('12112')
u, v = graph('12212')
f = [0, 1, 2, 0, 1, 0, 0, 2, 1]+[0]*135
for w, a, b, depth, first in [('12112', e, h, 126, 1), ('12212', u, v, 132, 0)]:
    assert sparse(b)[0] == (depth, 1)
    assert sparse(b, 3)[0] == (136, 2)
    assert sparse(b, 9)[0] == (132, 1)
    assert sparse(b, 27)[0] == (depth, 1)
    assert sparse(a, 3)[0] == (46, 2)
    r = add(b, [0]*90+neg(a))
    assert not sparse(r[:140], 3) and r[140] == first
    print(w, 'H', sparse(b), 'projected E', sparse(a, 3), 'projected residual', sparse(r, 3))

assert not compare(subst(h, f), v, 3)
assert compare(subst(h, f), v, 9) == [(141, 2)]
f[6] = 2
assert not compare(subst(h, f), v, 9)
assert compare(subst(h, f), v, 27)[0] == (126, 1)
assert compare(subst(e, f), u, 3) == [(50, 2), (52, 2)]
print('Q2 alignment', sparse(f), 'E defect', compare(subst(e, f), u, 3))

# Solve the projected E alignment through 53, with free trits set to zero.
g = [0, 1]+[0]*142
for j in range(47, 54):
    if j % 3:
        g[j-45] = ((u[j]-subst(e, g)[j])*2) % 3
assert not compare(subst(e, g), u, 3)
assert compare(subst(h, g), v, 3)[0] == (140, 1)
print('E alignment', sparse(g), 'H defect', compare(subst(h, g), v, 3))

# At the two minimal joint cuts only four unit coefficients past
# the linear term can affect the retained slots. Exhaust both signs.
from itertools import product
from math import comb


def small(a, eps, tail):
    out = [0]*len(a)
    for i, x in sparse(a, 3):
        # Powers of f/t relative to its constant term.
        p = [1,0,0,0,0]
        for k in range(5):
            for d in range(min(5, len(a)-i)):
                out[i+d] += x*comb(i,k)*eps**(i-k)*p[d]
            p = [sum(p[d-l]*tail[l-1] for l in range(1,d+1)) % 3 for d in range(5)]
    return sparse([x % 3 for x in out], 3)


for eps in (1,-1):
    for tail in product(range(3), repeat=4):
        assert (small(e[:51], eps, tail), small(h[:141], eps, tail)) != (
            sparse(u[:51],3), sparse(v[:141],3))
print('162 substitutions excluded at cuts 51,141')
