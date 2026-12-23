"""Recover the child matching exponent from a Robert transcript, without a height."""

import json
import sys
from pathlib import Path

odd = sys.argv[-1:] == ["--odd"]
if odd:
    sys.argv.pop()
if not __debug__ or len(sys.argv) != 4 or sys.argv[2] not in ("1", "2", "3", "4"):
    raise SystemExit(
        "usage: python3 recover.py /path/to/gp 1|2|3|4 child-output [--odd]"
    )
child = Path(sys.argv.pop())
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "triplication"))
import parent as P
from parent import B, L, n, N, e, f


def check_transition(x):
    # Restrict the norm on D_n to K_n and compare with the previous
    # independently measured class. The lower cutoff is in the lower variable.
    old = json.loads(
        (
            Path(__file__).resolve().parents[1] / "hilbert" / f"norm{n - 1}.json"
        ).read_text()
    )
    old_limit = 3 * (e // 9) // 2
    low = P.P([1])
    for k, v in old.items():
        low = low.mul_low(P.P([1] + [0] * (int(k) - 1) + [1]) ** v, old_limit)
    z = B.cut(-L.tr(L.s))
    target = B.compose(low, z).a
    sigma = B.cut(L.add(L.s, -times3(L.s, n)))

    def norm(v):
        y = B.compose(v, sigma).a
        return v * y % f * B.compose(y, sigma).a % f

    actual = norm(x)
    gap = actual * target.pow_mod(2, f) % f
    assert B.root(gap, 2)[2] == 0
    # A top-row perturbation upstairs is killed by the norm.
    assert B.root(norm(m), 2)[2] == 0
    # The pivot added downstairs survives restriction.
    mark = B.compose(P.P([1] + [0] * (old_limit - 2) + [1]), z).a
    assert B.root(gap * mark % f, 2)[1] == star
    print("norm transition", n, "to", n - 1, "verified with pivot controls")


def times3(z, k):
    for _ in range(k):
        z = L.tr(z)
    return z


# Recover the lower digits without a proposed exponent, then the last by descent.
m = P.child_miller()
if odd:
    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "robertnorm"))
    from orbit import odd_series, orbit, data

    p, q = orbit(data(sys.argv[1])[0])
    h = B.cut(odd_series(L, p, q))
    assert not h.b
    images = {key: B.cut(z) for key, z in B.maps()}
    u = B.project(h.a, images).pow_mod(pow(2, -1, 3 * N), f)
else:
    u = P.parent_unit()
L.n = n + 1
star = 3 * e // 2 - 1
_, depth, pivot = B.root(m, 2)
assert (depth, pivot) == (star, pow(-1, n + 1, 3))
j = 0
digits = []
for k in range(1, n + 1):
    residue = B.digit(u * m.pow_mod(j, f) % f, k)
    d = -residue * pivot % 3
    j += 3 ** (k - 1) * d
    digits.append(d)
root = P.extract(u * m.pow_mod(j, f) % f)
row = P.rows(root)
observed = {
    int(k): v for k, v in json.loads(child.read_text().splitlines()[-1]).items()
}
assert all(0 < k <= star and k % 3 and v in (1, 2) for k, v in observed.items())
top = observed.pop(star, 0)
base = row.pop(star, 0)
assert row == observed
trials = [(j + N * h, (base + h * pivot) % 3) for h in range(3)]
d = (top - base) * pivot % 3
assert [a for a, v in trials if v == top] == [j + N * d]
j += N * d
print("modulus", 3 * N, "digits", digits + [d], "pivot", pivot, "observed top", top)
print("candidates", trials)
if odd:
    print("unsmoothed exponent", j)
    j = 20 * j % (3 * N)
print(
    "unique exponent", j, "normalized square", pow(j * pow(1360, -1, 3 * N), 2, 3 * N)
)
print("matching rows", e, "nonzero", len(row) + int(top != 0))
if n > 1 and not odd:
    check_transition(root * m.pow_mod(d, f) % f)
