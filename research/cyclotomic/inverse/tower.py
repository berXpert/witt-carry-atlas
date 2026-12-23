"""Check the norm-compatible division by gamma - 1 in lower fields."""

import json
import sys
from pathlib import Path

if not __debug__ or len(sys.argv) != 4 or sys.argv[2] not in ("1", "2", "3"):
    raise SystemExit("usage: python3 tower.py /path/to/gp 1|2|3 row-directory")
folder = Path(sys.argv.pop())
from inverse import B, L, P, source, kernel, compose, cut


def unit(index):
    rows = json.loads((folder / f"norm{index}.json").read_text())
    out = P([1])
    for m, digit in rows.items():
        j = int(m)
        assert j % 3 and 0 < j < 12 * 9**index and digit in (1, 2)
        t = P([1] + [0] * (j - 1) + [1])
        # In a lower field discard only terms beyond its own cube cutoff.
        # Reduction by the upper polynomial before substitution is invalid.
        if index < L.n:
            out = out.mul_low(t**digit, 12 * 9**index)
        else:
            out = out * t.pow_mod(digit, B.f) % B.f
    return out


def cube(x):
    _, v, _ = B.root(x, 2)
    assert v > 3 * L.e // 2


def same(x, y):
    cube(x * y.pow_mod(2, B.f) % B.f)


def act(x, z):
    assert not z.b
    return compose(x, z).a


def triple(x, z):
    first = act(x, z)
    return x * first % B.f * act(first, z) % B.f


h, images = source()
f = B.f
B.Qinv = (-B.third(f.truncate(L.e)) * pow(int(f[L.e]), -1, L.mod)).inverse_series_trunc(
    L.e
)
w = kernel(h, images)
u = unit(L.n)
g = images["gamma0"]
same(act(u, g), u * w % f)
top = 3 * L.e // 2 - 1
extra = P([1] + [0] * (top - 1) + [1])
assert B.root(extra, 2)[1] == top
same(act(extra, g), extra)
if L.n == 1:
    cube(triple(w, g))
    print("W0 is a cube in K1")
else:
    low = unit(L.n - 1)
    target = act(low, cut(-L.tr(L.s)))
    actual = triple(u, images["gamma" + str(L.n - 1)])
    same(actual, target)
    cube(triple(extra, images["gamma" + str(L.n - 1)]))
    # A single added low pivot changes the lower class after embedding.
    changed = act(P([1] + [0] * (3 * (L.e // 9) // 2 - 2) + [1]), cut(-L.tr(L.s)))
    assert B.root(changed, 2)[1] == top
    print("norm transition", L.n, "to", L.n - 1, "passed")
print("n", L.n, "gamma difference and invariant pivot passed")
