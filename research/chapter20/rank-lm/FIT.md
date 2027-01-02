# What can a low-rank correction recover after training?

**A four-block map plus rank 8 can recover a planted dense map to roundoff. Compressing conventional language-model weights this way was much harder.** At the same weight budget a pure truncated SVD beat the four-block fit in every dense checkpoint. This comparison freezes the coordinates and uses no fine-tuning. The [training experiment](examples/train.py) separately asks what the structured architecture can learn directly.

## Held-out language modeling

The [replay](examples/fit.py) uses the three trained dense width-96 checkpoints, seeds 35, 58 and 81. It replaces the attention and feed-forward projections, preserving embeddings, positions, normalization, biases and readout. Each attention QKV stack uses **one** rank correction across its three outputs. The audit uses the original feature order, no learned rotation and no retraining. Each checkpoint scores the same 55,712 held-out target characters with the training script's evaluation code.

| Approximation | Charged values | Weight error | Error floor | Bits/char | Perplexity | Accuracy |
|---|---:|---:|---:|---:|---:|---:|
| Dense source | 204,929 | 0 | 0 | 2.978 | 7.88 | 39.81% |
| Two groups | 112,769 | .707 | .707 | 3.996 | 15.96 | 21.63% |
| Four groups | 66,689 | .865 | .865 | 4.463 | 22.11 | 16.89% |
| Four groups + rank 4 | 78,209 | .741 | .714 | 4.065 | 16.75 | 22.29% |
| Four groups + rank 8 | 89,729 | .667 | .619 | 3.668 | 12.71 | 26.55% |
| Four groups + rank 16 | 112,769 | .545 | .467 | 3.328 | 10.05 | 32.56% |
| Pure SVD at the rank-8 model's budget | 89,729 | .591 | .591 | 3.294 | 9.81 | 33.70% |

All columns show arithmetic means across seeds, with perplexity averaged separately from bits per character. Weight error is the square root of the ratio of summed squared errors to summed squared weight norms across the ten projection matrices per checkpoint. The pure SVD control charges the two factors of each matrix, absorbing the singular values into one factor. It uses ranks 26 for QKV, 20 for the attention output and 24 for each rectangular feed-forward map. For evaluation it materializes the resulting weights, so this control measures predictive quality and theoretical parameter count only.

At **112,769** values, moving from two groups to four with rank-16 corrections lowered mean perplexity from 15.96 to 10.05. At **89,729** values, each checkpoint's pure SVD error (.589–.592) lay below the lower bound (.619 rounded) for **any** rank-8 correction with this four-group layout. Even finding the global minimum for that layout could not match pure SVD in weight error. A weight error bound alone cannot order language-model quality. Other rotations, groupings and fine-tuning remain open.

## Recovering structured weights from dense exports

In a second test, we trained the rank-8 architecture and kept its small rotation. We exported all projections to dense float32, then supplied those dense matrices, the rotation, four groups and rank 8 to `fit_model`. The original blocks and low-rank factors were hidden. This tests recovery given shared coordinates. It does not infer the rotation from dense checkpoints.

Across seeds 35, 58 and 81 the largest relative projection fit error before casting the new factors to float32 was $1.51\times10^{-7}$ or less. Maximum absolute logit error against the original trained model over the full test split was $4.46\times10^{-5}$. **No predicted character changed** across the three sets of 55,712 positions. Both dense export and refitting contribute rounding error.

~~~python
from wittrank import LanguageModel
from wittrank.fit import fit_model

source, alphabet = LanguageModel.load("dist/r8-35.pt")
fitted, plans = fit_model(source.dense(), 4, 8,
                          basis=source.rotation(), return_fits=True)
print(max(p.relative_error for p in plans.values()))
~~~

A strict numerical witness threshold of $10^{-10}$ discarded valid float32 completions. With that threshold the worst relative weight error for seed 35 after 20 ordinary sweeps reached .0269. We relaxed the rank-tail trigger to $10^{-5}$ to account for export precision, keeping the full error check. The final model comparison is a numerical replay on these weights.

## Fitting and composition

For an $m\times n$ real matrix, the [NumPy implementation](wittrank/fit.py) fits

$$
W \simeq Q_\mathrm{out} (D+UV) Q_\mathrm{in}^\top,
$$

with $g$ free diagonal blocks of size $m/g$ by $n/g$, and factors of shape $m\times r$ and $r\times n$. Each fixed rotation is an optional small orthogonal matrix tensored with an identity. Its group count need not equal $g$. An earlier `wittcommon.local.Local` plan can supply its small `q` directly. Orthogonal changes preserve the Frobenius objective. The representation uses $mn/g+r(m+n)$ unshared parameters plus any rotation storage.

~~~python
import numpy as np
from wittrank.fit import fit, error_floor

rng = np.random.default_rng(35)
w = rng.normal(size=(96, 96))
p = fit(w, groups=4, rank=8)
x = rng.normal(size=96)
print(p.parameters, p.relative_error, error_floor(w, 4, 8))
np.testing.assert_allclose(p @ x, p.dense() @ x, atol=1e-10)
np.testing.assert_allclose((p @ p) @ x, p @ (p @ x), atol=1e-10)
~~~

Multiplication in compatible intermediate coordinates uses

$$
(D+UV)(B+PQ) = DB + U(VB+(VP)Q) + (DP)Q.
$$

This produces another implicit map with the sum of the input factor widths. That cost grows with chain length. Products have no measured fit error. A network nonlinearity generally prevents collapsing adjacent layers in this way.

### Fitting algorithm

Work in fixed coordinates. The diagonal blocks are free, so only the off-diagonal error matters. Start with the observed diagonal blocks. Given $D$, a truncated SVD of $W-D$ minimizes the remaining rank-$r$ approximation error in Frobenius norm. In the SVD coordinates a rank-$r$ map can retain at most the leading $r$ squared singular values of energy, achieved by keeping their singular directions. Given $UV$, copy the diagonal blocks of $W-UV$ into $D$. These two steps cannot raise the objective in exact arithmetic. The program rejects numerical increases. It stops after 20 sweeps, relative error at most $10^{-10}$ or a decrease at most $10^{-10}$ in relative error. A general global optimum remains unproved.

Two shortcuts use the free diagonal blocks.

1. **Two groups.** Truncate the top-right and bottom-left rectangles independently. Write their approximations as $U_1V_2$ and $U_2V_1$ and pad to width $r$. Stack $U_1,U_2$ vertically and concatenate $V_1,V_2$ horizontally. The unwanted diagonal products are absorbed into $D$. Every global rank-$r$ map has rank at most $r$ in each corner, so this attains the exact optimum.
2. **Three or more groups.** Suppose the true off-diagonal entries come from a rank-$r$ matrix $R$. For each group $i$, choose disjoint row and column group sets $I,J$ excluding $i$. If $R_{I,J}$ has rank $r$, then
   $$
   R_{i,i}=W_{i,J} (W_{I,J})^\dagger W_{I,i}.
   $$
   Indeed $R_{I,J}=U_I V_J$ has full inner rank, so $V_J (U_I V_J)^\dagger U_I=I_r$. All terms on the right are observed off-diagonal. The fitter uses the next $\lfloor(g-1)/2\rfloor$ groups cyclically as rows, the remainder as columns. It requires $\sigma_r>10^{-9}\sigma_1$ and any $\sigma_{r+1}\le10^{-5}\sigma_1$. It tries the resulting completion, truncates it and checks actual error. If needed, alternating fits continue. Ill-conditioning or rank deficiency can defeat the shortcut. Set `complete=False` to test plain alternating sweeps.

### A bound independent of the fitting algorithm

For any disjoint row and column group sets $I,J$, $D_{I,J}=0$. The squared approximation error on that rectangle must therefore be at least the sum of squared singular values of $W_{I,J}$ after the first $r$. Sum these bounds over disjoint rectangles. The solver uses the maximum of the sums for individual row strips and individual column strips. Through eight groups it also tests all balanced bipartitions and both cross rectangles for each.

For a uniformly random subset of $k=\lfloor g/2\rfloor$ groups, each off-diagonal entry crosses the partition with probability $p=2k(g-k)/(g(g-1))$. The average squared cross-rectangle error is exactly $p$ times squared off-diagonal error. Hence the mean cross-rectangle **lower bound** divided by $p$ bounds total squared error from below. The implementation takes the strongest bound and converts it to relative Frobenius units. This is a research argument with floating-point singular-value evaluations.

## Synthetic controls

The seeded replay generates standard normal diagonal blocks, a correction $0.2UV/\sqrt8$ with standard normal factors, and a supplied random four-group orthogonal rotation from QR. The noisy variant adds independent Gaussian noise with standard deviation 0.01. The unrelated control contains independent standard normal entries. The pure SVD budget includes storage for the other method's fixed rotation.

| 96 by 96, seed 35 | Block only | One ordinary sweep | Final fit | Error floor | Pure rank 20 |
|---|---:|---:|---:|---:|---:|
| Planted | .328 | .092 | $5.7\times10^{-16}$ | $2.5\times10^{-16}$ | .628 |
| Noisy | .328 | .093 | .0139 | .0130 | .628 |
| Unstructured | .875 | .729 | .704 | .638 | .671 |

Both rectangular planted controls (192 by 96 and 96 by 192) also reconstructed below $10^{-14}$ relative error. Their noisy fits stayed below .015. The equal-budget pure SVD won on both unrelated controls.

## Reproduction

Run from the package directory with the research dependencies installed. The first two commands need no saved checkpoints. The final command uses `dist/shakespeare.txt` and `dist/dense-{35,58,81}.pt` from the dense language-model run. When all three `dist/r8-{35,58,81}.pt` exports exist, the last command also tests repacking.

~~~sh
python3 -B -m unittest discover -s tests -p test_fit.py
python3 -B -m examples.fit --synthetic-only
python3 -B -m examples.fit
~~~

[Independent numerical checks](tests/test_fit.py) cover rectangular completion, optimal two-corner fits, bounds through nine groups, implicit products, scale extremes, an optional prior learned basis and a planted Transformer round trip with nonzero corrections and biases. Numerical runs used Python 3.12.13 and NumPy 2.5.4, on the assignment based at 4139cae1322ade352f797564576cad01268fa247. No Lean formalization.
