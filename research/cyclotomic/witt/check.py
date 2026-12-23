"""Recover the local derivative by triangular Witt coordinates, then compare."""

import json
import subprocess
import sys
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path

base = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(base / "local"))
import local as L

if not __debug__ or len(sys.argv) != 3 or sys.argv[2] not in ("1", "2", "3"):
    raise SystemExit("usage: python3 check.py /path/to/gp 1|2|3 (assertions required)")
L.configure(int(sys.argv[2]))

e, n, N = L.e, L.n, L.N
top = 3 * e // 2 - 1
cutoff = n * e + e // 2


def balanced(x):
    return (x + 1) % 3 - 1


def digits(x, size=n):
    out = []
    for _ in range(size):
        digit = balanced(x)
        x = (x - digit) // 3
        out.append(digit)
    return out


def address(j):
    """Recover primitive depth, digit and accumulated leading sign."""
    k, sign = 0, 1
    while j > top or j % 3 == 0:
        j = j - e if j > top else j // 3
        if 2 * j == e:
            sign *= -1
        k += 1
    return j, k, sign


def coordinates(value):
    """Factor value through cutoff, keeping only digits 0,...,n-1."""
    assert not value.b % L.f
    left, right = value.a % L.f, L.P([1])
    assert int(left[0]) % 3 == 1
    rows = {}
    previous = 0
    while True:
        j, residue = L.leading(left - right)
        assert j > previous
        if j > cutoff:
            return {m: x % N for m, x in rows.items() if x % N}
        previous = j
        m, k, sign = address(j)
        d = balanced(sign * residue)
        factor = L.P([1] + [0] * (m - 1) + [1]).pow_mod(3**k, L.f)
        if d == 1:
            right = right * factor % L.f
        else:
            assert d == -1
            left = left * factor % L.f
        if k < n:
            rows[m] = rows.get(m, 0) + d * 3**k


def last_digit(x, y, b):
    """Coefficient of x+b*y at index n-1, via balanced Witt carries."""
    carry = 0
    for k, (a, d) in enumerate(zip(digits(x), digits(y))):
        total = carry + a + b * d
        result = balanced(total)
        if k < n - 1:
            assert result == 0
        carry = (total - result) // 3
    assert (x + b * y - result * (N // 3)) % N == 0
    return result


def transfer(m):
    """Coefficient from level n-1 to the top row of this level."""
    terms = sum(
        (-1) ** (j + 1)
        for j in range(1, 2 * n - 2)
        if (4 * 3**j - 1) % m == 0
    )
    return balanced(m * (terms - int((4 * 3 ** (2 * n - 1) - 1) % m == 0)))


def test_embedding():
    if n == 1:
        t = L.s.a
        a = L.miller().a % L.f
        b = L.P([1])
        for k, d, j, r in [(18, -1, 99, 2), (33, -1, 105, 1), (35, 1, 107, 2)]:
            b = b * (1 + d * t**k).pow_mod(3, L.f) % L.f
            assert L.leading(a - b) == (j, r)
        return
    m = 3 * (e // 9) // 2 - 1
    t = L.s.a
    one = L.P([1])
    low = (-L.tr(L.s).a) % L.f
    left = one + low.pow_mod(m, L.f)
    right = (one + t.pow_mod(3 * m, L.f)).pow_mod(3, L.f)
    assert L.leading(left - right) == (e + 3 * m, 2)
    right = right * (one - t.pow_mod(e // 3 + m, L.f)).pow_mod(3, L.f) % L.f
    assert L.leading(left - right) == (top, 1)
    print("two removals", e + 3 * m, top)
    # Evaluate the first quotient by field arithmetic, modulo t^(3e/2).
    # Since the numerator difference is in (3), divide it by 3 and use
    # the geometric inverse of 1+t^(9k) modulo (3,t^(e/2)).
    power = one
    support = {}
    for k in range(1, m + 1):
        power = power * low % L.f
        if k % 3 == 0:
            continue
        first = (one + t.pow_mod(3 * k, L.f)).pow_mod(3, L.f)
        diff = one + power - first
        total = 0
        for r in range(2 * n + 2):
            depth = e // 2 - 3**r
            for i in range(depth // (9 * k) + 1):
                coefficient = int(diff[depth - 9 * k * i])
                assert coefficient % 3 == 0
                total += (-1) ** (r + i) * (coefficient // 3)
        predicted = transfer(k)
        assert balanced(total) == predicted
        if predicted:
            support[k] = predicted
        if k == m or (n == 2 and (predicted or k in (1, 2, 4, 8))):
            rows = coordinates(L.R((one + power).pow_mod(N // 3, L.f)))
            assert rows.get(top, 0) == (N // 3 * predicted) % N
    print("transfer rows", e // 9, "nonzero", support)


def target():
    sys.path.insert(0, str(base))
    from divided.point import compute

    data = {}
    with redirect_stdout(StringIO()):
        p, _, _ = compute(10, data)
    (a, b, c), lam, v = data["H"], data["lambda"], data["eq"]
    q = a * v * v - 2 * b * p * v + c * p * p
    return 1360 * 8 * q * pow(lam * p, -1, N) % N


L.f = L.field()
print("N", N, "e", e, "top", top, "cutoff", cutoff)
test_embedding()
M = coordinates(L.miller())
print("M rows", len(M), "M top", digits(M[top]))
assert {m: balanced(x) for m, x in M.items() if x % 3} == {top: (-1) ** n}
F, psi = map(
    json.loads,
    subprocess.check_output(
        [sys.argv[1], "-fq", base / "local" / "torsion.gp"]
    ).splitlines(),
)
v = L.proj(L.series(F, psi))
U = coordinates(v * L.R(v.a, -v.b))
x, y = U[top], M[top]
j = -x * pow(y, -1, N) % N
print("U rows", len(U), "U top", digits(x), "j", j)
assert all((U.get(m, 0) + j * M.get(m, 0)) % N == 0 for m in U.keys() | M.keys())
b = target()
print("unsigned choice", b)
if (x + b * y) % 3:
    b = -b % N
errors = [last_digit(x, y, b + delta * (N // 3)) for delta in (-1, 0, 1)]
print("signed target", b, "last digits (-1,0,+1)", errors)
assert errors == [-balanced(y), 0, balanced(y)]
