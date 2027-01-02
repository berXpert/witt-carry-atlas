"""Benchmark joint cycle discovery. Run from the project directory with PYTHONPATH=."""
import platform
from statistics import median
from time import perf_counter_ns

import numpy as np

def hidden(n, seed=35, sign=1):
    """Three individually ambiguous tables. The first pair identifies offsets."""
    rng = np.random.default_rng(seed)
    order, code = rng.permutation(n), rng.permutation(n)
    b = int(np.ceil(np.sqrt(n)))
    # b and b+1 are coprime, so the pair identifies any code below n.
    values = [code % b, code % (b+1), rng.permutation(n) % b]
    arrays = []
    for h, s in zip(values, (sign, sign, -sign)):
        z = (h-h.mean()) / (h.std()*np.sqrt(n))
        arrays.append(z[(order[:,None]-s*order)%n])
    return tuple(arrays)

def elapsed(f):
    """Warm up once, report median milliseconds over seven short batches."""
    start = perf_counter_ns()
    f()
    calls = min(300, max(1, 3_000_000//max(1, perf_counter_ns()-start)))
    times = []
    for _ in range(7):
        start = perf_counter_ns()
        for _ in range(calls):
            f()
        times.append((perf_counter_ns()-start)/calls/1e6)
    return median(times)


def benchmark(n):
    import wittbasis
    from scipy.linalg import blas
    from wittcommon.cycles import discover

    matrices = hidden(n)
    assert all(wittbasis.discover(a) is None for a in matrices)
    plan = discover(matrices)
    assert plan.signs == (1, 1, -1) and plan.slots == 3*n
    indices = (0, 2, 1)
    product = plan.compose(indices)
    x = np.random.default_rng(58).standard_normal(n)

    def numpy():
        y = x
        for i in reversed(indices):
            y = matrices[i] @ y
        return y

    def scipy():
        y = x
        for i in reversed(indices):
            y = blas.dgemv(1.0, matrices[i].T, y, trans=1)
        return y

    def separate():
        y = x
        for i in reversed(indices):
            y = plan.apply(i, y)
        return y

    def shared():
        return plan.product(indices, x)

    def compiled():
        return product @ x

    def dense_product():
        a, b, c = matrices
        return a @ c @ b

    dense = dense_product()

    def dense_cached():
        return dense @ x

    ref = numpy()
    for f in (scipy, separate, shared, compiled, dense_cached):
        np.testing.assert_allclose(f(), ref, rtol=1e-11, atol=1e-11)
    results = [elapsed(f) for f in (lambda: discover(matrices), numpy, scipy, separate,
                                    shared, lambda: plan.compose(indices), compiled,
                                    dense_product, dense_cached)]
    print(n, plan.slots, *(f"{t:.6f}" for t in results), flush=True)


if __name__ == "__main__":
    import scipy
    import wittbasis
    if not __debug__:
        raise RuntimeError("keep assertions enabled")
    print(platform.machine(), platform.python_version(), "NumPy", np.__version__,
          "SciPy", scipy.__version__, "wittbasis", wittbasis.__version__)
    print("Milliseconds, one warmup then median of 7 batches")
    print("side slots fit NumPy SciPy separate shared compose compiled dense_compose dense_cached")
    for size in (64, 256, 1024, 2048):
        benchmark(size)
