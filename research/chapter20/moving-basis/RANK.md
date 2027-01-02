# Can a running model afford to give up rank?

On three matched Tiny Shakespeare runs, moving capacity between layers was feasible but did not improve the earlier learned initialization. Each transfer run changed the locations of at least 39,936 coefficients by the end of training, preserved the total count exactly and finished **0.049% worse** on mean test perplexity than fixed axes. All three test differences had the same sign. The larger improvement over conventional dense nanochat was already present before introducing dynamic rank moves.

[Library](wittmove/rank.py) · [Benchmark](examples/rankflow.py) · [Checks](tests/test_rank.py) · [Audit](examples/rank_report.py)

## What changed in the stored matrices

A factor pair represents a linear map as a sum of outer products, `W = U D = Σ u_j d_jᵀ`. Cutting one component frees exactly `input + output` coefficients. Distinct projection shapes can trade rank when their sums agree. Here each attention component costs 384 coefficients and each feedforward component costs 960. Biases stay in place.

For each consumed training position, record input x and output loss gradient g. The deletion score for component j is the sum of `((gᵀu_j)(d_jᵀx))²` over positions and batches. This first-order proxy depends on the chosen coordinates and ignores cancellation. For a potential recipient form `G = Σ g xᵀ`. With orthonormal bases A and B for the column spaces of U and Dᵀ, compute

~~~text
Z = (I − A Aᵀ) G (I − B Bᵀ).
~~~

A perturbation δU D + U δD vanishes under this double projection. Thus Z sees part of the gradient unavailable to first-order changes of the present factors. Rank-deficient factors can also move at second order. This score does not predict eventual improvement under AdamW.

* In each cost group choose the recipient with the largest Euclidean norm of its leading usable singular values of Z. Cap by free width and the move size. Span cutoff is the largest singular value times the larger matrix dimension times machine epsilon of the original dtype. The residual cutoff is 10⁻¹⁰ times the Frobenius norm of G.
* Exclude that recipient and find the donor with the smallest mean deletion score among its weakest removable components, capped by move size and minimum rank. Take at most the number of usable new directions. The new D rows are top right singular vectors of Z scaled by the recipient's median row norm, floored at 0.01. Zero U columns keep the receiver's initial contribution zero and let its U gradient activate. The donor deletion changes the function.
* Try each group in turn against the same original logits. Reject nonfinite or excessive relative L2 change and retry with the integer half-size until accepted or empty. This guards only that probe batch, with no bound on the final loss. During a successful edit AdamW keeps each surviving slice of its moments, including AMSGrad maxima, and zeroes new slices. The scalar step and parameter group are inherited, so bias correction uses the existing age.
* `local` reseeds the same donor with its own residual directions. `random` changes only the recipient rule to a seeded draw among eligible alternatives to the donor. `release` picks a donor from the entire group and permanently removes components, skipping the dense G and SVD computations. This last trial uses a larger cap and has a different budget.

## Library use

~~~python
from wittmove.rank import redistribute_ranks_

# After optimizer.step(), using recently consumed training data
optimizer.zero_grad(set_to_none=True)
model.eval()
update = redistribute_ranks_(
    model, optimizer, scalar_loss, calibration_batches,
    lambda m: m(guard_inputs), policy="transfer",
    max_move=8, min_rank=8, max_error=0.02,
)
model.train()
print(update.moves, update.relative_error, update.recycled_scalars)
~~~

Supply a deterministic model, a scalar loss callable as `scalar_loss(model, batch)` with gradients enabled for each factor and a tensor-valued probe. This prototype supports CPU float32 or float64 independent, unsliced `IOProjection` factor pairs called once per forward, and standard PyTorch AdamW. Successful edits install new parameters. Rebuild anything holding old references, including a basis controller after its observation window is consumed. Save the current ranks with checkpoints. The example checks exact logit reload on a small input.

Transfer modes use float64 dense product gradients for scoring. The default `max_gradient_bytes` limit is 256 MiB for this payload only. These 24 maps need 13.5 MiB. Activations, autograd, SVD workspaces and model storage are extra. A CPU divide-and-conquer SVD failed to converge during random recipient seed 58. The library retries with SciPy's `gesvd` solver on a PyTorch linear algebra failure. The test suite forces that path. For larger models a projected or streaming estimator would need separate validation. The release mode avoids this dense gradient buffer.

## Matched comparison

Each row averages character perplexity over seeds 35, 58 and 81. Lower is better. Validation and test each score 55,712 targets per run. The 1,200 updates include a common 300-step dense prefix. The compressed runs begin from the previous activation fit and nonuniform rank allocation. The dense reference uses the upstream nanochat architecture with this study's small configuration, character data and optimizer schedule. These comparisons use the same training windows and update count. Extra intervention computation differs.

| Policy | Final parameters | Validation | Test | Test by seed in order |
|---|---:|---:|---:|---|
| Conventional dense | 1,819,522 | 5.82172 | 6.36135 | 6.32959, 6.32628, 6.42819 |
| Earlier equal-norm factors | 934,018 | 5.81484 | 6.32676 | 6.29831, 6.29311, 6.38884 |
| Earlier learned axes, fixed | 934,018 | 5.77952 | 6.28281 | 6.22954, 6.26668, 6.35220 |
| Local reseeding | 934,018 | 5.78456 | 6.28533 | 6.22152, 6.26816, 6.36632 |
| Transfer | 934,018 | 5.78374 | 6.28588 | 6.23176, 6.27034, 6.35556 |
| Random recipient | 934,018 | 5.78317 | 6.29052 | 6.23095, 6.27828, 6.36231 |
| Basis drift alone | 934,018 | 5.82276 | 6.32554 | 6.29779, 6.26693, 6.41191 |
| Drift then transfer | 934,018 | 5.81970 | 6.32379 | 6.29915, 6.26639, 6.40582 |
| Release, mean final count | 742,786 | 5.84118 | 6.34489 | 6.27225, 6.36301, 6.39942 |

Each transfer run moved 75,264 coefficients cumulatively over 14 moves. Counting only final rank increases gives 53,760, 44,544 and 39,936 respectively. This is a median **4.77%** of the whole model. The worst immediate relative change was 0.649% on the guard and 0.675% on a different training batch. A small local perturbation therefore did not ensure a better trajectory. The first block received four of seven feedforward grants in each run. Residual-based recipient choice beat random recipients on test in two of three seeds. Validation means went the other way. Local reseeding had almost the same mean test result as transfer. These controls weaken the case for a general learning benefit from choosing new destinations.

For the coupled trial, first let the drift controller update coordinates with its normal eight-observation window and 4% threshold. Then run the rank change on the resulting factors and rebuild the controller. The basis changed at 231 of 504 layer opportunities. The coupled mean improved slightly over drift alone but lagged fixed axes. These three reused seeds provide little power to distinguish small effects.

**Releasing rank was more useful when the goal was compression.** The three final sizes were 742,786, 731,266, 754,306. On average this freed 20.47% of the compact model and left 40.82% of dense nanochat's parameter count. Mean test perplexity rose 0.99% relative to fixed axes and remained 0.26% lower than dense. On validation, release scored worse than dense. Dense also won the seed-58 test comparison. The guard rejected 9 proposed deletions before smaller retries. Worst relative changes were 1.96% on the guard and 1.96% on the other training batch. Median cumulative rank-edit time was 2.39 s. The larger compact model was present for much of training, so the final size cannot be used as a training memory estimate.

The seven transfer calls per run took a median total of 4.59 s, including statistics, guard and AdamW edits. The median continuation time was 77.36 s including training, stream replay, edits and extra probe checks. These timings exclude the shared prefix, fit, coordinate initialization and evaluation. The machine had concurrent workloads. Do not turn the historical batch timings into speed ratios.

## Reproduction and limits

Worktree base `7c91cbed57000bd261484ec819092edbd95a63ec`. The [matched reference snapshot](results/rank-history.json) comes from the previous study at `9462e89357bac074861a53244c4ba45698bc9405`, including its archived dense and balanced runs from `57e4e67a1dea2fdb90ee64e08292a82f6f136c6d`. Revision `92d63d4e8bb4df75c3b71618f31ddde2378b2bcd` identifies upstream nanochat. Run from the initialized experiment directory with the same three `dist/initial-300-50-{seed}.pt` files, Tiny Shakespeare and upstream source.

~~~sh
export PYTHONPATH=.:dist/upstream NANOCHAT_DTYPE=float32
export VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1
.venv/bin/python -B -m unittest discover -s tests -p test_rank.py -v
for p in transfer local random coupled
do
    .venv/bin/python -B -m examples.rankflow --policy "$p"
done
.venv/bin/python -B -m examples.rankflow --policy release --cap 24
.venv/bin/python -B -m examples.rank_report
~~~

The audit also runs with plain Python and saved JSON. It checks checkpoint and corpus hashes, training-window digests, initial and final allocations, parameter counts, move arithmetic, timing cutoffs and guard limits. Use `python3 -B -m examples.rank_report --archive /path/to/learn-coords/results` to reconstruct the comparison snapshot. The report compares against the matching results in [the drift study](examples/moving.py) when present.

The initial axes use 12 calibration batches of 16 drawn with seed + 12000. They reproduce the chosen method of the earlier search directly. Continue the first stream (seed + 1000) from step 300 to 900 with AdamW peak learning rate 0.003. Restart AdamW for 300 steps on seed + 8000 with peak 0.001. Both stages use a 40-step warmup, cosine decay to 10%, weight decay 0.01 and norm clipping at 1. Each update uses 16 windows with 32 scored targets apiece. Intervention steps are 400, 500, 600, 700, 800, 1000 and 1100. Each uses the last four already consumed training batches. Recompute gradients on the first two, guard on the third and record an unused-for-selection check on the fourth. This final batch is still training data. No validation or test examples drive the moves.

The floor is rank 8. The audit treats an absent `released_scalars` field in earlier fixed-budget logs as zero. Transfer, random and local cap at 8 components per group per event. The random generator uses the stream seed plus the absolute update index plus 70000. Release caps at 24. Each probe must stay within 2% relative L2 of the full pre-edit logits. All results are finite numerical trials on one dataset and architecture. A fixed-rank fit trained from the same prefix at the final reduced budget would be a useful next control for release.
