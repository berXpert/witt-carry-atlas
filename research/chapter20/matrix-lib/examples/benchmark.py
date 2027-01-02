"""Local medians for complete products, queries and applications. No I/O in timers."""
from platform import machine, python_version
from statistics import median
from time import perf_counter

import numpy as np

from demo import no_repeats, weighted_product
from wittmatrix import Groups, Hierarchy, Matrix


def timed(name, fn, repetitions=5):
    fn()  # warm the dispatch and permutation caches
    samples = []
    for _ in range(repetitions):
        start = perf_counter()
        obj = fn()
        samples.append(1000 * (perf_counter() - start))
    print(f"{name:46} {median(samples):10.3f} ms")
    return obj


def groups(n, depth):
    rng = np.random.default_rng(35)
    ids = [rng.integers(3**depth, size=n, dtype=np.int32) for _ in range(3)]
    v = rng.standard_normal(n)
    def build():
        x, y, z = (Groups(keys, depth) for keys in ids)
        a = Matrix(x, y, [1.]*(depth+1))
        b = Matrix(y, z, [float(2**k) for k in range(depth+1)])
        return a, b, a @ b
    a, b, c = timed(f"{n} rows, assign keys and compose", build)
    out = timed(f"{n} rows, apply to explicit float vector", lambda: c @ v)
    np.testing.assert_allclose(out, a @ (b @ v), rtol=1e-10, atol=1e-7)
    if n <= 1024:
        x, y = (np.asarray(op.to_dense(), dtype=float) for op in (a, b))
        dense = timed(f"{n} rows, dense (A @ B) @ v", lambda: (x @ y) @ v)
        timed(f"{n} rows, dense A @ (B @ v)", lambda: x @ (y @ v))
        np.testing.assert_allclose(out, dense, rtol=1e-10, atol=1e-7)


def main():
    print("Python", python_version(), "NumPy", np.__version__, machine())
    groups(512, 4)
    groups(1_000_000, 9)
    def indexed():
        c = weighted_product()
        return c, c[32, 58]
    c, entry = timed("2**128, weighted product incl. first entry", indexed)
    assert timed("2**128, repeat integer entry", lambda: c[32, 58], 21) == entry
    timed("2**128, apply to 19,683 integer bin sums", lambda: c.apply_bins(np.ones(3**9, int)))
    timed("2**128, no repeats incl. first entry", lambda: no_repeats()[32, 58])
    k = Matrix.cancellation(250, modulus=3)
    power = timed("2**500, compile trillionth power mod 3", lambda: k**(10**12))
    v = np.arange(3**9) % 3
    out = timed("2**500, apply to 19,683 bin sums mod 3", lambda: power.apply_bins(v))
    assert np.count_nonzero(out.values) == 148
    a, b = Hierarchy([1]*101), Hierarchy([(-2)**k for k in range(101)])
    timed("3**100, exact uniform product", lambda: a @ b, 21)
    timed("3**100, exact rational inverse of A", a.inverse, 21)


if __name__ == "__main__":
    main()
