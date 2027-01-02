"""Exact checks for Chapter 20's proposed applications. Run with python3 -B."""
import csv
from itertools import combinations, product
from math import comb, gcd
from pathlib import Path
import sys

import numpy as np

CHAPTER = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(CHAPTER / "replay"))
from reach import advance  # the chapter's four fractional linear actions


def check_scalar_slopes():
    """Multiply two small matrices inside the represented slope ring."""
    n = 81

    def multiply(u, v):
        return np.convolve(u, v)[:n] % 3

    def divide(u, v):
        assert v[0] == 1
        out = u.copy()
        for j in range(n):
            out[j] = (out[j] - v[1:j + 1] @ out[:j][::-1]) % 3
        return out

    def compose(u, v):
        assert v[0] == 0
        out = np.zeros_like(u)
        for coefficient in u[::-1]:
            out = multiply(out, v)
            out[0] = coefficient
        return out

    def add(u, v):
        denominator = multiply(u, v)
        denominator[0] += 1
        return divide(u + v, denominator)

    # R_a is the odd part of (1+z)^a divided by its even part.
    odd = np.arange(n) % 2
    slopes = []
    for a in range(n):
        row = np.array([comb(a, j) % 3 for j in range(n)])
        slopes.append(divide(row * odd, row * (1 - odd)))
    decode = {s.tobytes(): i for i, s in enumerate(slopes)}
    assert len(decode) == n
    left = np.array([[5, 2], [35, 58]])
    right = np.array([[7, 62], [3, 8]])
    out = np.zeros_like(left)
    for i, j in product(range(2), repeat=2):
        terms = [compose(slopes[left[i, k]], slopes[right[k, j]]) for k in range(2)]
        out[i, j] = decode[add(*terms).tobytes()]
    assert np.array_equal(out, left @ right % n)
    print("slope product modulo 81", out.tolist())


def kernel(f):
    indices = np.arange(len(f))
    return f[np.outer(indices, indices) % len(f)]


def overlaps(f, g=None, ternary=False):
    """Return M_f M_g from representative dot products for N a power of 3."""
    square = g is None
    if square:
        g = f
    n = len(f)
    assert len(g) == n
    result = np.zeros((n, n), dtype=np.int64)
    cache = {}
    slots = 0
    for a, c in product(range(n), repeat=2):
        d = gcd(a, c, n)
        if ternary and d > 1:
            continue
        q = n // d
        left, right = a // d, c // d
        swap = left % 3 == 0 and q > 1
        if swap:
            left, right = right, left
        t = right * pow(left, -1, q) % q if q > 1 else 0
        if square and t % 3:
            t = min(t, pow(t, -1, q))
        key = (d, t, swap and not square)
        if key not in cache:
            u, v = (g, f) if swap else (f, g)
            x = d * np.arange(q)
            value = d * int(u[x] @ v[t * x % n])
            cache[key] = value % 3 if ternary else value
            slots += q
        result[a, c] = cache[key]
    return result, len(cache), slots


def check_overlaps(modular):
    f = modular[1]
    assert np.array_equal(kernel(f), modular)
    g = np.random.default_rng(35).integers(3, size=81)
    for other, totals in [(None, [(85, 5041), (55, 4455)]),
                          (g, [(161, 9841), (108, 8748)])]:
        direct = modular @ (modular if other is None else kernel(other))
        for ternary, expected in zip((False, True), totals):
            out, dots, slots = overlaps(f, other, ternary)
            assert (dots, slots) == expected
            assert np.array_equal(out, direct % 3 if ternary else direct)
            print("square" if other is None else "mixed", "F3" if ternary else "Z",
                  dots, "dots,", slots, "slots")
        if other is None:
            assert list(direct[35, [35, 58, 8, 62]]) == [40, 20, 24, 24]


def pascal(n):
    basis = np.array([[comb(a, j) % 3 for j in range(n)] for a in range(n)])
    inverse = basis * (-1) ** (np.add.outer(np.arange(n), np.arange(n)) % 2)
    assert np.array_equal(inverse @ basis % 3, np.eye(n, dtype=int))
    return basis, inverse


def terms(matrix):
    """Nonzero summands in the ungrouped square, before adding."""
    return int(np.count_nonzero(matrix, axis=0) @ np.count_nonzero(matrix, axis=1))


def check_basis(modular, ordinary):
    for n in [3, 9, 27, 81]:
        basis, inverse = pascal(n)
        block = np.arange(n) // 3
        below = block[:, None] > block[None, :]
        # Linearity in f makes these delta functions a complete test at this n.
        for f in np.eye(n, dtype=np.int64):
            assert not (inverse @ kernel(f) @ basis % 3)[below].any()
        print(n, "delta kernels preserve the blocks")
    for name, matrix, expected in [
        ("modular", modular, (3132, 1674, 0, 123984, 22376)),
        ("ordinary", ordinary, (3443, 4260, 2095, 152889, 224158)),
    ]:
        changed = inverse @ matrix @ basis % 3
        counts = (np.count_nonzero(matrix), np.count_nonzero(changed),
                  np.count_nonzero(changed[below]), terms(matrix), terms(changed))
        assert counts == expected
        assert np.array_equal(basis @ (changed @ changed % 3) @ inverse % 3,
                              matrix @ matrix % 3)
        print(name, counts)


def check_powers(matrix):
    power = np.eye(len(matrix), dtype=np.int64)
    first = {}
    while power.tobytes() not in first:
        assert len(first) < 68
        first[power.tobytes()] = len(first)
        power = power @ matrix % 3
    start = first[power.tobytes()]
    period = len(first) - start
    assert (start, period) == (14, 54)
    target = 10**12
    reduced = start + (target - start) % period
    # Check the shortcut against modular binary powering.
    out = np.eye(len(matrix), dtype=np.int64)
    for bit in bin(target)[2:]:
        out = out @ out % 3
        if bit == "1":
            out = out @ matrix % 3
    assert first[out.tobytes()] == reduced == 28
    print("powers over F3: first cycle", start, period, "trillion maps to", reduced)


def check_cancellations():
    # Each action permutes slopes. A suffix cancels from the unique slope
    # obtained by pulling zero back through the suffix in reverse order.
    states = list(product(range(3), repeat=9))
    index = {x: i for i, x in enumerate(states)}
    forward = np.array([[index[advance(x, i)] for x in states] for i in range(4)])
    backward = forward.argsort(axis=1)
    assert (np.take_along_axis(forward, backward, axis=1) == np.arange(len(states))).all()

    def histogram(steps, preimages):
        counts = np.zeros(len(states), dtype=np.int64)
        counts[0] = 1
        for _ in range(steps):
            counts = counts[preimages].sum(axis=0)
        return counts

    prefix = histogram(9, backward)
    suffix = histogram(10, forward)
    assert prefix.all() and suffix.all()
    assert (prefix.sum(), suffix.sum()) == (4**9, 4**10)
    pairs = int(prefix @ suffix)
    assert pairs == histogram(19, backward)[0] == 14007708
    print("cancellation through degree 9:", pairs, "of", 4**19)


def check_tags():
    with (CHAPTER / "data/pairs.csv").open() as stream:
        split = {(int(r["source"]), int(r["target"])): len(r["first_counterexample"]) or 11
                 for r in csv.DictReader(stream)}

    def peers(h):
        return np.array([(x, y) for x, y in combinations(range(81), 2)
                         if min(split[x, y], split[y, x]) > h]).T

    digits = np.arange(81)[:, None] // (3 ** np.arange(4)) % 3
    a, b, c, d = digits.T
    tags = np.stack((a - c + d, b - d + (c - d) * (a + c + d)), axis=1) % 3
    for h, count in [(2, 4), (3, 0), (10, 0)]:
        x, y = peers(h)
        collisions = np.all(tags[x] == tags[y], axis=1).sum()
        assert collisions == count
        print("tag at depth", h, "collisions", int(collisions), "of", len(x))
    # At depth ten even the smallest collision count for an affine pair is 1.
    linear = digits @ digits.T % 3
    equal = (linear[x] == linear[y]).astype(np.int64)
    assert (equal.T @ equal).min() == 1
    assert tags[[35, 58]].tolist() == [[0, 1], [0, 2]]


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Leave assertions enabled.")
    modular, ordinary = (np.loadtxt(CHAPTER / "data" / name, delimiter=",", dtype=np.int64)
                         for name in ("81.csv", "7000.csv"))
    check_scalar_slopes()
    check_overlaps(modular)
    check_basis(modular, ordinary)
    check_powers(modular)
    check_cancellations()
    check_tags()
