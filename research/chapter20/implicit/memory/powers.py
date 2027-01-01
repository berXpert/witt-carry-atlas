"""Power the 81-address modular pass operator over F3, without a matrix."""
from math import comb
from pathlib import Path

import numpy as np

N = 81
LENGTH = [27, 9, 3, 1]
SHELL = [np.array([3**i * pow(4, j, 3*n) for j in range(n)])
         for i, n in enumerate(LENGTH)]


def read_filter():
    with (Path(__file__).resolve().parents[2] / "data/81.csv").open() as data:
        next(data)
        return np.fromstring(next(data), sep=",", dtype=np.int64)


def split(x, sign):
    return [(x[s] + sign * x[-s]) % 3 for s in SHELL]


def expand(even, odd=None):
    out = np.zeros(N, dtype=np.int64)
    for j, s in enumerate(SHELL):
        delta = 0 if odd is None else odd[j]
        out[s] = 2 * (even[j] + delta) % 3
        out[-s] = 2 * (even[j] - delta) % 3
    return out


def star(x):
    return np.roll(x[::-1], 1)


def project(x, n):
    return x.reshape(-1, n).sum(axis=0) % 3


def mul(a, b):
    # Cyclic convolution in F3[Y]/(Y^n-1).
    assert len(a) == len(b)
    c = np.convolve(a, b)
    n = len(a)
    c[:n-1] += c[n:]
    return c[:n] % 3


def power(a, k):
    result = np.zeros_like(a)
    result[0] = 1
    while k:
        if k % 2:
            result = mul(result, a)
        k //= 2
        if k:
            a = mul(a, a)
    return result


def valuation(a):
    for k in range(len(a)):
        if sum(int(x) * comb(j, k) for j, x in enumerate(a)) % 3:
            return k
    return len(a)


def step(h, x):
    # A single sign sector. Project the source, correlate, repeat into target.
    out = []
    for j, n in enumerate(LENGTH):
        target = np.zeros(n, dtype=np.int64)
        for i in range(4-j):
            m = LENGTH[i+j]
            term = mul(h[i+j], star(project(x[i], m)))
            target += np.tile(term, n // m)
        out.append(target % 3)
    return out


class PassOperator:
    """Specific to the width-four, digit-one modular pass table."""

    def __init__(self):
        f = read_filter()
        assert len(f) == N and f[0] == 0
        self.even, self.odd = split(f, 1), split(f, -1)
        self.c = step(self.even, self.even)  # even profiles of M^2 delta_1
        a = self.c[0]
        assert all(valuation(row) == 0 for row in self.c) and a.sum() % 3 == 1
        inverse = power(a, 26)
        self.recover = [mul(row, project(inverse, len(row))) for row in self.c]
        self.e = step(self.even, self.recover)[0]  # unit coordinate of M on graph
        self.d = mul(self.e, star(self.e))

    def state(self, x):
        """The 27 unit sums of M^2 x. Sufficient for every output at t >= 14."""
        x = np.asarray(x, dtype=np.int64) % 3
        assert x.shape == (N,)
        return sum(np.tile(mul(star(c), v), 27 // len(c))
                   for c, v in zip(self.c, split(x, 1))) % 3

    def resume(self, state, t):
        """Recover M^t x from state(x) with t measured from the original x."""
        if not isinstance(t, int) or t < 14:
            raise ValueError("The 27-trit state only guarantees t >= 14")
        y = np.asarray(state, dtype=np.int64) % 3
        assert y.shape == (27,)
        pairs, last = divmod(t-2, 2)
        y = mul(power(self.d, pairs % 27), y)
        if last:
            y = mul(self.e, star(y))
        return expand([mul(row, project(y, len(row))) for row in self.recover])

    def apply(self, x, t):
        if not isinstance(t, int) or t < 0:
            raise ValueError("Need a nonnegative integer exponent")
        if t >= 14:
            return self.resume(self.state(x), t)
        x = np.asarray(x, dtype=np.int64) % 3
        assert x.shape == (N,)
        if not t:
            return x.copy()
        even, odd = split(x, 1), split(x, -1)
        for _ in range(t):
            even, odd = step(self.even, even), step(self.odd, odd)
        return expand(even, odd)


def replay():
    # Only the independent reference here reads the entire matrix.
    op = PassOperator()
    m = np.loadtxt(Path(__file__).resolve().parents[2] / "data/81.csv",
                   delimiter=",", dtype=np.int64)
    x = np.arange(N)
    assert np.array_equal(m, read_filter()[np.outer(x, x) % N])
    eye = np.eye(N, dtype=np.int64)
    print("odd orders", [valuation(a) for a in op.odd])
    print("even M^2 orders", [valuation(a) for a in op.c])
    assert [valuation(a) for a in op.odd] == [2, 2, 1, 0]
    assert valuation(op.d - eye[0, :27]) == 2
    print("two-step order of D - 1", valuation(op.d - eye[0, :27]))
    # Step all four odd unit generators to check exactly when signs collapse.
    for i, s in enumerate(SHELL):
        v = split(eye[s[0]], -1)
        for t in range(1, 15):
            v = step(op.odd, v)
            if not any(row.any() for row in v):
                break
        assert t == [14, 5, 2, 2][i] and not any(row.any() for row in v)
        print("shell", i, "sign forgotten at", t)
    ref = eye.copy()
    for t in range(69):
        if t == 14:
            at14 = ref.copy()
        needed = 81 if t < 2 else 77 if t < 5 else 68 if t < 14 else 41
        assert len({row.tobytes() for row in ref}) == needed
        if t >= 2:
            cutoff = 9 if t < 5 else 3 if t < 14 else 1
            for j in range(1, 41):
                assert np.array_equal(ref[j], ref[-j]) == (j % cutoff == 0)
        if t <= 14 or t in (15, 27, 28, 67, 68):
            for j in range(N):
                assert np.array_equal(op.apply(eye[j], t), ref[:, j])
        if t == 68:
            assert np.array_equal(ref, at14)
        ref = ref @ m % 3
    rng = np.random.default_rng(35)
    inputs = rng.integers(0, 3, (16, N))
    p = eye.copy()
    for bit in bin(10**12)[2:]:
        p = p @ p % 3
        if bit == "1":
            p = p @ m % 3
    for v in inputs:
        assert np.array_equal(op.apply(v, 10**12), p @ v % 3)
    print("distinct rows t=1,2,5,14:", 81, 77, 68, 41)
    print("all basis vectors verified at t=0..15,27,28,67,68 and 16 vectors at 10^12")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O")
    replay()
