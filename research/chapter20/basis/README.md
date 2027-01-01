# wittbasis

Discover coordinates in which a structured matrix is cheaper to multiply. A plan supports products, powers, transposes, entry queries and vector actions. It retains the learned representation without retaining the dense input. Inputs can also come from the earlier `wittdiscover` and `wittmatrix` libraries.

[Findings and proofs](FINDINGS.md) · [Benchmark](examples/benchmark.py) · [Raw default timings](defaults.txt) · [Requested single-thread settings](sample.txt) · [Rank replay](examples/spectral.py)

Use Python 3.9+ with NumPy 1.23+. Run `python3 -m pip install .` in this directory or install the locally built wheel. SciPy is only needed for the speed comparisons. Install the benchmark extras with `python3 -m pip install '.[bench]'`.

## Start with a dense array

~~~python
import numpy as np
import wittbasis as wb

i = np.arange(81)
A = (i[:, None]*i % 81)**2 % 11
plan = wb.discover(A)
if plan is not None:
    x = np.linspace(-1, 1, len(A))
    square = plan @ plan
    print(plan.kind, plan.widths, square[32, 58])
    np.testing.assert_allclose(square @ x, A @ (A @ x), atol=1e-9)
    np.testing.assert_allclose(plan.singular_values(),
                               np.linalg.svd(A, compute_uv=False), atol=1e-10)
~~~

The array does not identify its rule. Discovery finds a permutation of addresses and checks the entire symmetry. It groups the addresses into cycles and takes a Fourier transform on each one. Multiplication happens inside small frequency blocks. The plan includes both conversions in `plan @ x`. You can stay in the transformed coordinates between operations.

~~~python
import numpy as np
from wittbasis import discover

a = (np.arange(81)[:, None]*np.arange(81)) % 81
p = discover(a)
u = p.to_basis(np.ones(81))
v = p.apply_basis(p.apply_basis(u))
out = p.from_basis(v).real
np.testing.assert_allclose(out, (p**2) @ np.ones(81), atol=1e-8)
~~~

A cycle plan handles real or complex vectors and batches shaped (n, k). `plan.to_dense()` reconstructs up to ten million cells by default. Evaluate `plan[i,j]` for a single entry. The first lookup caches the small waves for later queries. The product of two cycle plans requires the same permutation. Compatible positive and negative frequency orientations can mix.

## Start with an entry function

~~~python
from wittbasis import probe

n = 3**8
def entry(i, j):
    return ((i*j) % n) % 11

r = probe(entry, n, seed=35)
print(r.fit_queries, r.checked)
if r.plan is not None:
    print(r.plan.status, r.plan.slots, (r.plan**3)[32, 58])
else:
    print(r.reason, r.witness)
~~~

The entry search tries shifts and a short list of affine permutations. It infers every required wave from the source and checks the raw rule on a fresh uniform sample of 512 previously unseen entries. `status="sampled"` means isolated errors may remain. The `seed` is for replay. Omit it for fresh randomness. A user-supplied `budget` covers training and checks. A failed search returns no plan. Use the dense route for exhaustive symmetry checks, or `wb.from_table(f)` when you already know that the rule is $A[i,j]=f[ij\bmod n]$ with $n=3^m$.

## Learn a basis without a known transform

~~~python
import numpy as np
from wittbasis import discover

rng = np.random.default_rng(35)
Q = np.ones((1, 1))
for _ in range(6):
    q, _ = np.linalg.qr(rng.standard_normal((2, 2)))
    Q = np.kron(Q, q)
A = (Q * rng.standard_normal(64)) @ Q.T
p = discover(A)
print(p.kind, p.slots, p.residual)
np.testing.assert_allclose((p**3) @ np.eye(64), A @ A @ A, atol=1e-10)
~~~

Here the unknown local rotations are fitted from the matrix entries. The diagonal spectrum need not factor. The fitter tests all off-diagonal entries after transformation. An accepted fit's `residual` is the relative off-diagonal Frobenius norm. The default tolerance is $10^{-10}$. This route requires a dense real input of side $2^m$ or $3^m$, $m\ge2$. It supports real vectors and batches, and composition with compatible learned bases. Derived operators have no measured fit residual.

## Using previous models

The Python extension works with the 0.1.0 APIs of both earlier packages. No import of either library is required for standalone use. Use `wb.discover(existing_model)` or `wb.from_model(existing_model)`. These read the model's rule directly. They do not call its dense expansion.

~~~python
import numpy as np
import wittdiscover
import wittmatrix
import wittbasis as wb

ids = np.arange(81)
data = ((ids[:, None]*ids % 81)**2 + 5) % 13
r = wittdiscover.discover(data, verify="full", seed=35)
p = wb.discover(r.model)
np.testing.assert_allclose((p @ p.T).to_dense(), data @ data.T, atol=1e-10)

h = wittmatrix.Hierarchy([1]*101)
d = wb.discover(h)
assert d.shape == (3**100, 3**100)
assert (d @ d)[32, 58] == (h @ h)[32, 58]
assert (d**-1)[32, 58] == h.inverse()[32, 58]
~~~

| Existing rule | Converted plan |
|---|---|
| Modular product or unit orbit at a power of three | Cycle Fourier blocks |
| Modular sum or difference | One-cycle Fourier representation |
| Ordered digital comparisons or a characteristic-zero hierarchy | Exact eigenvalues on the constant and contrast spaces |
| Other models | No conversion, returned as `None` |

A sampled model stays marked sampled. For exact integer and rational level profiles, `spectrum` and `multiplicities` describe all directions without listing the leaves. Powers and inverses use scalar operations per level. Finite-field hierarchies are explicitly refused. Modular test **indices** can be used with ordinary real-valued entries. The numerical transforms do not implement arithmetic modulo three.

## Choosing a path

* `discover(a, method="auto")` tries verified cycles first, then learned rotations. Use `"cycles"` or `"rotations"` to request just one dense method. A failed search returns `None`. The input must be a square real array. An arbitrary dense basis is outside the search.
* For cycles, `status="verified"` refers to the discrete symmetry, `"rule"` to a supplied rule, and `"derived"` to a product. The Fourier arithmetic itself uses float64 and complex128. Integer entries above $2^{53}$ in magnitude are declined by the numerical input checks. Singular values are numerical. For exact characteristic-zero rank of an integer modular-product table with $f[0]=0$, use `wb.partner_rank(f)`.
* `slots` counts complex spectral entries for cycles, real spectral and basis entries for rotations, and stored values, indices and radix for levels. Permutations, FFT indexing, cached waves, temporary arrays and object overhead add memory. Slot counts are not byte counts.
* Discovery has a setup cost. Compare a single dense operation, repeated vector applications and fully materialized products separately. See the [actual crossover measurements](FINDINGS.md).
