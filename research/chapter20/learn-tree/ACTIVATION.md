# Fitting a hierarchy to layer activations

At the same 69,120 projection coefficients, the mean relative output error of ten dense Transformer projections on held-out inputs fell from **0.4875 to 0.3188**. Each of the 30 individual comparisons improved. Yet the mean relative *weight* error rose from 0.6713 to 1.0141. The fitted weights can act very differently along directions that the original model rarely used. Measuring end-to-end perplexity remains necessary.

## Usage

~~~python
import torch
from witthier.activation import fit_active

# In practice collect x from the layer's training inputs.
x = torch.randn(512, 96)
weight = torch.randn(288, 96)
moment = x.double().T @ x.double() / len(x)
layer = fit_active(weight, 4, 12, moment, parts=3)
query, key, value = layer(x).chunk(3, dim=-1)
~~~

The [fitter](witthier/activation.py) returns a trainable, bias-free `TreeProjection` in the source dtype and device. Copy an existing bias separately. Feed it the uncentered second moment of the inputs. When a hierarchy search permutes input channels, apply that permutation to both axes of the moment. For stacked QKV the same moment is used for all three parts. The offline fit uses dense weights, moments, CPU float64 factorizations and a fixed power-of-two hierarchy. Application uses the usual compact factors.

## What the fit optimizes

For a matrix $W$ and an approximation $A$, let $C=\mathbb E[xx^\top]$ and $H=C+\lambda\mathrm{tr}(C)I/n$, with $n$ input channels. We use $\lambda=0.01$. The loss is

$$
\mathrm{tr}((W-A)H(W-A)^\top)
=\mathbb E\|(W-A)x\|^2 + \lambda\frac{\mathrm{tr}(C)}{n}\|W-A\|_F^2.
$$

The diagonal loading controls regressions on nearly collinear inputs and limits departure from the original weight. Overall scaling of $C$ does not matter. A zero moment falls back to ordinary weight fitting. The code rejects strongly indefinite inputs and corrects small negative eigenvalues from numerical roundoff.

**Starting ranks.** Replace $H$ by its diagonal *leaf blocks*, retaining correlations within a leaf. Factor that block-diagonal matrix as $LL^\top$ by Cholesky. Right multiplication by $L$ mixes columns only within leaves and preserves the rank of every sibling rectangle. The previous `TreeSVD` allocation on $WL$ therefore solves this restricted second-moment problem exactly. Unwhiten the result and compare it with the ordinary weight fit under the full regularized loss. Keep the better starting point and freeze its level ranks.

**Cross-leaf regression.** Fix every rectangle except rows $R$ and columns $J$ of one update. Let $D$ be the full residual on rows $R$ with this rectangle's current approximation set to zero. Stack the affected rows across all parts. Factor $H_{JJ}=BB^\top$. Completing the square, the variable loss for rectangle $Z$ differs from

$$
\left\|Z B - D H_{:,J} B^{-\top}\right\|_F^2
$$

by a constant. Truncate the target on the right to the assigned rank and multiply by $B^{-1}$. For a free leaf skip the truncation. This can recover some effect of other input groups even with zero sibling budget. Each update minimizes the loss for one rectangle with the others fixed. In exact arithmetic each sweep is non-increasing. Full cross-leaf correlation can couple different updates, so this gives no global optimum for arbitrary $C$. Four sweeps visit free leaves then active levels from fine to coarse. A last pass refits free leaves. A zero-rank model needs just one leaf pass. Refactoring restores balanced factors in the original coordinates.

## Validation experiment

The [replay](examples/activation.py) reads the previous width-96 Tiny Shakespeare dense checkpoints for seeds 35, 58 and 81 and their `jointFixed` layouts. The group counts are (8,8,4,4,2) for seed 35 and (8,4,4,8,2) for the others, with module budgets (0,0,20,0,20). These earlier group choices already depended on validation. No new groups were selected here. All seven methods retain identical counts, excluding bias.

For each seed the calibration data are 256 training windows sampled with generator seed $5000+$ seed. The smaller runs use prefixes of that sample. Each window has 32 encoder positions and 32 decoder positions. Validation covers all 55,712 scored positions per side from the prior protocol. The inputs come from **the unmodified dense network**. For cross-attention the fit averages the query, key and value moments. Evaluation keeps their actual distinct inputs. There is no fine-tuning in this comparison.

For each seed we sum squared residuals over all projected outputs and divide by summed squared reference outputs, excluding biases. We report the square root of that ratio, then average across seeds. The weight metric uses the same definition on raw weights. The training column scores all 256 windows even for fits calibrated on a smaller prefix.

| Method | Relative weight error | Training output error | Validation output error |
|---|---:|---:|---:|
| Original weight fit | 0.6713 | 0.4854 | 0.4875 |
| Per-channel second moments only | 0.6753 | 0.4849 | 0.4871 |
| Better of leaf whitening and original fit, no sweeps | 0.6845 | 0.4682 | 0.4709 |
| Full regression, 1 window | 1.3873 | 0.4689 | 0.4728 |
| Full regression, 16 windows | 1.0789 | 0.3231 | 0.3266 |
| Full regression, 256 windows | 1.0141 | 0.3151 | **0.3188** |
| Full regression, 256 windows, reversed moment axes | 0.8956 | 0.6075 | 0.6098 |

Sixteen windows provided most of the improvement. One window hurt seed 35, increasing validation error from 0.4842 to 0.5020. Per-channel weighting alone helped little. Correct cross-channel correlations mattered, and reversing the calibration channel order without changing the weight was worse than the plain fit. On the encoder feed-forward reduction, which has zero sibling rank, mean validation error dropped from 0.8191 to 0.2319 by refitting just the leaf blocks.

These are isolated projections on the original model's input distribution. Earlier compression can change the inputs that reach later layers. A lower reconstruction error here cannot guarantee lower language loss. See [recorded results](results/activation.json) for ranks and errors by seed and layer.

## Reproduction

Run from the learn-tree directory with the versioned local dependencies and corpus in `dist/shakespeare.txt`. This study uses the assignment base `4139cae1322ade352f797564576cad01268fa247`, prior dense models from `b249d1df5fb11008b97d0c00c938408926daefe1` and tree package from `3c074ddab8530bd591bc597856fec50a51579f47`.

~~~sh
.venv/bin/python -B -m unittest discover -s tests -p test_activation.py -v
.venv/bin/python -B -m examples.activation --previous ../../../../witt-vela-rank-lm/research/chapter20/rank-lm
~~~

The [tests](tests/test_activation.py) check a known rank shift, independent augmented least squares for rank zero, loss across sweeps, singular moments, nonfinite inputs, dtype, gradients and random state. The optimization argument is mathematical and the experiments are finite numerical checks.
