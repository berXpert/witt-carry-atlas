# Recovering hidden trees from noisy entries

With **1% additive noise**, the new fit recovered all **254 hidden groups** on each of six width-1,024 matrices. Its mean relative error on clean matrix-vector products was **0.366%**. The exact three-pivot procedure rejected all six at 0.1% noise. Robustness costs additional queries, and a wrong high-level split can corrupt many descendants.

## Use

~~~python
import numpy as np
from witthier.robust import fit_noisy

def compress(matrix):
    n = matrix.shape[0]
    def read(rows, cols):
        return matrix[rows, cols]
    return fit_noisy(read, n, leaf=8, seed=0)
~~~

The callback can generate requested entries directly from an implicit operator. It accepts broadcastable NumPy integer arrays and returns a finite array of real entries in the broadcast shape. The [fitter](witthier/robust.py) queries selected matrix rows and columns. The [benchmark](examples/robust.py) separately keeps a dense ground truth, fixed noisy observations and a Boolean mask of queries to evaluate generalization. These validation arrays limit the scale of this experiment.

This method assumes a square matrix, one permutation shared by rows and columns, one rank per directed sibling interaction and a specified common leaf width of at least eight. The number of leaves must be a power of two. Child orientation and ordering inside leaves are irrelevant. It always proposes an order for ordinary finite data. Validate on unseen values or products before using it. A successful return alone is weak evidence for a hierarchy.

## How the split works

1. In each node sample 16 labels without replacement. Query their full rows and columns within that node. Form three eight-label panels, the first eight, the next eight, and four from each.
2. For each panel enumerate all 119 unordered splits with at least two labels on each side. Score the two cross rectangles by squared singular values beyond the leading one, normalized by residual degrees of freedom. Keep two proposals per panel.
3. For each proposal, a label in one side should have column and row profiles proportional to the corresponding dominant directions in the opposite probes. Compute both residuals for both possible assignments, keep the panel anchors fixed and sort by the cost difference to enforce equal child sizes. Score the resulting cuts using **all 16 probes** and choose the smallest total squared cross-rank residual. Recurse on the two children.
4. Read diagonal leaves directly. In each directed sibling rectangle probe two pilot rows. Choose four columns of greatest observed squared norm and use them to choose four high-energy rows. Estimate the left direction from the columns and the right direction from the rows by SVD. Fit a shared amplitude by least squares over the two samples, counting their intersection twice. The resulting model is an ordinary trainable ordered tree.

In initial trials, two non-overlapping panels failed to recover one pair of leaves per seed even on clean data. Very uneven panel splits could exclude the true cut. The third panel costs no new queries. Sampling the first four rows and columns in each rectangle also produced unstable amplitudes. The pilot selection favors stronger signals. Three additional seeds were evaluated after these changes. The procedures are heuristics, with no recovery guarantee for small signals, adversarial noise, unknown rank, unbalanced children or different row and column permutations.

## Matched benchmark

The planted float32 matrices have width 1,024, eight-channel leaves, seven interaction levels and the same independent random factors as the earlier million-wide example. An external permutation hides the dimensions' original labels. For each seed we add a fixed independent Gaussian noise matrix rescaled to the specified Frobenius norm relative to the clean matrix. Repeated requests observe the same noisy entry. The same normalized noise is scaled across each seed's noise levels. This is aggregate noise relative to the entire matrix. Weak interactions can have much larger local relative noise.

Each held-out product score is the Frobenius norm of the difference over **16 fresh Gaussian vectors**, divided by the norm of the clean outputs on those vectors. The unseen-entry error uses the analogous relative norm restricted to entries never requested in either discovery or fitting. Scores are arithmetic means over seeds 35, 58, 81 and additional seeds 12, 47, 92. The known-order control supplies the true permutation to the same four-sample fitter. Float64 fitted factors were used for the measurement. The API defaults to float32.

| Noise | Exact solver succeeded | Robust, all groups correct | Mean groups correct out of 254 | Product error | Known-order product error | Unseen clean entry error |
|---:|---:|---:|---:|---:|---:|---:|
| 0 | 6/6 | 6/6 | 254 | <0.00001% | <0.00001% | <0.00001% |
| 0.1% | 0/6 | 6/6 | 254 | 0.0360% | 0.0361% | 0.0699% |
| 1% | 0/6 | 6/6 | 254 | 0.3655% | 0.3647% | 0.7022% |
| 5% | 0/6 | 6/6 | 254 | 1.846% | 1.846% | 3.579% |
| 10% | 0/6 | 3/6 | 240.7 | 11.462% | 3.730% | 23.499% |

At 10% noise seed 58 retained 202 groups and product error rose to 28.39%. Seeds 12 and 47 each retained 240 groups. The known-order scores show how much harder the ordering problem became. This is a failure range on these trials, with no universal threshold implied.

**Access cost.** For width $n$, leaf width $b$, depth $L$ and $s$ fitting samples per direction, the robust procedure requests $32nL$ entries during discovery and $n[b+(2+2s)L]$ during fitting. This includes repeats. At $s=4$ the totals are 229,376 and 79,872 requests. At 1% noise, the mean number of distinct coordinates visited was 181,358 of 1,048,576 (17.3%). The exact procedure took 43,008 discovery and 22,528 fit requests when clean, and rejected all noisy cases after 6,144 requests. The noisy procedure uses substantially more small SVDs per node. No million-wide noisy timing is inferred here.

## Replay

From the learn-tree directory on assignment base 4139cae1322ade352f797564576cad01268fa247, with the same dependencies as the exact entry solver, run

~~~sh
.venv/bin/python -B -m unittest discover -s tests -p test_robust.py -v
.venv/bin/python -B -m examples.robust
~~~

The [tests](tests/test_robust.py) use a separate NumPy generator and independently planted directed rank-one rectangles. The [raw scores](results/robust.json) include each seed's group counts per depth, requested and distinct coordinates, products and unseen errors against both clean and noisy targets. This is a finite numerical investigation.
