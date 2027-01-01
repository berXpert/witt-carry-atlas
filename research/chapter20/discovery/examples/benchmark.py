"""Medians on fixed inputs, including reconstruction overhead separately."""
from platform import machine, python_version
from statistics import median
from time import perf_counter

import numpy as np

from examples.chapter import partner, slopes
from examples.virtual import scrambled, tensor
from wittdiscover import discover


def measure(label, f, repeats=5):
    f()
    samples = []
    for _ in range(repeats):
        start = perf_counter()
        result = f()
        samples.append(1000 * (perf_counter() - start))
    print(f"{label:46} {median(samples):10.4f} ms")
    return result


def main():
    print("Python", python_version(), "NumPy", np.__version__, machine())
    a = partner(729)
    c = a @ a.T
    r = measure("729 Gram, sampled discovery", lambda: discover(c, seed=35, verify="sample"))
    m = measure("729 partner, sampled discovery", lambda: discover(a, seed=35, verify="sample").model)
    measure("729 partner, full discovery", lambda: discover(a, seed=35, verify="full"), 3)
    recovered = measure("729 Gram, multiply modular models", lambda: m @ m.T)
    assert recovered.rule == r.model.rule
    dense = measure("729 Gram, NumPy integer full output", lambda: a @ a.T)
    assert dense[32,58] == recovered[32,58]
    # All sums of bits fit exactly in float64 at this size.
    af = a.astype(float)
    df = measure("729 Gram, NumPy float64 full output", lambda: af @ af.T)
    np.testing.assert_array_equal(df,dense)

    s = slopes(opposite=True)
    h = measure("1,024 shuffled, sampled discovery",
                lambda: discover(s, seed=35, verify="sample").model)
    p = measure("1,024 shuffled, compile square", lambda: h @ h)
    impulse = np.zeros(1024, dtype=int)
    impulse[58] = 1
    via_action = measure("1,024 shuffled, two learned actions",
                         lambda: (h @ (h @ impulse))[32], 21)
    direct = measure("1,024 shuffled, direct square entry",
                     lambda: sum(s[32,k]*s[k,58] for k in range(1024)), 21)
    query = measure("1,024 shuffled, indexed square entry", lambda: p[32,58], 101)
    assert direct == query == via_action
    v = np.arange(1024)
    y = measure("1,024 shuffled, implicit square on vector", lambda: p @ v, 21)
    np.testing.assert_array_equal(s @ (s @ v), y)

    f, _ = tensor(0)
    g, _ = tensor(1)
    a = measure("2**128, discover A including holdout", lambda: discover(f,2**128,seed=35).model)
    b = discover(g,2**128,seed=35).model
    c = measure("2**128, A @ B", lambda: a @ b, 21)
    measure("2**128, query a product entry", lambda: c[32,58], 101)
    entry, _, _ = scrambled()
    d = measure("3**100, recover hidden order and scores",
                lambda: discover(entry,3**100,seed=35).model)
    measure("3**100, square", lambda: d @ d, 21)


if __name__ == "__main__":
    main()
