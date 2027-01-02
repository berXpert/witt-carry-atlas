# Hidden sibling ranks from entry queries

The old selected-entry method recognized rank one from repeated ratios. The new [implementation](wittprobe/entries.py) searches for **deficient sampled cross blocks**. It learns the order and a separate numerical rank for every directed sibling interaction, including opposite directions of one pair. This is the entry-access path. It requires a function that reads requested matrix entries.

In three synthetic trials at width **131,072**, it recovered all **32,766 non-root groups and all 32,766 directed ranks** each time. Only the width, common leaf size eight and rank ceiling four were given. A shared unknown permutation scrambles the two axes. The median number of scalar requests was 97,566,592, or **0.568%** of the dense entry count, including retries and repeated entries. Fifteen fresh full matrix-vector products had worst relative Euclidean error below $6.7\times10^{-7}$.

## Usage

~~~python
import numpy as np
import torch
from wittprobe.entries import fit_ranked

rng = np.random.default_rng(35)
w = rng.normal(size=(32, 32))
w[:16, 16:] = rng.normal(size=(16, 2)) @ rng.normal(size=(2, 16))
w[16:, :16] = rng.normal(size=(16, 3)) @ rng.normal(size=(3, 16))
ids = rng.permutation(32)
w = w[ids][:, ids]
fit = fit_ranked(lambda i, j: w[i, j], 32, leaf=16, max_rank=4)
assert sorted(fit.inferred[2]) == [2, 3]
x = torch.randn(32)
torch.testing.assert_close(fit(x), torch.tensor(w, dtype=x.dtype) @ x)
small = fit.compact()
torch.testing.assert_close(fit(x), small(x))
~~~

The demo uses a small dense matrix to define the callback. For a large operator supply a vectorized callable accepting broadcastable NumPy index arrays. The example generator reads one product of factors or a single leaf value for each requested entry. The solver never sees the generator's hidden labels. It uses NumPy float64 for panels and defaults to PyTorch float32 for the returned model.

* `fit.inferred[h][j]` is the observed rank for output child $j$ reading input child $j$ XOR 1 at the level with $h$ children. Child swaps and within-leaf permutations are arbitrary.
* `fit.requests` counts scalar requests, including duplicates. `fit.attempts[h]` gives the number of random panels tried at each parent.
* `fit.projection` is the earlier trainable `TreeProjection` with each level padded to its maximum observed rank. `fit.compact()` makes an independent trainable copy without that padding. It batches children by rank and stores their destination labels. Use it just after fitting, before any edits to the padded slots.
* If the paired order is known, pass `order=ids_in_tree_order` to skip partition search and estimate just the ranks and factors.

## How it works

Assume balanced binary splits down to a known leaf size $b$, the same ordering for rows and columns and directed ranks bounded by $R<b$. Use $k=R+1$. For each unresolved node of size $m$, sample $2k$ distinct labels uniformly. The probability the sample includes exactly $k$ from each child is

$$
P=\frac{\binom{m/2}{k}^{2}}{\binom{m}{2k}}.
$$

1. Read the $2k$ by $2k$ panel. Enumerate the $\binom{2k-1}{k}$ unordered balanced cuts. On a balanced draw the true split has rank below $k$ in **both** off-diagonal $k$ by $k$ blocks. A determinant bound prefilters candidates. If $s_k\le\tau s_1$, then $|\det W|\le\tau\|W\|_F (\|W\|_F/\sqrt{k-1})^{k-1}$ by the arithmetic-geometric mean inequality on squared singular values. Count singular values greater than $\tau s_1$ and choose the eligible cut of least summed rank. The default $\tau$ is $10^{-6}$.
2. Call the candidate halves $P,Q$. Read their complete rows and columns within this node. For a true member $x$ on the $P$ side, $A[x,Q]$ belongs to the row space of $W=A[P,Q]$, and $A[Q,x]$ belongs to the column space of $A[Q,P]$ if the sampled crosses have full intrinsic rank. Compare the sum of squared residuals for both label assignments. Require a balanced split, correct pivot labels and small total residual.
3. For $W=U S V^T$, with $C$ the columns at $Q$ and $D$ the rows at $P$ of the directed rectangle, use $(C V S^{-1/2})(D^T U S^{-1/2})^T$. This recovers the whole rectangle exactly in exact arithmetic when $W$ has the same rank as that rectangle. Apply the same construction in reverse. Validate a strip pairing every label with one member of its predicted sibling. Failed checks trigger a fresh panel, up to 64 by default.
4. Recurse on the children and query the dense diagonal leaves. During discovery each factor row stays associated with its original label, so deeper permutations preserve all ancestor interactions.

The balancing probability alone does **not** bound the probability of success. Nested low-rank structure can create competing deficient cuts. Full intrinsic span, sufficient numerical conditioning and distinctions between the two sides are additional assumptions. The strip check samples only part of each rectangle. Verify independently on fresh products or entries.

A parent trial uses $4k^2$ scalar requests for the initial panel and at most $(4k+1)m$ more for extension and the strip. All leaves together cost $nb$. The query bound with fixed rank ceiling, leaf width and retry limit is $O(n\log n)$. The hidden panel search is **combinatorial** in the rank ceiling. The implementation limits it to 50,000 cuts per panel (at most $R=8$). The known-order path bypasses this limit and still requires $R<b$. This is a generalization beyond rank one, with explicit limits on rank and access.

## Finite results

The [experiment](examples/entries.py) generates independent Gaussian output factors and uniform input factors in the earlier `TreeProjection`, then applies one unknown common permutation. In the mixed experiment the first three splits have ranks 2, 3 and 4. All remaining directed rectangles independently use a random rank between 1 and 4. The unneeded coefficients of the planted factors are exactly zero. Each trial checks every group and its rank after recovering the mapping back to the planted IDs. For numerical tests, five independent Gaussian vectors per model use a different seed stream.

Medians over seeds 35, 58 and 81, except worst output error. Each matvec timing is the median of nine calls after warmup on Apple silicon, PyTorch float32 and one CPU thread. Some host work overlapped. Fit time includes scalar requests, discovery and padded factor creation, excluding data generation and the optional compaction. The [raw records](results/entries.json) include both timings, counts and errors.

| Width | Groups and directed ranks matched per trial | Requests / dense count | Fit | Padded matvec | Compact matvec | Worst relative output error, either form |
|---:|---:|---:|---:|---:|---:|---:|
| 512 | 126 / 126 | 55.98% | 0.062 s | 0.124 ms | 0.222 ms | 2.72e−7 |
| 4,096 | 1,022 / 1,022 | 11.45% | 0.463 s | 0.348 ms | 0.529 ms | 5.43e−7 |
| 131,072 | 32,766 / 32,766 | 0.568% | 16.46 s | 8.07 ms | 7.40 ms | 6.62e−7 |

At width 131,072, a dense float32 matrix would need 64 GiB. The padded version stores 57 MiB of coefficients plus a 1 MiB permutation. The compact version used **41.36 MiB median** including both the permutation and rank-group indices, about a **1,585-fold** reduction relative to dense. For each nonzero direction it stores two factors costing twice that child's width times its own rank. Smaller widths with many tiny operations saw a latency penalty. The ordered source matvec took 6.99 ms at the largest size. Dense execution was measured only at width 512, where it was far faster (0.009 ms). Storage figures count tensor state, excluding Python object metadata, discovery diagnostics and temporary workspaces. The complete benchmark process including reference, reader and both fits peaked at 798 MiB. No million-wide result is inferred for this mixed-rank method.

At width 512, the solver did not query 195,000–209,078 of the 262,144 entries in the mixed runs. Their maximum relative Frobenius error across seeds was below $2.9\times10^{-7}$. The previous full-weight `TreeSVD` fit in the supplied shuffled order had mean relative Frobenius error **0.848** over all entries with the same level-rank budget as the padded fit. This difference depends on the planted structure. Independent Gaussian matrices, a rank ceiling of three on the mixed cases, and 0.1% RMS additive Gaussian noise all caused rejection in every seed. Increasing the tolerance is no guarantee of robustness.

### Rank stress tests at width 512

| True constant rank | Ceiling | Layout supplied | Leaf | Median fit | Worst relative output error |
|---:|---:|---|---:|---:|---:|
| 2 | 4 | No | 8 | 0.083 s | 2.58e−7 |
| 3 | 4 | No | 8 | 0.064 s | 2.48e−7 |
| 4 | 4 | No | 8 | 0.046 s | 2.02e−6 |
| 6 | 6 | No | 8 | 0.711 s | 1.32e−6 |
| 12 | 12 | Yes | 16 | 0.012 s | 1.55e−6 |

A ceiling well above the actual rank can let more false low-rank panel candidates pass the first filter. This explains why rank two can need more full-panel extensions than rank four. On small matrices total scalar requests with retries can exceed the full entry count even though many distinct entries are never read. This is a practical limitation alongside the combinatorial dependence on the ceiling.

## Replay

Assignment base 4139cae1322ade352f797564576cad01268fa247. Python 3.12.13, NumPy 2.5.4, PyTorch 2.14.1, `witttree` and `witthier` 0.1.0. From the package directory with the study dependencies and Python assertions enabled, run

~~~sh
.venv/bin/python -B -m unittest discover -s tests -p test_entries.py -v
.venv/bin/python -B -m examples.entries
~~~

The [five tests](tests/test_entries.py) use a separate direct matrix generator, verify numerical ranks and predictions on unqueried entries, check a known-order rank-18 example, exercise gradients in both storage formats and cover rejected inputs. This is a conditional reconstruction argument with finite numerical evidence.
