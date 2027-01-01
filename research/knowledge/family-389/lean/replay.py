#!/usr/bin/env python3
"""Dependency-free exact finite-field/jet controls for Family 389 scout.

All matrices are over F_3. Cubing is constructed via actual polynomial
reduction in each listed field, never by assuming a normal basis or the
Jordan formula being tested.
"""
from itertools import product

MODULI = {
    1: (0, 1),
    2: (1, 0, 1),
    3: (1, 2, 0, 1),
    4: (2, 1, 0, 0, 1),
    6: (2, 1, 0, 0, 0, 0, 1),
    9: (1, 0, 1, 2, 0, 0, 0, 0, 0, 1),
}
PRECISIONS = (1, 2, 4, 10)


def rem(a, b):
    """Remainder of low-first a modulo monic b, with fixed output width."""
    a = list(a) + [0] * max(0, len(b) - 1 - len(a))
    for k in range(len(a) - 1, len(b) - 2, -1):
        c = a[k]
        for i, bi in enumerate(b):
            j = k - len(b) + 1 + i
            a[j] = (a[j] - c * bi) % 3
    return a[:len(b) - 1]


def check_irreducible(b):
    """Small exact control: any proper factor has degree <= half deg b."""
    m = len(b) - 1
    assert b[-1] == 1 and m > 0
    for d in range(1, m // 2 + 1):
        for c in product(range(3), repeat=d):
            assert any(rem(b, c + (1,))), (b, c)


def frobenius_matrix(m, N):
    """Columns of the cube map on coefficients x^j t^i, 0<=j<m."""
    n = m * N
    M = [[0] * n for _ in range(n)]
    for i in range(N):
        if 3 * i >= N:
            continue
        for j in range(m):
            b = rem([0] * (3*j) + [1], MODULI[m])
            for k, bk in enumerate(b):
                M[3*i*m+k][i*m+j] = bk
    return M


def mul(A, B):
    n = len(A)
    C = [[0] * n for _ in range(n)]
    for i, row in enumerate(A):
        for j, a in enumerate(row):
            if a:
                for k, b in enumerate(B[j]):
                    if b:
                        C[i][k] = (C[i][k] + a*b) % 3
    return C


def rank(A):
    A = [row[:] for row in A]
    n = len(A)
    r = 0
    for j in range(n):
        p = next((i for i in range(r, n) if A[i][j]), None)
        if p is None:
            continue
        A[r], A[p] = A[p], A[r]
        inv = A[r][j]  # 1^-1=1 and 2^-1=2 in F_3
        A[r] = [(inv*x) % 3 for x in A[r]]
        for i in range(r+1, n):
            c = A[i][j]
            if c:
                A[i] = [(x-c*y) % 3 for x, y in zip(A[i], A[r])]
        r += 1
        if r == n:
            break
    return r


def residual(F, u):
    return [[((u if i == j else 0)-v) % 3
             for j, v in enumerate(row)] for i, row in enumerate(F)]


def primary_size(m):
    a = 1
    while m % 3 == 0:
        m //= 3
        a *= 3
    return a


def main():
    checks = 0
    for m, p in MODULI.items():
        check_irreducible(p)
        print(f"F_{{3^{m}}} modulus low-first: {p}")
        base = {}
        for N in PRECISIONS:
            F = frobenius_matrix(m, N)
            d = m*N
            for u in (1, 2):  # u=-1 represented by 2
                R = residual(F, u)
                power = R
                runs = []
                for r in range(1, 11):
                    actual = d-rank(power)
                    expected = min(r, primary_size(m)) if pow(u,m,3)==1 else 0
                    assert actual == expected, (m,N,u,r,actual,expected)
                    checks += 1
                    runs.append(actual)
                    power = mul(power, R)
                if N == 1:
                    base[u] = runs
            power = F
            for r in range(1, 5):
                actual = rank(power)
                expected = m*(1 + (N-1)//3**r)
                assert actual == expected, (m,N,r,actual,expected)
                checks += 1
                power = mul(power, F)
        print(f"  nullity (I-F)^r:  {base[1]}")
        print(f"  nullity (-I-F)^r: {base[2]}")
    assert checks == 576
    # Separate explicit control: tensor-extending F=id on F_3 constants is
    # still id. Genuine cubing on F_9 is diag(1,-1) in basis {1,i}.
    assert frobenius_matrix(1,1) == [[1]]
    assert frobenius_matrix(2,1) == [[1,0],[0,2]]
    assert frobenius_matrix(2,1) != [[1,0],[0,1]]
    print("PASS: 576 rank/nullity controls; irreducibility and scalar-extension negative controls pass.")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O: assertions are the certificate.")
    main()
