# Fitting a hierarchy to an existing matrix

A fixed binary hierarchy gives us a useful guarantee. Given a rank budget for one weight, we can **choose the best allocation over all sibling levels** for Frobenius error. On three dense Transformer checkpoints this improved mean perplexity over an even split. The earlier flat correction still did better at the same storage. On matrices with very local interactions, the hierarchy can outperform every flat correction at that budget.

## Using the fitter

~~~python
import torch
from witttree.fit import TreeSVD, fit_projection

w = torch.randn(3 * 96, 96)  # stacked query, key and value weights
profile = TreeSVD(w, groups=8, parts=3)
for budget in (0, 4, 8):
    print(profile.ranks(budget), profile.relative_error(budget))
projection = profile.project(8)
x = torch.randn(2, 32, 96)
query = projection(x, 0, 1)
keys_and_values = projection(x, 1, 3)

# One-shot conversion and an explicit allocation for comparison
automatic = fit_projection(w, 8, 8, parts=3)
fixed = fit_projection(w, 8, {2: 3, 4: 3, 8: 2}, parts=3)
~~~

The [fitter](witttree/fit.py) needs the dense input weight and performs offline SVDs on the CPU in float64. Keep a profile to try many budgets or discard it after conversion. The resulting PyTorch module holds trainable factors and leaf blocks in the original dtype and device. It runs without the dense source. The reported relative error is for the SVD solution before storage roundoff. Bias can be copied separately. Input and output widths per part must be divisible by the same power of two, at least two.

## Why the allocation is optimal

Write $m=p o$ for the stacked output dimension, $p$ for the number of parts and $n$ for the input dimension. Fix the coordinates and $g$ leaf groups. Copy the $g$ diagonal leaf blocks exactly. Each off-diagonal entry belongs to one directed interaction at the first binary split separating its input and output leaves. At depth $\log_2 h$, output child $j$ reads the sibling input $j\mathbin{\mathrm{xor}}1$. Stack that child's output rows across all parts into a single $m/h$ by $n/h$ matrix $A_{hj}$, sharing the input factor across QKV.

For a given level $h\in\{2,4,\ldots,g\}$, all $h$ directions have independent factors of the same width $r_h$. Their supports are disjoint from one another and from every other level. By the truncated SVD formula, the least possible squared residual is

$$
\sum_h\sum_{j=0}^{h-1}\sum_{k>r_h}\sigma_k(A_{hj})^2.
$$

Parameter count excluding bias is $mn/g + (m+n)\sum_h r_h$. At any level an extra unit of rank costs $h(m/h+n/h)=m+n$ scalars. The benefit of unit $k$ at level $h$ is

$$
\Delta_{hk}=\sum_j \sigma_k(A_{hj})^2.
$$

The benefits decrease weakly with $k$. Sort all benefits from largest to smallest, keeping earlier indices first on ties. The first $B$ terms therefore form legal prefixes at every level. No other choice of $B$ terms saves more error. Ties across levels favor the coarser level. The code caps $B$ at $\sum_h\min(m,n)/h$ and will spend up to that cap even on zero gains.

The argument is specific to a fixed partition, level-wise ranks and squared weight error. An overlapping global factor (level 1) breaks the disjointness. A change of basis, unequal ranks within a level, reallocating across matrices or optimizing task loss requires a separate argument. This is a mathematical derivation with finite numerical checks and no Lean proof.

## When can each family win?

Two examples use 64 by 64 weights, eight leaves and a budget of one. Both representations store 640 parameters.

* **Adjacent pairs.** Set $W_{8j,8(j\mathbin{\mathrm{xor}}1)}=1$ for $0\le j<8$ with all other entries zero. Rank one on level 8 recovers the entire matrix. Restrict to even row groups and odd column groups, then reverse the roles. Each of these disjoint rectangles has four singular values of one. A flat rank-one correction can capture at most one in each, and diagonal blocks contribute nothing there. Every flat fit has relative error at least $\sqrt{6/8}=0.8660$. The old fitter achieved 0.9354.
* **One shared direction.** A matrix of ones has an exact flat rank-one representation. In the hierarchy all three sibling levels are necessary. Rank one at the coarsest level and the exact leaves leave $1/4+1/8$ of squared energy uncovered, giving optimal relative error $\sqrt{3/8}=0.6124$ at this budget.

[The synthetic replay](examples/fit.py) also plants independent Gaussian factors at levels 2, 4 and 8 with ranks 3, 2 and 1. With seed 35 a budget of six recovered this allocation and gave relative error below $3\times10^{-15}$ for 192 by 96, 96 by 192 and stacked 288 by 96 QKV matrices. The previous flat fitter achieved 0.527, 0.549 and 0.515. These are measured flat fits. Only the adjacent-pairs example gives a positive lower bound here.

## Dense Transformer compression

We froze the earlier width-96 dense Tiny Shakespeare checkpoints, seeds 35, 58 and 81, and replaced all ten projection weights in their original coordinates. All biases and other parameters were kept. The rank budgets are per projection, with each QKV stack counted once. **Flat** uses the previous `wittrank.fit_model` defaults. **Even** distributes the budget equally across sibling levels, assigning remainders to coarser levels. **Chosen** uses the SVD allocator independently on each weight. The mixed layout uses the earlier fixed allocation in [the training benchmark](examples/train.py), with rank 20 in decoder self-attention and decoder feed-forward projections and zero elsewhere.

| Groups and budget | Fit | Model parameters | Weight error | Mean test PPL | PPL for seeds 35 / 58 / 81 |
|---|---|---:|---:|---:|---|
| Dense source | Original | 204,929 | 0 | 7.877 | 7.914 / 7.821 / 7.896 |
| 2, rank 8 | Flat or chosen | 135,809 | .5051 | 10.123 | 9.786 / 10.335 / 10.249 |
| 4, rank 8 | Flat | 89,729 | .6672 | 12.711 | 12.351 / 12.675 / 13.107 |
| 4, rank 8 | Even | 89,729 | .6896 | 14.274 | 14.377 / 14.355 / 14.089 |
| 4, rank 8 | Chosen | 89,729 | .6861 | 13.671 | 13.617 / 13.388 / 14.007 |
| 8, rank 8 | Flat | 66,689 | .7373 | 14.757 | 14.258 / 14.448 / 15.566 |
| 8, rank 8 | Even | 66,689 | .7712 | 17.115 | 16.069 / 17.514 / 17.760 |
| 8, rank 8 | Chosen | 66,689 | .7665 | 16.792 | 15.865 / 16.699 / 17.813 |
| Mixed | Flat | 89,729 | .6650 | 9.220 | 9.087 / 9.350 / 9.222 |
| Mixed | Even | 89,729 | .6735 | 9.921 | 9.927 / 10.051 / 9.785 |
| Mixed | Chosen | 89,729 | .6713 | 9.874 | 9.864 / 9.833 / 9.924 |

Weight error is the square root of total squared residual over total squared weight norm across the ten matrices, averaged over seeds. Perplexity uses 55,712 test characters per checkpoint, with arithmetic means over seeds. Lower is better for both. All scores are immediate post-conversion measurements without fine-tuning.

At two groups the flat solver already fits the two corners independently. At four and eight groups, even the **best** sibling allocation by weight error left more error than the flat solver. For seed 81, the chosen ranks made test perplexity slightly worse than even ranks on the eight-group and mixed layouts. A smaller matrix residual alone cannot guarantee better predictions. Training a structured model directly is a different experiment.

## Reproduction

Run from the `rank-tree` package directory in the project environment. The final command needs the previous rank-lm `dense-{35,58,81}.pt` checkpoints and the pinned corpus at `dist/shakespeare.txt`.

~~~sh
.venv/bin/python -B -m unittest discover -s tests -p test_fit.py
.venv/bin/python -B -m examples.fit
.venv/bin/python -B -m examples.fit --checkpoints ../../../../witt-vela-rank-lm/research/chapter20/rank-lm/dist
~~~

The [tests](tests/test_fit.py) enumerate every legal rank allocation for four small matrices, compare independent PyTorch singular tails and actual errors, check split QKV application and verify gradients, dtype, ties and scale extremes. The replay used Python 3.12.13, PyTorch 2.14.1, NumPy 2.5.4 and wittrank 0.1.0 on the assignment based at `4139cae1322ade352f797564576cad01268fa247`.

## Recovery with 300 additional updates

We reran the old mixed-layout recovery alongside the two tree fits. All three models started from the same dense checkpoint per seed. Every run fine-tuned all 89,729 parameters for 300 AdamW steps of 16 windows × 32 targets, with a fresh optimizer, weight decay 0.01 and gradient norm clipped to 1. The learning rate warmed up for 50 steps to 0.001 and decayed by cosine to 0.0001. Each matched triplet saw the same 153,600 training targets sampled with generator seed $8000 + s$. We scored the final update in every case.

| Fit | Mean test PPL before | Mean validation PPL after | Mean test PPL after | Test PPL after for 35 / 58 / 81 | Test accuracy |
|---|---:|---:|---:|---|---:|
| Flat | 9.220 | 7.636 | 7.9088 | 7.8847 / 7.8770 / 7.9647 | 39.50% |
| Even | 9.921 | 7.701 | 7.9688 | 7.9468 / 7.9620 / 7.9975 | 39.24% |
| Chosen | 9.874 | 7.697 | 7.9603 | 7.9330 / 7.9593 / 7.9887 | 39.26% |

The chosen fits consistently assigned 13 of 20 QKV ranks to the coarsest split in decoder self-attention, and 13 or 14 for its output. After recovery they beat even ranks by 0.0084 mean test perplexity and trailed the flat fits by 0.0515. Both orderings held on all three seeds. The differences are small, and three seeds provide limited evidence about other runs. All three rerun flat test metrics matched the earlier recovered checkpoints exactly. All nine new checkpoints reproduced their test results after reloading.

[The replay](examples/recover.py) requires the previous dense, jointFixed and recovered checkpoint files. It writes [per-seed scores and allocations](results/recovery.json) and local checkpoints under `dist/`.

~~~sh
.venv/bin/python -B -m examples.recover --checkpoints ../../../../witt-vela-rank-lm/research/chapter20/rank-lm/dist
.venv/bin/python -B -m unittest discover -s tests -p test_recovery.py
~~~

Use the [per-projection loader](witttree/recovery.py) for both tree fits and the old loader for the flat fit.

~~~python
from witttree.recovery import RecoveredLM
from wittrank import LanguageModel

chosen, alphabet = RecoveredLM.load("dist/fit-chosen-35.pt")
even, _ = RecoveredLM.load("dist/fit-even-35.pt")
flat, _ = LanguageModel.load("dist/fit-flat-35.pt")
print(chosen.layout)
~~~
