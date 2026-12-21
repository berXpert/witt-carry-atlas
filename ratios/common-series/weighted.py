"""Finite polynomial checks for the common series, Python 3.10+."""
from math import comb
from functools import lru_cache
N = 38
L = 8
W = (1, 5, 7, 12, 18, 27)
# Store six exponents in base 64. Bits from position 36 encode weight.
# Every retained exponent is <=38. A discarded product cannot re-enter.
f = 1 << 36
M = 3 ** (L + 1)

def add(a, b, c=1, m=M):
    z = a.copy()
    for k, v in b.items():
        r = (z.get(k, 0) + c * v) % m
        if r:
            z[k] = r
        else:
            z.pop(k, None)
    return z

def mul(a, b, m=M):
    z = {}
    for i, x in a.items():
        for j, y in b.items():
            if i + j < (N + 1) * f:
                z[i + j] = z.get(i + j, 0) + x * y
    return {k: v % m for k, v in z.items() if v % m}

def power(a, n):
    if n == 1:
        return a
    h = power(a, n // 2)
    t = mul(h, h)
    return t if n % 2 == 0 else mul(t, a)

def vec(i):
    return {W[i] * f + 64 ** i: 1}
x, d, u, v, g, h = [vec(i) for i in range(len(W))]
row = [x, add(add(power(x, 3), power(x, 4), -1), d), add(power(x, 6), u), add(power(x, 9), v), g, h]

def scaledghost(i):
    """3^L times the ith normalized ghost of the initial difference row."""
    z = {}
    for j, y in enumerate(row[:i + 1]):
        if (1, 3, 6, 9, 18, 27)[j] * 3 ** (i - j) <= N:
            z = add(z, power(y, 3 ** (i - j)), 3 ** (L - i + j))
    return z

def D(i, b, t):
    """3^L times the scalar difference. The zero digit uses pure powers."""
    z = {}
    m = 3 ** i
    y = t
    for r in range(1, N + 1):
        if not y:
            break
        if b == 0:
            c = 3 ** (L - i - 1) * ((r == 3 * m) - 3 * (r == m))
        else:
            c = 3 ** (L - i - 1) * (comb(3 * m, r) - 3 * comb(m, r)) * b ** (r + 1)
        if c % M:
            z = add(z, y, c)
        y = mul(y, t)
    return z

@lru_cache(None)
def A(s):
    if not s:
        return x
    z = scaledghost(len(s))
    for i, b in enumerate(s):
        z = add(z, D(len(s) - 1 - i, int(b) if b != '2' else -1, A(s[:i])), -1)
    assert all((v % 3 ** L == 0 for v in z.values())), s
    return {k: v // 3 ** L for k, v in z.items()}

def below(t, limit):
    return {k: v for k, v in t.items() if k // f < limit}

def diff(t, u):
    return add(t, u, -1, 3)

def low_row(s):
    """Recover genuine coordinates by triangular ghost division."""
    out = []
    for i in range(4):
        z = scaledghost(len(s) + i)
        for j, b in enumerate(s):
            z = add(z, D(len(s) + i - 1 - j, -1 if b == '2' else int(b), A(s[:j])), -1)
        for j, w in enumerate(out):
            z = add(z, power(w, 3 ** (i - j)), -3 ** (L - i + j))
        assert all((v % 3 ** L == 0 for v in z.values()))
        out.append({k: v // 3 ** L for k, v in z.items()})
    return out

def scalar_windows():
    from fractions import Fraction
    windows = [(6,{4:-1,5:-1}),(10,{6:1}),(18,{12:-1,15:-1}),
               (27,{18:1}),(45,{36:-1}),(81,{54:1}),(135,{108:-1})]
    for i,(cut,expected) in enumerate(windows,1):
        q = 3**i
        for j in range(1,cut):
            c = Fraction(comb(3*q,j)-3*comb(q,j),3*q)-expected.get(j,0)
            assert c.numerator % 3 == 0 and c.denominator % 3 != 0
    print('Seven scalar windows passed')

def check():
    scalar_windows()
    if not __debug__:
        raise RuntimeError('Use assertions')
    X, J, C, D3 = low_row('10')
    assert X == A('10')
    assert not below(diff(add(X, power(x, 2), 1, 3), power(x, 3)), 4)
    assert not below(add(X, power(x, 2), 1, 3), 3)
    assert not below(add(diff(J, power(X, 3)), power(X, 4), 1, 3), 10)
    assert not below(diff(C, power(X, 6)), 14)
    assert not below(diff(D3, power(X, 9)), 24)
    assert not below(diff(A('11'), power(x, 6)), 7)
    assert not below(add(A('12'), power(x, 4), 1, 3), 5)
    assert not below(add(A('122'), power(x, 6), 1, 3), 9)
    assert not below(A('1222'), 17)
    assert not below(add(A('1101'), power(A('110'), 2), 1, 3), 18)
    assert not below(add(A('11010'), power(A('110'), 2), 1, 3), 18)
    H = A('10110')
    for s, p in [('1010110', 8), ('1012220', 10)]:
        z = diff(A(s), mul(power(X, p), H))
        assert not below(diff(z, power(X, p + 8)), 2 * (p + 8) + 1)
        # Keep the next two weights. The two residuals have opposite signs.
        signed_term = mul(power(X, p + 1), H)
        residual = add(diff(z, power(X, p + 8)), signed_term, 1 if p == 8 else -1, 3)
        if p == 10:
            residual = diff(residual, power(X, 19))  # X starts at -x^2
        assert not below(residual, 2 * (p + 9) + 1)
        print('Verified', s, 'residual through weight', 2 * (p + 9))
    print('Verified row stability and suffix comparisons')
if __name__ == '__main__':
    check()
