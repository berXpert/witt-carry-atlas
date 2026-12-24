"""Tie the two replay tables together and expand the centered series back in T."""

from ast import literal_eval
from csv import reader
from math import comb
from pathlib import Path

base = Path(__file__).resolve().parent
if not __debug__:
    raise SystemExit("assertions required")
trits = (6, 6, 6, 4, 3, 2, 2)
with (base.parent / "atlas/atlas.csv").open() as handle:
    rows = reader(handle)
    next(rows)
    atlas = {int(d): list(map(int, row)) for d, *row in rows}


def det(x, y):
    return x[0]*y[1] - x[1]*y[0]


def check(row):
    d, k, H, R, raw, D, C, V, Q = row
    A = raw[0]
    assert len(raw) == len(D) == 7 and len(C) == len(V) == len(Q) == 4
    assert (2*(H[0]-H[1])-1) % 729 == 0
    assert [a % 27 for a in A] == atlas[d][-2:]
    assert A == C[0] == [k*r % 729 for r in R]
    assert D[0] == V[0] == Q[0] == 0 and (4*D[1] - R[1]*A[0]) % 729 == 0
    for i, digits in enumerate(trits):
        m = 3**digits
        assert det(raw[i], R) % m == D[i]
        if i % 2 == 0:
            assert det(C[i//2], R) % m == V[i//2]
            assert det(C[i//2], A) % m == Q[i//2]
    for side in range(2):
        first = next(j for j in range(7) if raw[j][side] % 3)
        assert (first+2, raw[first][side] % 3) == (atlas[d][side], atlas[d][2+side])
        # A nonnegative lift of H/2, with more than enough slack at degree >=5.
        h = H[side]*pow(2, -1, 729) % 729 + 729
        for i, digits in enumerate(trits):
            value = sum(C[j][side]*comb(h-1-j, i-2*j) for j in range(i//2+1))
            assert value % 3**digits == raw[i][side]
    return Q


lines = (base / "replay.txt").read_text().splitlines()
cases = [literal_eval(row) for row in lines if row.startswith("[")]
assert [row[0] for row in cases] == [299, 154, 257, 323, 674, 866, 34, 793]
values = {row[0]: check(row) for row in cases}
profiles = [row for row in lines if row.startswith("exact ")]
assert len(profiles) == 3
for t, line in enumerate(profiles):
    prefix, pair = line.split(" mod ")
    d = int(prefix.split()[1])
    assert d == (299, 154, 257)[t]
    cuts, q = map(literal_eval, pair.split(" = "))
    assert cuts == [27 if t == 2 else 9, 9, 3]
    assert q == [x % m for x, m in zip(values[d][1:], cuts)]
    # G(3z)/3^t up to degree t with G = Q/W^2.
    assert all(q[i] % 3**(t-i) == 0 for i in range(t+1))
    polynomial = [q[i] // 3**(t-i) % 3 for i in range(t+1)]
    assert polynomial == [[1], [1, 1], [2, 2, 1]][t]
    roots = [z for z in range(3) if sum(a*z**j for j, a in enumerate(polynomial)) % 3 == 0]
    assert roots == [[], [2], []][t]
    print(d, "residual polynomial coefficients", polynomial, "roots in F3", roots)
print("Eight analytic and arithmetic rows agree with the atlas and reflection expansion.")


# Represent u+v*zeta by (u,v) with zeta^2 = -1-zeta.
def mul(a, b):
    u, v = a
    s, t = b
    return (u*s-v*t, u*t+v*s-v*t)


def norm_valuation(a):
    u, v = a
    n = u*u-u*v+v*v
    assert n
    count = 0
    while n % 3 == 0:
        n //= 3
        count += 1
    return count


contacts = (base / "contact.txt").read_text().splitlines()
assert len(contacts) == 9
for n, line in enumerate(contacts, 2):
    assert line.startswith(f"[{n}, [")
    s = literal_eval(line.split("],", 1)[0].split(", ", 1)[1] + "]")
    sign = (-1)**(n//2+1)
    numerator = (sign*(s[0]-s[2]), sign*(s[1]-s[2]))
    # At odd n differentiate the numerator, at even n cancel Phi_3 by its derivative.
    if n % 2 == 0:
        numerator = mul(numerator, (1, 2))  # (1+2*zeta)^2=-3
        numerator = tuple(-a for a in numerator)
    b = 3**(n//2)
    assert all(a % b == 0 for a in numerator)
    raw = tuple(a//b for a in numerator)
    v = norm_valuation(raw)
    printed = str(v//2) if v % 2 == 0 else f"{v}/2"
    sign_char = "+" if raw[0] >= 0 else "-"
    assert line == f"[{n}, {s}, {raw[1]}*x {sign_char} {abs(raw[0])}, {printed}]"
    if n >= 9:
        scale, rem = divmod(sign*sum(s), 3**n)
        assert rem == 0 and scale == (1032 if n == 9 else 1924)
        correction = (-b*scale, b*scale)
        if n == 9:
            correction = mul(correction, (1, 2))
        corrected = tuple(x-y for x, y in zip(raw, correction))
        assert corrected == ((195858, 11178) if n == 9 else (2723544, 1338444))
        assert norm_valuation(corrected) == n+2
print("Cubic-character derivatives and linear corrections verified on supplied sums.")
