"""Independent integer ghost verification of the negative joint witness."""
from pathlib import Path
from runpy import run_path

if not __debug__:
    raise RuntimeError("enable assertions")

arc = run_path(str(Path(__file__).resolve().parents[2]/'arcs/check.py'))
read = arc['ghost_reader'](431)


def power(a, n):
    if n <= 7:
        return arc['power'](a, n, 3)
    # Frobenius expansion keeps intermediate exponents small.
    v = power(a, n//3)
    v = [v[i//3] if i%3 == 0 else 0 for i in range(len(a))]
    for _ in range(n%3):
        v = [sum(v[j]*a[i-j] for j in range(i+1)) % 3 for i in range(len(a))]
    return v


def add(*rows):
    return [sum(col) % 3 for col in zip(*rows)]


def graph(w):
    a, b = read(w)
    assert a[54] == b[108] == 2
    g = add(a, b, a, b)
    e = add(b, b, power(a, 2), power(a, 2))
    # Multiply g^5 by E via polarization: 2xy = (x+y)^2-x^2-y^2.
    p = power(g, 5)
    square = power(add(p, e), 2)
    h = add(power(g, 7), power(e, 3), power(p, 2), power(e, 2), square, square)
    return e[:162], h


def projected(a):
    return {i: x for i, x in enumerate(a) if i % 3 and x}


def subst(a, f):
    # Use f/t so exponents as large as 431 need only 20 output terms.
    out = [0]*len(a)
    for i, x in projected(a).items():
        for d, c in enumerate(power(f, i)):
            if i+d < len(a):
                out[i+d] = (out[i+d]+x*c) % 3
    return projected(out)


def residue(e, h):
    return projected(add(h, [0]*270+e))


e, h = graph('1221121')
u, v = graph('1221122')
assert [next(i for i, x in enumerate(a) if x) for a in (h,v)] == [396,378]
assert min(projected(e)) == min(projected(u)) == 142
assert min(projected(h)) == min(projected(v)) == 412
print('signed residuals', residue(e, h), residue(u, v))
assert residue(e,h) == {431:1} and residue(u,v) == {431:2}
f = [2]+[0]*19
for d in range(1,20):
    j = 142+d
    if j % 3:
        f[d] = next(c for c in range(3)
                    if subst(e, f[:d]+[c]+f[d+1:]).get(j,0) == u[j])
print('f/t low to high', ''.join(map(str, f)))
for a, b in ((e,u),(h,v)):
    assert subst(a, f) == projected(b)
    print('aligned through', len(a)-1, sorted(projected(b).items()))
