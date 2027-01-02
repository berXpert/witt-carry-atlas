"""Common-basis CPU benchmark. Run with PYTHONPATH=. from the package root.

The fit sees eight dense arrays, never Q or the planted blocks. The variable-order
test returns one vector in original coordinates for each query. The fixed-order
test allows the dense methods to materialize the product once.
"""
import argparse
from functools import reduce
import math
import os
import platform
from statistics import median
from time import perf_counter_ns

import numpy as np
import scipy
from scipy.linalg import blas


GROUPS = {128: 16, 512: 32, 1024: 32}
LAYERS = 8


def generate(kind, n, groups):
    """A_j = U block_diag(B_j1, ..., B_jg) U.T, with independent real blocks."""
    rng = np.random.default_rng(35 + n)
    b = n // groups
    blocks = rng.standard_normal((LAYERS, groups, b, b)) / np.sqrt(b)
    d = groups if kind == "local" else n
    q = np.linalg.qr(rng.standard_normal((d, d)))[0]
    u = np.kron(q, np.eye(b)) if kind == "local" else q
    return tuple(np.ascontiguousarray(
        (u.reshape(n, groups, 1, b) @ row).reshape(n, n) @ u.T
    ) for row in blocks)


def measure(label, call, *, count=1, setup=False):
    """Median ms, one warmup, up to 500 calls per batch aiming at 4 ms."""
    start = perf_counter_ns()
    call()
    elapsed = max(1, perf_counter_ns() - start)
    rounds = min(500, max(1, 4_000_000 // elapsed))
    samples = []
    for _ in range(3 if setup else 7):
        start = perf_counter_ns()
        for _ in range(rounds):
            call()
        samples.append((perf_counter_ns() - start) / (1e6 * rounds * count))
    ms = median(samples)
    print(f"  {label:<45} {ms:12.6f}")
    return ms


def queries(rng, n):
    """Use a fresh permutation and vector per query. Reserve one for warmup."""
    seen = {tuple(range(LAYERS))}
    requests = []
    while len(requests) < 1 + 7 * 64:
        indices = tuple(map(int, rng.permutation(LAYERS)))
        if indices not in seen:
            seen.add(indices)
            requests.append((indices, rng.standard_normal(n)))
    return requests


def varying_time(label, requests, fn):
    fn(*requests[0])
    samples = []
    for i in range(1, len(requests), 64):
        batch = requests[i:i+64]
        start = perf_counter_ns()
        for indices, x in batch:
            fn(indices, x)
        samples.append((perf_counter_ns() - start) / 1e6)
    ms = median(samples) / 64
    print(f"  {label:<45} {ms:12.6f}")
    return ms, sum(samples)


def numpy_chain(matrices, order, x):
    for j in reversed(order):
        x = matrices[j] @ x
    return x


def blas_chain(matrices, order, x):
    # Each matrix is C contiguous. Its transpose is a Fortran view, with
    # the flag undoing the transpose. The batch is supplied in F order.
    if x.ndim == 1:
        for j in reversed(order):
            x = blas.dgemv(1.0, matrices[j].T, x, trans=1)
    else:
        for j in reversed(order):
            x = blas.dgemm(1.0, matrices[j].T, x, trans_a=1)
    return x


def check(result, reference):
    err = float(np.linalg.norm(result-reference) / np.linalg.norm(reference))
    if not err < 1e-8:
        raise AssertionError(f"relative error {err} exceeds tolerance")
    return err


def benchmark(kind, n):
    if kind == "local":
        from wittcommon.local import discover
    else:
        from wittcommon.orthogonal import discover

    g = GROUPS[n]
    rng = np.random.default_rng(58 + n)
    a = generate(kind, n, g)
    order = tuple(range(LAYERS))
    x = rng.standard_normal(n)
    batch = np.asfortranarray(rng.standard_normal((n, 32)))
    varying = queries(rng, n)
    print(f"\n{kind}, n={n}, {LAYERS} matrices, planted {g} blocks of width {n//g}")
    ab = a[0] @ (a[1] @ x)
    ba = a[1] @ (a[0] @ x)
    print(f"  ||(AB-BA)x||/||ABx|| {np.linalg.norm(ab-ba)/np.linalg.norm(ab):.3g}")
    p = discover(a, tol=1e-10)
    if p is None:
        raise AssertionError("no shared basis accepted")
    print(f"  recovered {len(p.widths)} blocks, largest {max(p.widths)}, "
          f"slots {p.slots}/{LAYERS*n*n}, worst fit residual {max(p.residuals):.3g}")

    def dense_build():
        return reduce(np.matmul, a)

    dense = dense_build()
    compact = p.compose(order)
    errors = [check(p.apply(0, x), a[0] @ x)]
    for indices, v in varying[:4] + [(order, x), (order, batch)]:
        reference = numpy_chain(a, indices, v)
        errors.append(check(p.product(indices, v), reference))
        errors.append(check(blas_chain(a, indices, v), reference))
        if indices == order:
            errors.append(check(dense @ v, reference))
            errors.append(check(compact @ v, reference))
            errors.append(check(blas_chain((dense,), (0,), v), reference))
    print(f"  worst checked relative action error {max(errors):.3g}")
    setup = measure("Discover and verify basis", lambda: discover(a, tol=1e-10), setup=True)
    measure("NumPy one operator", lambda: a[0] @ x)
    measure("SciPy one operator", lambda: blas.dgemv(1.0, a[0].T, x, trans=1))
    measure("Shared one operator", lambda: p.apply(0, x))

    numpy_ms, numpy_total = varying_time("NumPy varying chain, vector", varying,
                                         lambda ids, v: numpy_chain(a, ids, v))
    blas_ms, blas_total = varying_time("SciPy varying chain, vector", varying,
                                      lambda ids, v: blas_chain(a, ids, v))
    shared_ms, shared_total = varying_time("Shared varying chain, vector", varying, p.product)
    print(f"  448 queries total ms. NumPy {numpy_total:.3f}, SciPy {blas_total:.3f}, "
          f"shared + median fit {shared_total+setup:.3f}")
    saving = min(numpy_ms, blas_ms) - shared_ms
    crossover = math.ceil(setup / saving) if saving > 0 else "none"
    print("  Estimated varying-chain queries to cover fit", crossover)
    measure("NumPy chain, 32 columns", lambda: numpy_chain(a, order, batch))
    measure("SciPy chain, 32 columns", lambda: blas_chain(a, order, batch))
    measure("Shared chain, 32 columns", lambda: p.product(order, batch))

    measure("NumPy build fixed dense product", dense_build, setup=True)
    measure("Shared build fixed product after fit", lambda: p.compose(order), setup=True)
    measure("NumPy cached product, vector", lambda: dense @ x)
    measure("SciPy cached product, vector", lambda: blas.dgemv(1.0, dense.T, x, trans=1))
    measure("Shared cached product, vector", lambda: compact @ x)
    measure("NumPy cached product, 32 columns", lambda: dense @ batch)
    measure("SciPy cached product, 32 columns", lambda: blas.dgemm(1.0, dense.T, batch, trans_a=1))
    measure("Shared cached product, 32 columns", lambda: compact @ batch)


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--sizes", type=int, choices=list(GROUPS), nargs="+", default=list(GROUPS))
    kinds = ["orthogonal", "local"]
    cli.add_argument("--families", choices=kinds, nargs="+", default=kinds)
    args = cli.parse_args()
    print("Python", platform.python_version(), platform.machine(),
          "NumPy", np.__version__, "SciPy", scipy.__version__)
    for name in ("VECLIB_MAXIMUM_THREADS", "OPENBLAS_NUM_THREADS",
                 "MKL_NUM_THREADS", "OMP_NUM_THREADS"):
        print(name, os.environ.get(name, "unset"))
    print("Float64. Median ms per query including basis conversions and outputs.")
    print("One warmup then seven batches for actions, three for fit and product builds.")
    print("Varying chains use 7 x 64 distinct permutations and fresh vectors per method.")
    for kind in args.families:
        for n in args.sizes:
            benchmark(kind, n)


if __name__ == "__main__":
    main()
