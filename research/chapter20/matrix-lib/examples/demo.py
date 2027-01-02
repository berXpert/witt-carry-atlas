"""Small dense control and three examples too large to expand."""
import numpy as np

from wittmatrix import Groups, Hierarchy, Matrix, Words


def rectangular():
    rows = Groups([0, 0, 1, 4], depth=2)
    shared = Groups([0, 2, 2, 8, 4], depth=2)
    cols = Groups([1, 2, 3], depth=2)
    a = Matrix(rows, shared, [1, 2, 3])
    b = Matrix(shared, cols, [0, 1, 2])
    c = a @ b
    v = [2, -1, 3]
    np.testing.assert_array_equal(c @ v, a.to_dense() @ b.to_dense() @ v)
    print("Grouped product", c.shape, "applied to", v, "gives", (c @ v).tolist())


def weighted_product():
    p = Words(64, 9)
    q = Words(64, 9, "suffix")
    a = Matrix(p, q, [1]*10)
    b = Matrix(p, q, [3**k for k in range(10)])
    factors = [[1 + (i+j) % 4 for j in range(4)] for i in range(64)]
    return a.compose(b.T, factors=factors)


def no_repeats():
    p, q = Words(64, 9), Words(64, 9, "suffix")
    a = Matrix(p, q, [1]*10)
    b = Matrix(p, q, [3**k for k in range(10)])
    # Mask out all words containing consecutive equal letters.
    masses = q.markov([1]*4, 1 - np.eye(4, dtype=int))
    assert masses.sum() == 4*3**63
    return a.compose(b.T, masses=masses)


def main():
    rectangular()

    c = weighted_product()
    entry = c[32, 58]
    assert c.shape == (2**128, 2**128)
    assert entry == 104999745973642513003306486332549676743885932889166447028392240846
    print("Weighted 2**128 square", c.plan(), "entry (32,58)", entry)

    masked = no_repeats()
    assert masked[32, 58] == 48071457188055178148655855440895
    print("No equal neighbors, entry (32,58)", masked[32, 58])

    k = Matrix.cancellation(250, depth=9, modulus=3)
    power = k**(10**12)
    u, v = "C"*240 + "AAAACACACC", "AAAACAACCC" + "C"*240
    assert (k.rows.key(u), k.cols.key(v)) == (13, 25)
    assert power[u, v] == 2
    # Supply sums per column key, one trit per key. No length-4**250 vector.
    y = power.apply_bins(np.arange(3**9) % 3)
    assert y[u] == 2 and np.count_nonzero(y.values) == 148
    print("Trillionth power on 2**500 rows", power.plan(), "entry", power[u, v],
          "nonzero output keys", np.count_nonzero(y.values))

    a = Hierarchy([1]*101)
    b = Hierarchy([(-2)**k for k in range(101)])
    product = a @ b
    assert product @ a.inverse() == b
    print("Uniform product on 3**100 rows uses", len(product.coefficients), "coefficients")


if __name__ == "__main__":
    main()
