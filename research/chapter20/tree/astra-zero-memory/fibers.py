"""Certified sign counts for every mask and for typical prescribed masks.

NumPy accelerates the search. The final inequalities are checked over integers.
The cube comparison uses Python integers. The smaller products use int64.
"""

from fractions import Fraction as F

import numpy as np

from certificate import graph, log_bounds, unit


def fold(rows):
    """Only mask counts matter. Keep zero and an unordered pair of sign targets."""
    code = [0] * len(rows) + [-1]
    while True:
        keys, new, result = {}, [], []
        for z, a, b in rows:
            row = (code[z], *sorted((code[a], code[b])))
            if row not in keys:
                keys[row] = len(result)
                result.append(row)
            new.append(keys[row])
        if new == code[:-1]:
            return np.array(result, dtype=np.int64)
        code = new + [-1]


def uniform(D, k=11, num=193, den=100):
    """Deterministic integer search for a sign multiplier num/den.

    The most significant bit is today's mask. Appending bit b shifts u to
    (2*u+b) mod 2**k. Only the all-zero window has a required terminal cap.
    The other caps and the small-value cutoff merely guide the search.
    """
    scale = 10**6
    cap = np.array([[scale]], dtype=np.int64)
    for _ in range(k):
        cap = np.vstack([cap, cap * (2 * den) // num])
    v = np.tile(cap, (1, len(D) + 1))
    v[:, -1] = 0
    for it in range(500):
        zero = v[:, D[:, 0]]
        sign = (v[:, D[:, 1]] + v[:, D[:, 2]]) * den // num
        w = np.vstack([np.minimum(t[::2], t[1::2]) for t in (zero, sign)])
        w = np.minimum(w, v[:, :-1])
        w[w < scale // 100] = 0
        if np.array_equal(w, v[:, :-1]):
            break
        v[:, :-1] = w
    # Independent check in forward window order. No convergence assumption.
    assert v.dtype == np.int64 and 0 <= v.min() <= v.max() <= 2 * scale
    assert 2 * int(v.max()) * max(num, den) < 2**63
    assert not v[:, -1].any() and v[:, 0].min() >= scale and v[0].max() <= scale
    for u, src in enumerate(v[:, :-1]):
        for bit in (0, 1):
            dest = v[(2 * u + bit) % (1 << k)]
            if u < (1 << (k - 1)):
                assert np.all(dest[D[:, 0]] >= src)
            else:
                assert np.all(den * (dest[D[:, 1]] + dest[D[:, 2]]) >= num * src)
    print(
        "every mask",
        F(num, den),
        "per sign, window",
        k,
        "positive entries",
        np.count_nonzero(v),
    )
    return v


def typical(D, k=11):
    """Search for a logarithmic subsolution and certify integer witnesses.

    z is a lower witness for the geometric mean over the next unseen bit.
    A positive z forces both possible successor potentials to be positive.
    """
    v = np.ones((1 << k, len(D) + 1))
    v[:, -1] = 0
    for _ in range(120):
        z = np.cbrt(v[::2] * v[1::2] ** 2)
        w = np.vstack([z[:, D[:, 0]], (z[:, D[:, 1]] + z[:, D[:, 2]]) / 2])
        v[:, :-1] = w / w[0, 0]
    scale = 10**10
    x = np.rint(v * scale).astype(np.int64)
    z = np.maximum(
        0, np.rint(np.cbrt(v[::2] * v[1::2] ** 2) * scale).astype(np.int64) - 1
    )
    r = F(99974000, 10**8)
    assert x.min() >= 0 and z.min() >= 0 and x[:, 0].min() > 0
    assert not x[:, -1].any() and not z[:, -1].any()
    assert 2 * max(int(x.max()), int(z.max())) * r.denominator < 2**63
    for h, row in enumerate(z):
        for a, b, c in zip(row.tolist(), x[2 * h].tolist(), x[2 * h + 1].tolist()):
            assert a**3 <= b * c**2
        assert np.all(row[D[:, 0]] * r.denominator >= r.numerator * x[h, :-1])
        assert np.all(
            (row[D[:, 1]] + row[D[:, 2]]) * r.denominator
            >= 2 * r.numerator * x[h + len(z), :-1]
        )
    penalty = log_bounds(1 / r)[1]
    lower2, _upper2 = log_bounds(2)
    lower3, upper3 = log_bounds(3)
    assert 1 - penalty / lower3 > F("0.99976330")
    assert (2 * lower2 / 3 - penalty) / upper3 > F("0.42038314")
    assert 1 - 3 * penalty / (2 * lower2) > F("0.99943727")
    print(
        "typical masks, retention",
        r,
        "window",
        k,
        "positive entries",
        np.count_nonzero(x),
    )
    print("joint > 0.99976330, fiber > 0.42038314, bits per sign > 0.99943727")
    return x, z


def main():
    D = fold(unit(graph()[1]))
    assert D.shape == (1164, 3)
    uniform(D)
    typical(D)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions to check the certificate")
    main()
