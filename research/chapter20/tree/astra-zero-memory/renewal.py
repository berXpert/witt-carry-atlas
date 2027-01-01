"""Two-sided bounds for the exact entropy in the graph at ordinary random masks.

Floating point proposes two arrays. Only the integer inequalities checked
afterwards support the bounds. See renewal.md for the regeneration argument.
"""

import argparse
from fractions import Fraction as F

import numpy as np

from certificate import graph, log_bounds, unit
from fibers import fold

BUDGET = 36
ZERO_COST = 5
END = 58
SCALE = 1 << 49
RATE = 10**11
LOG_UNIT = 10**15


def tree():
    """Prefix code for one known run followed by a variable amount of context."""
    suffix = [[""]]
    for k in range(1, BUDGET + 1):
        suffix.append(
            ["0" + w for w in suffix[max(k - ZERO_COST, 0)]]
            + ["1" + w for w in suffix[k - 1]]
        )
    words = []
    parts = []
    for j in range(END):
        tail = suffix[max(0, BUDGET - j - ZERO_COST)]
        words.extend("1" * j + "0" + w for w in tail)
        parts.append(tail)
    words.append("1" * END)
    pos = {w: i for i, w in enumerate(words)}
    levels = []
    for depth in range(END, 0, -1):
        parents = [w[:-1] for w in pos if len(w) == depth and w[-1] == "0"]
        if parents:
            zero = np.array([pos[u + "0"] for u in parents])
            sign = np.array([pos[u + "1"] for u in parents])
            levels.append((len(pos), zero, sign))
            for u in parents:
                assert u not in pos
                pos[u] = len(pos)
    assert len(pos) == 2 * len(words) - 1 and pos[""] == len(pos) - 1
    assert sum(2 ** s.count("1") * 3 ** (END - len(s)) for s in words) == 3**END
    return words, levels, [np.array([pos[u] for u in tail]) for tail in parts]


def matrices(extended=False, refined=False, deeper=False):
    if deeper:
        from continuation import digit_graph
        from deeper import blocks

        D = fold(digit_graph(blocks()[1])[1])
        assert len(D) == 2717
    elif refined:
        from continuation import digit_graph
        from refinement import blocks

        D = fold(digit_graph(blocks()[1])[1])
        assert len(D) == 2402
    elif extended:
        from continuation import blocks, digit_graph

        D = fold(digit_graph(blocks()[1])[1])
        assert len(D) == 2198
    else:
        D = fold(unit(graph()[1]))
    R = np.unique(D[:, 0])
    R = R[R >= 0]
    assert (
        len(R) == (293 if deeper else 198 if refined else 157 if extended else 97)
        and R[0] == 0
        and END < 61
    )
    Z = np.zeros((len(D) + 1, len(R)), dtype=np.int64)
    for i, (z, _, _) in enumerate(D):
        if z >= 0:
            Z[i, np.searchsorted(R, z)] = 1
    # Surviving paths return to entry after four or five consecutive zeros.
    z = np.append(D[:, 0], -1)
    reset = z[z[z[z]]]
    assert set(z[reset] if (refined or deeper) else reset) == {0, -1} and z[0] == 0
    counts = Z.copy()
    H = []
    for j in range(END):
        assert counts.min() >= 0 and counts.sum(axis=1).max() <= 2**j
        H.append(counts[R])
        counts[:-1] = counts[D[:, 1]] + counts[D[:, 2]]
    return D, R, Z, H


def tail_support(D, R, Z, good):
    """Vertices with a live exit to good after j signs and a zero for all j>=END."""
    x = (Z @ good.astype(np.int64)) > 0
    keep = np.ones(len(R), dtype=bool)
    for j in range(256):
        if j >= END:
            keep &= x[R]
        y = x[D[:, 1]] | x[D[:, 2]]
        if j >= END and np.array_equal(y, x[:-1]):
            return keep
        x[:-1] = y
    raise AssertionError("no fixed support for the long runs")


def propose(lower, tree_data, ops):
    W, T, P = tree_data
    D, R, Z, H = ops
    hs = [h.astype(float) / 2**j for j, h in enumerate(H)]
    L = len(W)
    x = np.ones((len(R), 2 * L - 1))
    for _ in range(32):
        for i, a, b in T:
            x[:, i : i + len(a)] = (
                np.cbrt(x[:, a] * x[:, b] ** 2)
                if lower
                else (x[:, a] + 2 * x[:, b]) / 3
            )
        start = 0
        for h, w in zip(hs, P):
            val = h @ x[:, w]
            x[:, start : start + len(w)] = val / val[0]
            start += len(w)
        assert start == L - 1
        x[:, start] = tail_support(D, R, Z, x[:, -1] > 0) if lower else 1
    # Each proper suffix of a leaf before a zero is an internal node or the
    # empty prefix. All proposals will be checked afresh on the exact tree.
    return np.rint(x[:, :L] * SCALE).astype(np.int64)


def refine(v, levels, lower):
    """Certify every node of the geometric or arithmetic mean tree."""
    assert v.dtype == np.int64 and 0 <= v.min() <= v.max() <= 4 * SCALE
    assert np.all(v[0] == SCALE)
    L = v.shape[1]
    x = np.empty((len(v), 2 * L - 1), dtype=np.int64)
    x[:, :L] = v
    for i, zero, sign in levels:
        assert max(zero.max(), sign.max()) < i
        a, b = x[:, zero], x[:, sign]
        if lower:
            # Downward guard, followed by exact checks with Python integers.
            z = np.maximum(
                0,
                np.floor(np.cbrt(a.astype(float) * b.astype(float) ** 2)).astype(
                    np.int64
                )
                - 2,
            )
            for r, s, t in zip(z.T, a.T, b.T):
                assert all(
                    u**3 <= y * w * w
                    for u, y, w in zip(r.tolist(), s.tolist(), t.tolist())
                )
        else:
            z = (a + 2 * b + 2) // 3
            assert np.all(3 * z >= a + 2 * b)
        assert z.min() >= 0 and z.max() <= 4 * SCALE
        x[:, i : i + len(zero)] = z
    return x


def rates(lower, v, tree_data, ops):
    """Compute a directed bound on every non-tail ratio by integer division."""
    W, T, P = tree_data
    D, R, Z, H = ops
    x = refine(v, T, lower)
    if lower:
        live = tail_support(D, R, Z, x[:, -1] > 0)
        assert np.array_equal(v[:, -1], live * SCALE)
    else:
        assert np.all(v[:, -1] == SCALE)
    start = 0
    result = []
    for j, (h, cols) in enumerate(zip(H, P)):
        m = len(cols)
        rewards = [RATE * 4 if lower else 0] * m
        for i, row in enumerate(h):
            b = np.flatnonzero(row)
            # All products nonnegative. The exact unnormalized row sum
            # is at most 2**j. Use Python integers past the 64-bit cutoff.
            if (4 * SCALE) << j < 2**63:
                num = (row[b, None] * x[b[:, None], cols]).sum(axis=0).tolist()
            else:
                num = [sum(int(row[t]) * int(x[t, k]) for t in b) for k in cols]
            den = v[i, start : start + m].tolist()
            for k, (n, d) in enumerate(zip(num, den)):
                if d:
                    t = d << j
                    if lower:
                        rewards[k] = min(rewards[k], n * RATE // t)
                    else:
                        rewards[k] = max(rewards[k], (n * RATE + t - 1) // t)
                elif not lower:
                    assert n == 0
        assert RATE // 2 <= min(rewards) <= max(rewards) <= 2 * RATE
        result.extend(rewards)
        start += m
    assert len(result) == len(W) - 1
    return result


def log_int(n, lower):
    """Bound LOG_UNIT * ln(n/RATE) for 1/2 <= n/RATE <= 2."""
    a, b = n - RATE, n + RATE
    assert 3 * abs(a) <= b
    # 15 terms with signed floor error <15. Bound the tail by one unit.
    assert 2 * LOG_UNIT * 9 < 31 * 8 * 3**31
    value = sum((2 * LOG_UNIT * a**k) // (k * b**k) for k in range(1, 31, 2))
    return value - 1 if lower else value + 16


def expectation(W, rewards, lower):
    logs = {n: log_int(n, lower) for n in set(rewards)}
    accum = sum(
        2 ** w.count("1") * 3 ** (END - len(w)) * logs[n] for w, n in zip(W, rewards)
    )
    finite = F(accum, LOG_UNIT * 3**END)
    # Conditional mean j for j>=END is END+2. On this event use
    # 2^(-j) / SCALE for the lower test, and 4 for the upper test.
    ln2 = log_bounds(2)[1]
    tail = -(END + 2 + 49) * ln2 if lower else 2 * ln2
    return finite + F(2, 3) ** END * tail


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    choice = parser.add_mutually_exclusive_group()
    choice.add_argument("--deeper", action="store_true", help="Use deeper.py")
    choice.add_argument("--refined", action="store_true", help="Use refinement.py")
    choice.add_argument(
        "--extended",
        action="store_true",
        help="Use continuation.py instead of the base language",
    )
    options = parser.parse_args()
    extended, refined = options.extended, options.refined
    deeper = options.deeper
    args = tree(), matrices(extended, refined, deeper)
    W = args[0][0]
    print(len(W), "prefixes including the long-run tail")
    lo, hi = propose(True, *args), propose(False, *args)
    assert np.all((lo == 0) | (hi > 0))
    left = expectation(W, rates(True, lo, *args), True)
    right = expectation(W, rates(False, hi, *args), False)
    assert len(W) == 38762
    if deeper:
        assert F("-0.000126501") < left <= right < F("-0.000123885")
    elif refined:
        assert F("-0.000282762") < left <= right < F("-0.000278493")
    elif extended:
        assert F("-0.000555737") < left <= right < F("-0.000542013")
    else:
        assert F("-0.00073754") < left <= right < F("-0.000723014")
    print("expected log retention per run", float(left), float(right))
    l2, u2 = log_bounds(2)
    l3, u3 = log_bounds(3)
    targets = {
        "bits per sign": ("0.99946797", "0.99947846"),
        "fiber": ("0.42039605", "0.42040047"),
        "joint": ("0.99977622", "0.99978063"),
    }
    if extended:
        targets = {
            "bits per sign": ("0.99959912", "0.99960902"),
            "fiber": ("0.42045121", "0.42045539"),
            "joint": ("0.99983138", "0.99983555"),
        }
    if refined:
        targets = {
            "bits per sign": ("0.99979603", "0.99979911"),
            "fiber": ("0.42053404", "0.42053534"),
            "joint": ("0.99991420", "0.99991551"),
        }
    if deeper:
        targets = {
            "bits per sign": ("0.99990874", "0.99991064"),
            "fiber": ("0.42058145", "0.42058225"),
            "joint": ("0.99996161", "0.99996242"),
        }
    for label, a, b in [
        ("bits per sign", 1 + left / (2 * l2), 1 + right / (2 * u2)),
        ("fiber", (2 * l2 + left) / (3 * u3), (2 * u2 + right) / (3 * l3)),
        ("joint", 1 + left / (3 * l3), 1 + right / (3 * u3)),
    ]:
        lo, hi = map(F, targets[label])
        assert lo < a <= b < hi
        print(label, float(a), float(b))
    if deeper:
        assert log_bounds(F("2.99987696572897"))[1] < F("0.99996266903") * l3
        assert F("0.99996266903") - F(targets["joint"][0]) < F("0.00000106")
        assert F("0.99996266902") - F(targets["joint"][1]) > F("0.00000024")
        return
    if refined:
        assert log_bounds(F("2.99972456035434"))[1] < F("0.99991642418") * l3
        assert F("0.99991642418") - F(targets["joint"][0]) < F("0.00000223")
        return
    if extended:
        assert log_bounds(F("2.99946571110810"))[1] < F("0.99983787533") * l3
        assert F("0.99983787533") - F(targets["joint"][0]) < F("0.0000065")
        return
    # Compare with the unrestricted interval in certificate.py.
    assert log_bounds(F("2.99928917786632"))[1] < F("0.99978430172") * l3
    assert F("0.99978430172") - F(targets["joint"][0]) < F("0.0000081")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions to run this certificate")
    main()
