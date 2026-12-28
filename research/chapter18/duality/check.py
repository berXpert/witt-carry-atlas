"""Basis tests over F3. Matrices are lists of columns."""
from itertools import product

if not __debug__:
    raise RuntimeError("enable assertions")


def mul(a, b):
    return [sum(a[j]*b[i-j] for j in range(i+1)) % 3 for i in range(len(a))]


def matrices(u):
    # f=t*u, use the full lift even when the last trit is beyond the jet.
    n = len(u)
    inv = [u[0]]
    for i in range(1, n):
        inv.append(-u[0]*sum(u[i-j]*a for j, a in enumerate(inv)) % 3)
    jac = [(i+1)*a % 3 for i, a in enumerate(u)]
    p = [1]+[0]*(n-1)
    s, polar = [], []
    for i in range(n):
        s.append([0]*i+p[:n-i])
        p = mul(p, u)
        jac = mul(jac, inv)
        polar.append(jac[i::-1]+[0]*(n-i-1))
    return s, polar


def dot(a, b):
    return sum(x*y for x, y in zip(a, b)) % 3


def residue(n, u):
    s, p = matrices(u)
    q = (n+2)//3
    small, dual = matrices(u[:q])
    for i, a in enumerate(p):
        for j, b in enumerate(s):
            assert dot(a, b) == (i == j)
        assert a[::3] == (dual[i//3] if i % 3 == 0 else [0]*q)
        if i < n-1:
            assert a[-1] == 0
    if n > 1:
        low, pol = matrices(u[:-1])
        assert low == [a[:-1] for a in s[:-1]]
        assert pol == [a[:-1] for a in p[:-1]]
    for i, col in enumerate(small):
        assert s[3*i] == [col[j//3] if j % 3 == 0 else 0 for j in range(n)]


def residual(n, u):
    s, p = matrices(u)
    for sign in (1, 2):
        for i in range(n):
            r = [(sign*(i == j)-(3*i == j)) % 3 for j in range(n)]
            assert r[i] == (sign-(i == 0)) % 3
            assert not any(r[:i])
            for j in range(n):
                star = [(sign*(k == j)-(3*k == j)) % 3 for k in range(n)]
                assert r[j] == star[i]
                # Offset substitution on both sides and actual shifted powers.
                assert (sign*s[i][j]-(s[i][j//3] if j % 3 == 0 else 0)) % 3 == dot(r, [c[j] for c in s])
                assert dot([u[0]*x for x in s[i]], [u[0]*x for x in p[j]]) == (i == j)
    for d in (405, 1215):
        v = [1]+[0]*(n-1)
        for _ in range(d):
            v = mul(v, u)
        assert v == [u[0]]+[0]*(n-1)


def carry(n, u):
    # At M=9 the coefficient defect on t^i is t^i u^i (u^90-1)
    # after stripping t^90. Test all noncube coefficients.
    v = [1]+[0]*(n-1)
    for _ in range(90):
        v = mul(v, u)
    v[0] -= 1
    for i in range(n):
        if i % 3:
            first = next((i+j for j, c in enumerate(v[:n-i]) if (i+j) % 3 and c), n)
            assert first == min(i+9, n)
        v = mul(v, u)


for n in range(1, 11):
    for e, tail in product((1, 2), product(range(3), repeat=min(3, n-1))):
        residue(n, [e, *tail]+[0]*max(0, n-4))
for e in (1, 2):
    for n in range(1, 28):
        residual(n, ([e, 1, 2]*9)[:n])
    for n in (10, 11, 12, 13, 47, 48, 49, 50):
        carry(n, [e, 1]+[0]*(n-2))
s, p = matrices([1, 1, 0])
assert s[1][2] == 1 and p[2][1] == 2
print('residue, Cartier, cut N=1..10 OK')
print('offset residual q=1..27 and carry M=9 both signs OK')
