"""F3 circular filters. No N-by-N array is allocated for any size."""
import argparse
import platform
from statistics import median
from time import perf_counter

import numpy as np

# u = X - 1. Evaluate f(1+u) or reverse it, one trit at a time.
P = np.array([[1, 1, 1], [0, 1, -1], [0, 0, 1]], dtype=np.int64)


def pascal(v, inverse=False):
    n = len(v)
    mat = P @ P % 3 if inverse else P
    step = 1
    while step < n:
        v = np.einsum("ab,ibj->iaj", mat, v.reshape(-1, 3, step)).ravel() % 3
        step *= 3
    return v


def order(v):
    hits = np.flatnonzero(v)
    return int(hits[0]) if hits.size else len(v)


def fold(v, q):
    return v.reshape(-1, q).sum(axis=0) % 3


def cyclic(a, b):
    n = len(a)
    c = np.convolve(a, b)
    c[:n-1] += c[n:]
    return c[:n] % 3


def fourier(a, b):
    # Floating comparison only. Round and reduce after EACH convolution.
    c = np.fft.irfft(np.fft.rfft(a) * np.fft.rfft(b), n=len(a))
    return np.rint(c).astype(np.int64) % 3


def apply(h, t, x, multiply=cyclic):
    """Apply t copies by binary powering directly to the signal."""
    assert t >= 0
    while t:
        if t % 2:
            x = multiply(h, x)
        t //= 2
        if t:
            h = multiply(h, h)
    return x


def ternary(h, t, x):
    """Address-space Frobenius control. Each cube folds by one trit."""
    while t:
        for _ in range(t % 3):
            x = fourier(h, x)
        t //= 3
        if t:
            n = len(h)
            hh = np.zeros_like(h)
            hh[::3] = fold(h, n//3)
            h = hh
    return x


def window(h, t, x):
    """Full Pascal transform, truncated powered unit, output from one tile."""
    n = len(h)
    H = pascal(h)
    d = order(H)
    r = n - t*d
    if r <= 0:
        return np.zeros_like(x)
    if t == 0:
        return x.copy()
    q = 1
    while q < r:
        q *= 3
    # Only r coefficients of each series can contribute.
    def truncate(a, b):
        return np.convolve(a, b)[:r] % 3
    low = pascal(fold(x, q))[:r]
    tail = apply(H[d:d+r], t % (2*q), low, truncate)
    return np.tile(pascal(np.pad(tail, (q-r, 0)), inverse=True), n//q)


def late(h, r, x):
    """Special case t=N-r, zero sum and nonzero first moment. Include checks."""
    n = len(h)
    assert 1 <= r <= n and h.sum() % 3 == 0
    assert (np.arange(n) @ h) % 3 != 0
    q = 1
    while q < r:
        q *= 3
    return np.tile(apply(fold(h, q), q-r, fold(x, q)), n//q)


def check_small():
    rng = np.random.default_rng(35)
    for n in (3, 9, 27, 81):
        for d in range(n+1):
            H = rng.integers(3, size=n)
            H[:d] = 0
            if d < n:
                H[d] = 1 + d % 2
            h = pascal(H, inverse=True)
            assert np.array_equal(pascal(h), H)
            x = rng.integers(3, size=n)
            for t in (0, 1, 2, 5, 11, n, 10**12):
                assert np.array_equal(window(h, t, x), apply(h, t, x))
            if d == 1:
                for r in range(1, n+1):
                    assert np.array_equal(late(h, r, x), apply(h, n-r, x))
    h = np.zeros(81, dtype=np.int64)
    h[[8, 35, 62]] = 1
    assert order(pascal(h)) == 54 and not cyclic(h, h).any()
    direct = np.tile(np.roll(fold(x, 27), 8), 3)
    assert np.array_equal(direct, cyclic(h, x))
    # For h alone, a direct sibling sum is already linear in the signal size.
    # A reversible filter. For c=-1, d=1 its exact order is 2N.
    g = rng.integers(3, size=81)
    g[0] = (2 - g[1:].sum()) % 3
    while np.arange(81) @ g % 3 == 0:
        g[0] = (g[0]-1) % 3
        g[1] = (g[1]+1) % 3
    one = np.eye(1, 81, dtype=np.int64).ravel()
    assert np.array_equal(apply(g, 162, one), one)
    for k in (81, 54):
        assert not np.array_equal(apply(g, k, one), one)
    # Counterexample if the first moment check is removed, r=64, q=81.
    bad = np.zeros(243, dtype=np.int64)
    bad[:3] = [1, 1, 1]
    assert not apply(bad, 243-64, np.eye(1, 243, dtype=np.int64).ravel()).any()
    assert apply(fold(bad, 81), 81-64, one).any()
    print("124 order cases including zero filters, 120 late times, sibling and unit checks OK")


def factors(m, signal):
    # A low 9-way factor followed by one 3-way factor per higher digit.
    first = [1, 2, 1, 2, 2, 1, 1, 2, 1] if signal else [2, 2, 1, 2, 1, 1, 1, 1, 1]
    choices = ([2, 1, 1], [1, 2, 1], [1, 1, 2])
    return [first] + [choices[(i + int(signal)) % 3] for i in range(2, m)]


def folded_product(f, digits):
    v = np.array(f[0], dtype=np.int64)
    for w in f[1:digits-1]:
        v = np.kron(w, v) % 3
    for w in f[digits-1:]:
        v = v * (sum(w) % 3) % 3
    return v


def giant():
    vals = [folded_product(factors(100, s), 4) for s in (False, True)]
    h, x = vals
    assert order(pascal(h)) == 1 and order(pascal(x)) == 0
    tile = apply(h, 17, x)
    assert np.array_equal(tile, window(h, 17, x))
    assert not np.array_equal(tile, np.roll(tile, 27))
    assert np.count_nonzero(tile) == 54
    assert "".join(map(str, tile)) == (
        "022110200012012111020110201002000221122122101121010011000120222112021020021221212"
    )
    # Actual full-size checks of the same factored family at manageable widths.
    for m in (4, 5, 6, 7):
        a, b = [folded_product(factors(m, s), m) for s in (False, True)]
        assert np.array_equal(fold(a, 81), h) and np.array_equal(fold(b, 81), x)
        full = apply(a, 3**m - 64, b)
        assert np.array_equal(full, np.tile(tile, 3**(m-4)))
    print("3^100: tile repeated 3^96 times, nonzero per tile", np.count_nonzero(tile))
    print("".join(map(str, tile)))


def benchmark():
    print("Timings in ms, medians of 7 single end-to-end calls per size")
    print(platform.machine(), platform.python_version(), "NumPy", np.__version__)
    print("N  t  cyclic  binary-FFT  ternary-FFT  window  late")
    rng = np.random.default_rng(81)
    for n, t in [(243, 179), (729, 665), (2187, 2123), (2187, 8)]:
        h = rng.integers(3, size=n)
        h[1] = (1 - np.arange(2, n) @ h[2:]) % 3
        h[0] = -h[1:].sum() % 3
        x = rng.integers(3, size=n)
        expected = apply(h, t, x)
        funcs = [lambda: apply(h, t, x), lambda: apply(h, t, x, fourier),
                 lambda: ternary(h, t, x), lambda: window(h, t, x),
                 lambda: late(h, n-t, x)]
        samples = [[] for f in funcs]
        for f in funcs:
            assert np.array_equal(f(), expected)
        for i in range(7):
            for k in range(len(funcs)):
                j = (i+k) % len(funcs)
                start = perf_counter()
                out = funcs[j]()
                samples[j].append((perf_counter() - start)*1000)
                assert np.array_equal(out, expected)
        print(n, t, *[f"{median(times):.3f}" for times in samples])


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    parser = argparse.ArgumentParser()
    parser.add_argument("--bench", action="store_true")
    args = parser.parse_args()
    check_small()
    giant()
    if args.bench:
        benchmark()
