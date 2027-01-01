"""End-to-end and reuse measurements. Run with PYTHONPATH=. from the package root."""
import os
import platform
from statistics import median
from time import perf_counter_ns

import numpy as np
import scipy
from scipy.fft import irfft, rfft
from scipy.linalg import blas, eigh

from examples.chapter import partner, table
from wittbasis import discover, from_table, probe


def measure(f, reference=None, repeats=7):
    """One warmup and seven median batches. Time allocation, no checks in timer."""
    start = perf_counter_ns()
    y = f()
    elapsed = max(1, perf_counter_ns()-start)
    if reference is not None:
        np.testing.assert_allclose(y, reference, rtol=1e-10, atol=1e-9)
    del y
    rounds = min(500, max(1, 3_000_000//elapsed))
    samples = []
    for i in range(repeats):
        start = perf_counter_ns()
        for _ in range(rounds):
            f()
        samples.append((perf_counter_ns()-start)/rounds/1e6)
    return median(samples)


def show(label, value):
    print(f"  {label:42} {value:11.5f}")


def repeated(mat, vector, k):
    for _ in range(k):
        vector = mat @ vector
    return vector


def mv(a, x):
    # Use a Fortran-contiguous view, not a per-call layout conversion.
    return blas.dgemv(1.0, a.T, x, trans=1)


def mm(a):
    return blas.dgemm(1.0, a.T, a.T, trans_a=1, trans_b=1)


def chapter(n):
    print(f"\nChapter 20, n={n}")
    t = table(n)
    a = partner(n)
    x = np.random.default_rng(35).standard_normal(n)
    plan = discover(a)
    assert plan.sign == -1 and plan.slots == 2*n-1
    v = a @ x
    h = plan @ plan
    np.testing.assert_allclose(plan @ x, v, atol=1e-10, rtol=1e-11)
    np.testing.assert_allclose(h @ x, a @ v, atol=1e-8, rtol=1e-11)
    show("discover dense & compile", measure(lambda: discover(a)))
    show("compile from known 1-D rule", measure(lambda: from_table(t)))
    entry = lambda i,j: t[i*j % n]
    report = probe(entry,n,seed=35)
    assert report.plan is not None
    np.testing.assert_array_equal(plan.data, report.plan.data)
    show("fit + check from callable", measure(lambda: probe(entry,n,seed=35)))
    show("NumPy A @ x", measure(lambda: a @ x,v))
    show("SciPy dgemv", measure(lambda: mv(a,x),v))
    show("learned A @ x, both conversions", measure(lambda: plan @ x,v))
    u = plan.to_basis(x)
    show("learned A @ x, already in basis", measure(lambda: plan.apply_basis(u)))
    batch = np.random.default_rng(58).standard_normal((n,32))
    show("NumPy A @ X, 32 columns", measure(lambda: a @ batch))
    show("learned A @ X, 32 columns", measure(lambda: plan @ batch,a @ batch))
    show("NumPy A @ (A @ x)", measure(lambda: a @ (a @ x)))
    show("SciPy two dgemv", measure(lambda: mv(a,mv(a,x))))
    show("learned (A @ A) @ x incl. product", measure(lambda: (plan @ plan) @ x))
    show("learned square @ x, product cached", measure(lambda: h @ x))
    # Scale the vector to keep the 16-step output bounded across sizes.
    v16 = x/float(n**16)
    y16 = repeated(a, v16, 16)
    show("NumPy 16 matvecs", measure(lambda: repeated(a,v16,16)))
    show("learned (A ** 16) @ x incl. power", measure(lambda: (plan**16) @ v16,y16))
    show("learned A @ A, compact result", measure(lambda: plan @ plan))
    if n <= 2187:
        ref = a @ a
        full = h.to_dense()
        delta = np.max(np.abs(full-ref))
        assert delta < 1e-8
        print("  max absolute error, full square", f"{delta:.3g}")
        show("NumPy A @ A dense", measure(lambda: a @ a))
        show("SciPy dgemm dense", measure(lambda: mm(a),ref))
        show("learned square + full output", measure(lambda: (plan @ plan).to_dense(),ref))

        def cold():
            p = discover(a)
            return (p @ p).to_dense()
        show("discover + square + full output", measure(cold,ref))


def shuffled(n):
    print(f"\nUnknown circular order, n={n}")
    rng = np.random.default_rng(35)
    p, h, x = rng.permutation(n), rng.standard_normal(n), rng.standard_normal(n)
    a = h[(p[:,None]-p)%n]
    plan = discover(a)
    assert plan.slots == n
    # Strong control with the true permutation and kernel supplied for free.
    spectrum = rfft(h)
    inv = np.argsort(p)
    v = a @ x
    show("discover dense & compile", measure(lambda: discover(a)))
    show("NumPy A @ x", measure(lambda: a @ x))
    show("SciPy dgemv", measure(lambda: mv(a,x),v))
    show("SciPy rfft with true order", measure(lambda: irfft(spectrum*rfft(x[inv]),n)[p],v))
    show("learned A @ x", measure(lambda: plan @ x,v))


def rotations(n):
    print(f"\nHidden binary eigenvectors, n={n}")
    rng = np.random.default_rng(58)
    q = np.ones((1,1))
    for _ in range(n.bit_length()-1):
        q = np.kron(q, np.linalg.qr(rng.standard_normal((2,2)))[0])
    a = (q*rng.standard_normal(n)) @ q.T
    x = rng.standard_normal(n)
    plan = discover(a)
    assert plan.kind == "rotations"
    print("  relative residual", f"{plan.residual:.3g}")
    show("discover dense & compile", measure(lambda: discover(a)))
    show("SciPy eigh", measure(lambda: eigh(a,check_finite=False)))
    show("NumPy A @ x", measure(lambda: a @ x))
    show("SciPy dgemv", measure(lambda: mv(a,x),a @ x))
    show("learned A @ x", measure(lambda: plan @ x, a @ x))
    show("NumPy A @ A dense", measure(lambda: a @ a))
    show("SciPy dgemm dense", measure(lambda: mm(a), a @ a))
    show("learned A @ A, compact result", measure(lambda: plan @ plan))
    eye = np.eye(n)
    show("learned square + full output", measure(lambda: (plan @ plan) @ eye,a @ a))


def main():
    if not __debug__:
        raise RuntimeError("keep assertions enabled")
    print("Python", platform.python_version(), platform.machine(),
          "NumPy", np.__version__, "SciPy", scipy.__version__)
    for key in ("VECLIB_MAXIMUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","OMP_NUM_THREADS"):
        print(key, os.environ.get(key,"unset"))
    print("Median milliseconds per call, seven batches after warmup")
    for n in [81, 243, 729, 2187, 6561]:
        chapter(n)
    for n in [256,1024]:
        rotations(n)
    shuffled(2048)


if __name__ == "__main__":
    main()
