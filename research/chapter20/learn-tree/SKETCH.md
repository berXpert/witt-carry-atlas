# Recovering a hidden tree from selected matrix entries

**The million-wide example works even after shuffling the channels.** Given only a width and a function to read selected entries, we recovered both the depth and the partitions in three trials. The fitted model stores 168 MiB of coefficients and an 8 MiB permutation. A variant with separately shuffled input and output channels requires one more 8 MiB permutation.

The prior experiment generated the factors in a known order. Here the solver sees the relabeled matrix only through entry queries. It assumes a square balanced binary hierarchy with dense diagonal leaves of common size and generic rank-one interactions in both directions between siblings. The hidden partition need not follow the supplied coordinate order. This is a controlled experiment on structured operators. Dense language-model weights call for a different approximation method.

## Using the solver

The [implementation](witthier/sketch.py) takes a callback `entries(i,j)` for broadcastable NumPy index arrays. The result must have their broadcast shape and real finite values. The following small example uses a dense array to demonstrate the interface. At large widths use a physical or computational source of individual entries.

~~~python
import numpy as np
import torch
from witthier.sketch import discover_axes, fit_entries

rng = np.random.default_rng(35)
w = rng.normal(size=(16,16))
for a,b in [(0,8),(8,0)]:
    w[a:a+8,b:b+8] = np.outer(rng.normal(size=8),rng.normal(size=8))
labels = rng.permutation(16)
shuffled = w[np.ix_(labels,labels)]
model = fit_entries(lambda i,j:shuffled[i,j],16,leaf=None)
x = torch.randn(16)
torch.testing.assert_close(model(x),torch.tensor(shuffled,dtype=x.dtype) @ x)

two_axes = shuffled[:,rng.permutation(16)]
def entries(i,j):
    return two_axes[i,j]
rows,cols,leaf = discover_axes(entries,16)
model = fit_entries(entries,16,leaf,order=rows,columns=cols)
torch.testing.assert_close(model(x),torch.tensor(two_axes,dtype=x.dtype) @ x)
~~~

If the common leaf size is given, `discover_order(entries,width,leaf)` infers just the permutation. `discover_partition(entries,width)` infers both. The default `fit_entries` leaf size is eight. Use `leaf=None` for automatic depth. The result contains a trainable `witttree.TreeProjection` and one or two index buffers. It gathers input coordinates and scatters the output back to the original labels. The entry search itself is offline.

## Why the split is visible

Consider any parent with $m$ channels. Among three distinct pivot rows, some pair $a,b$ lies in the same child. For every column $j$ in the opposite child, the directed rectangle has entries $u_i v_j$. Consequently

$$
A_{aj}/A_{bj}=u_a/u_b
$$

on that entire half. In the other direction the column ratio $A_{ja}/A_{jb}$ is constant there too, possibly at a different value. Under the nondegeneracy conditions below, intersecting the two clusters identifies exactly the opposite child. Apply the same rule inside each of the new nodes.

For an exact nonzero rank-one model the repeated ratio occupies half the sorted list. At least one of the two central order statistics hits it. The code uses partial selection and a relative tolerance of $10^{-6}$ for float32 roundoff. It checks for precisely half the labels and excludes the two pivots themselves. Two joint zeros are allowed as matching observations. If every node at a level rejects the next split, automatic depth stops. Depth also stops when the proposed children would have size below two or unequal sizes. A missing root split or disagreement about depth raises an error.

**Independent permutations.** The shared-order rule failed all three separately shuffled controls at width 512. In the second solver, among five pivot rows some three share a half. Two repeated ratios with the same anchor identify the corresponding opposite columns. Repeat on the transpose to identify the row groups. Orient the resulting split so the anchor row lies opposite its detected column group, then check that the transposed anchor agrees. At size four a single pair suffices in each direction. The result permits arbitrary swaps of the two paired children at each split and arbitrary permutations within leaves.

**Identifiability.** This argument assumes the true opposite half is the only qualifying repeated cluster for same-child pivots and different-child pivots do not generate a qualifying cluster. For generic independent continuous factors, smaller sibling rectangles can give shorter clusters. Their sizes are at most $m/4$, and matching distinct ratios accidentally requires special algebraic coincidences. Dense leaves must have no further identifiable split. This is a conditional research argument with finite numerical checks. It does not certify every entry or the rank of a supplied matrix. Exact zeros, repeated directions, a weak pivot or measurement noise can break it. A common unsupported level can also be mistaken for a leaf. Verify the inferred operator on independent data before relying on it.

**Fitting.** For each directed rectangle sample its first row, choose a largest-magnitude entry and query the associated column. A rank-one rectangle equals the outer product of this column and row divided by the pivot. The implementation rejects zero pivot rows. Copy all diagonal leaves. For $n$ channels, $L$ splits and leaf size $b$, fitting takes $n(2L+b)$ scalar requests, counting repeats. Common-order discovery takes $6nL$ requests when depth is known. Inferring the depth adds a final rejected pass of $6n$ in these examples. Independent-axis discovery uses $10n(L+1)$ here. With bounded leaf size, the requests and coefficients grow as $O(n\log n)$. Each split processes one level at a time. The callback must support random entry access. A matrix-vector product interface alone does not supply this operation cheaply.

## Measurements

We followed the previous `rank-tree/examples/large.py` initialization. PyTorch seeds 35, 58 and 81 generate random dense leaves of size eight, random input factors, and nonzero normal output factors scaled by the inverse square root of the number of levels. An independent NumPy permutation seeded with the seed plus 1,000 shuffles the channels. A further independent shuffle with seed plus 3,000 changes the input order for the two-axis experiment.

The test harness has a hidden reference model. For requested entries it finds the first divergent bit of the two true leaf IDs and multiplies the corresponding two factor entries, or reads a diagonal leaf. The solver receives only the callback. At width 512 we also checked the entire oracle against the previous library's explicit weight. Larger runs never constructed a dense matrix.

### Inferring a common order and depth

| Width | Non-root groups found per seed | Discovery time | Fit time | Matvec | Maximum relative output error |
|---:|---:|---:|---:|---:|---:|
| 512 | 126 / 126 | 2.63 ms | 1.04 ms | 0.108 ms | 2.91e−7 |
| 4,096 | 1,022 / 1,022 | 10.77 ms | 3.11 ms | 0.220 ms | 2.47e−7 |
| 65,536 | 16,382 / 16,382 | 177.76 ms | 46.50 ms | 1.72 ms | 2.40e−7 |
| 1,048,576 | 262,142 / 262,142 | 3.659 s | 0.966 s | 31.01 ms | 3.32e−7 |

A detected group counts as correct if all its members belong to a single true group of the same size. At each scale we recovered every partition, including the leaves, and inferred the correct depth for each seed. Retaining the shuffled order matched zero groups in the million-wide runs. For five new Gaussian inputs per seed, errors are the Euclidean norm of the full output difference divided by the reference output norm. Entries from the original model's matrix-vector implementation never enter discovery. Neither discovery nor fitting uses the held-out vectors.

### What changes at one million channels?

| Solver | Scalar requests including fit | Fraction of dense matrix | Discovery | Fit | Matvec | Stored model |
|---|---:|---:|---:|---:|---:|---:|
| [Known leaf size](results/sketch.json) | 150,994,944 | 0.01373% | 3.354 s | 0.967 s | 30.91 ms | 176 MiB |
| [Unknown depth](results/sketch-inferred.json) | 157,286,400 | 0.01431% | 3.659 s | 0.966 s | 31.01 ms | 176 MiB |
| [Separate orders, unknown depth](results/sketch-axes.json) | 232,783,872 | 0.02117% | 8.545 s | 1.010 s | 31.76 ms | 184 MiB |

The two-axis solver found all 262,142 groups on each axis at the largest scale in every trial. The worst of its 15 held-out products had relative error below $7\times10^{-7}$. A float32 dense matrix would occupy 4 TiB. Including the index buffer, the inferred common-order model is about **23,831 times smaller**. The 168 MiB shared coefficient count excludes the index. The full benchmark process, including hidden reference, oracle copies, working memory and runtime, peaked at 1.46 GiB for automatic common depth and 1.49 GiB for separate orders, from macOS process high-water marks.

Wall times are medians over three seeds on Apple silicon with one PyTorch CPU thread. Each matvec measurement is a median of nine calls following one warmup. Timings include the entry queries but exclude construction of the hidden reference and its oracle. The original internal-order matvec took 28.27 ms in the automatic common-order run. Some other work on the host overlapped these experiments, particularly the independent-axis run. Treat timings as approximate. The large dense alternative was never timed.

### Failure controls at width 512

Fitting the shared-order shuffled weights directly in their supplied order produced mean relative Frobenius error **0.9151** with one rank per level. The earlier TreeSVD optimum under the same total rank budget with flexible levels still gave **0.9016**. After inferring the common partition the relative Frobenius error on the 245,341 to 245,434 entries never queried during discovery or fitting was below **6.3e−8** on each seed. Separate row and column shuffles raised the old optimally allocated error to 0.9335 on average.

Both algorithms rejected independent Gaussian matrices and matrices perturbed by Gaussian noise of 0.1% relative Frobenius norm on the three controls. This sensitivity is important when considering empirical weights. Selected-entry recovery is useful where the low-rank relationships are exact to numerical precision. Approximate weight compression requires additional assumptions or a different estimator.

## Replay

Assignment base `4139cae1322ade352f797564576cad01268fa247`, prior library `witttree` 0.1.0 from `3c074ddab8530bd591bc597856fec50a51579f47`. Python 3.12.13, NumPy 2.5.4, PyTorch 2.14.1. Run from the package directory with Python assertions enabled. The [benchmark](examples/sketch.py) uses the Unix resource module for memory reporting.

~~~sh
.venv/bin/python -B -m unittest discover -s tests -p test_sketch.py -v
.venv/bin/python -B -m examples.sketch
.venv/bin/python -B -m examples.sketch --infer
.venv/bin/python -B -m examples.sketch --axes
~~~

The [six tests](tests/test_sketch.py) cover independent dense construction, unqueried entries, explicit and inferred layouts, channel pairing, query counts, gradients, state reloads, inconsistent depths, malformed callbacks and failure controls.
