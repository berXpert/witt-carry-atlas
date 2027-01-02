# When a repeated coordinate can be removed during training

**Exact signed copies can share a calculation, but none occurred in the previous nanochat checkpoints.** The [census](results/orbit-census.json) found zero removable copies among 62,880 latent-coordinate observations in 468 factorized layers across 13 files. No coordinate had both factors zero. Median scan time per model was 40.64 ms. The counts include related checkpoints and a recalibrated export. This detector has no demonstrated speed benefit on those ordinary models.

In a controlled four-copy regression, representing each distinct pair only once reduced the factor product work by 75% and the measured mean FP32 update time by a factor of 2.38. After 48 updates, the worst relative output discrepancy from the redundant version was 5.01 × 10⁻⁷, compared with 44–45% for a naive reduction. These are synthetic positive controls.

[Library](wittstep/orbits.py) · [Tests](tests/test_orbits.py) · [Experiment](examples/orbit.py) · [Record audit](examples/orbit_report.py)

## The symmetry and its limits

Write an affine map as a bias plus the sum of terms `uⱼ (dⱼ x)`, where u is a column of the output factor and d is a row of the input factor. For an orbit of n coordinates suppose

~~~text
dⱼ = sⱼ d,    uⱼ = sⱼ u,    sⱼ ∈ {−1, +1}.
~~~

The orbit contributes `n u (d x)`. The compact forward evaluates the two narrow products once per representative and scales the hidden activation by n. The gradient back to the previous layer includes all n contributions. For a scalar loss on the output, each independent full-width copy receives the representative gradient multiplied by its own sign. The gradient of the compact, shared parameter is **n times** the representative gradient. Divide it by n before optimizing. This division applies to both factors, and leaves the bias and other parameters alone.

For the correct global clipping coefficient, include n copies of the squared norm of each representative gradient. Equivalently, for a compact accumulated gradient G, add `||G||² / n` to the squared global norm. The implementation takes the vector norm of G divided by the square root of n. It applies the usual norm cap with the PyTorch denominator offset 10⁻⁶. These rules must operate on the entire model being clipped.

For AdamW, first moments must have the same signs as the parameters. Second moments and any AMSGrad maxima must be equal across copies. Time, learning rate, betas, epsilon and weight decay must match within each orbit. A sign change commutes with weight decay, the first-moment recursion and the final update. The squared gradient and second moments ignore the sign. The logical clipping coefficient is also identical. Thus one step preserves the symmetry in real arithmetic, and induction covers any number of paired updates under these assumptions.

The [detector](wittstep/orbits.py) groups the concatenated input row, output column and signed first moments. It chooses a canonical sign using the first element of maximum absolute magnitude, appends the unsigned second moments, normalizes both signs of zero and requires exact byte equality of finite rows. A one-sided sign change in a nonzero pair or a mismatched moment prevents a merge. Merely matching the output on calibration data is insufficient. Even unrelated hidden features with zero output columns may have different first updates.

**Floating-point limitation.** In a test setup, two nominally duplicate FP64 gradients differed by 1.73 × 10⁻¹⁸ after a GEMM. Their first and second moments differed even though their parameters still matched exactly. The detector correctly declined that merge. The warm-state test constructs an exactly symmetric fixture by copying gradients in the setup step. It then independently trains the expanded and compact models for 17 steps, checking gradients, moments, clipping and parameter reconstruction. No synchronization is applied during that rollout.

## Controlled evidence

**Synthetic affine operator.** Use ranks 96 and 384 with 384 inputs and 1,536 outputs. Draw independent normal factors scaled by the reciprocal square roots of input width and rank. Repeat them four times with alternating signs, dividing the output columns by four. This makes a redundant trainable model with the same initial product as the original. The naive control simply optimizes the original factors. The compact control keeps one trainable column at the smaller scale, the multiplicity in the forward and the per-copy gradient rule. Each compact arm has 185,856 parameters, versus 738,816 in the redundant model. At batch 256 each full forward needs 188,743,680 factor multiply-accumulates, versus 47,185,920 compact, excluding bias and activation scaling.

Use synthetic seeds 35, 58 and 81 offset by 90,000. For each dtype, draw a fixed independent 32-input probe, then a timing input and 48 fresh minibatches of 256 random inputs and targets. Train with AdamW at 0.0003, default betas and decay, MSE and a norm cap of 0.025. Include the input gradient in backpropagation and clip model parameters only. Compare on the probe before training and after 1, 8, 24 and 48 updates using Frobenius norm relative to the redundant model.

| Storage | Model | Median forward ms | Mean step ms | Worst final relative gap |
|---|---|---:|---:|---:|
| FP32 | Redundant | 0.699 | 7.789 | reference |
| FP32 | Compact, per-copy updates | 0.283 | 3.271 | 5.01 × 10⁻⁷ |
| FP32 | Naive compact | 0.242 | 2.977 | 0.454 |
| FP64 | Redundant | 3.051 | 23.194 | reference |
| FP64 | Compact, per-copy updates | 1.065 | 7.153 | 1.20 × 10⁻¹⁵ |
| FP64 | Naive compact | 0.947 | 7.221 | 0.458 |

**Artificially widened nanochat.** Starting from each previous half-share checkpoint for seeds 35, 58 and 81, create an extra negative copy of every latent coordinate, halving both output columns. This expands the rank already present and makes a controlled paired reference. The expanded model has 12,554,750 trainable coefficients and the recovered model has 7,270,910. These savings only undo the duplication we introduced. A separate conventional 12,583,166-parameter dense nanochat serves as a timing reference. It starts at the dense prefix checkpoint and has no trajectory-equivalence claim.

All three arms use the same 24 newly drawn training minibatches of four 127-input windows from the historical 1,024-token BPE Tiny Shakespeare experiment. Predict the last 64 tokens. Initialize fresh AdamW at 0.0001 with weight decay 0.01 and clip at 1. Use seed + 88,000 for training, + 89,000 for a separate fixed probe on training text. Check logits at steps 0, 1, 4, 8, 16 and 24. In the ordinary compact mode, initial logits matched those of the source before widening exactly. The comparison below targets the new widened reference.

| Seed | Initial relative gap | After 24 steps | Changed top predictions at step 24, out of 256 |
|---|---:|---:|---:|
| 35 | 2.59 × 10⁻⁷ | 2.34 × 10⁻⁶ | 0 |
| 58 | 2.27 × 10⁻⁷ | 3.07 × 10⁻⁷ | 0 |
| 81 | 2.28 × 10⁻⁷ | 0.002399 | 2 |

The optional `ordered=True` experiment keeps the original contracted rank width when forming the output and the gradient back to the input. Its first-order custom backward uses representative widths for the other four products and restores the logical order for the clipping norm. This reduces factor multiply-accumulates over a forward and backward by one third for pairs of copies, compared with one half for fully compact execution. The ordered version still changes matrix shapes. Its worst final relative gap was 0.002791. Restoring those two summations alone failed to restore the trajectory bitwise.

| Timing run | Shape | Median forward ms | Mean update ms |
|---|---|---:|---:|
| Compact | Expanded reference | 71.94 | 269.19 |
| Compact | Reduced model | 55.43 | 198.86 |
| Compact | Dense timing control | 69.21 | 258.06 |
| Ordered | Expanded reference | 94.81 | 359.86 |
| Ordered | Reduced model | 115.96 | 327.12 |
| Ordered | Dense timing control | 99.09 | 326.79 |

Measurements used one PyTorch thread on Apple M1 Pro with other work sharing the host. The two timing runs took place under different loads. Compare within a run. Execution order rotates across arms for every forward and step. The synthetic and nanochat tests retain 18 and 12 measured forwards after six and three warmups respectively. The step means include all updates, backward, clipping, moment creation and optimizer work. Each table reports the median across the three seed-level statistics. Conversion and scoring are excluded. Median setup time for the copy and conversion of the widened model was 0.098 seconds in the compact run. Parameter counts exclude the count, index and sign buffers, temporary workspaces and copies. Ordered mode materializes some full-width intermediates.


## Using the library

Call `find_orbits(layer, optimizer)` on a CPU float32 or float64 `wittalgebra.observe.IOProjection` to inspect the number of removable coordinates in `.removed`. Omit the optimizer only at a fresh restart. The detector checks equality in the supplied representation, so the parameter-only census is an upper bound on opportunities with optimizer history. When there are no matches, keep the original model. Otherwise, the following pattern creates a new model and a new optimizer with the old state.

~~~text
from wittstep.orbits import fold_orbits, orbit_clip_, expand_orbits

optimizer.zero_grad(set_to_none=True)
compact, opt, plans = fold_orbits(model, optimizer)
for x, target in batches:
    opt.zero_grad(set_to_none=True)
    loss_fn(compact(x), target).backward()
    orbit_clip_(compact, 1.0)
    opt.step()

opt.zero_grad(set_to_none=True)
restored, restored_opt = expand_orbits(compact, opt)
~~~

Call `orbit_clip_` exactly once after all gradient accumulation and before each update, including when clipping is disabled. With no cap argument it performs the required division and returns the logical gradient norm. The ordinary PyTorch clipping function omits the multiplicities. Expand only a model with at least one reduced layer.

Use independent trainable factors, ordinary AdamW and a loss that depends on the projections through their outputs. Direct factor penalties, different masks for each copy, tied parameters, custom hooks, reduced precision and optimizers that couple coordinates fall outside this contract. Rebind schedulers to the new optimizer. Expansion reconstructs a symmetric copy of the compact state. It cannot recover roundoff differences from an independent full-width rollout.

## Replay

The assignment started at `7c91cbed57000bd261484ec819092edbd95a63ec`. The previous trajectory package at `aa396c731b9ae3a7704b0b1c98fc0150144cd70d` supplies the checkpoints. Upstream nanochat is pinned to `92d63d4e8bb4df75c3b71618f31ddde2378b2bcd`. These are experimental checks. The training loop uses AdamW and a small local corpus, outside the official pretraining regime.

From this package, audit the eight saved JSON files with only Python's standard library. The audit checks cohort membership, parameter counts, matched control streams and losses, error bounds and recorded timings.

~~~sh
python3 -B -m examples.orbit_report
~~~

With the package dependencies, Tiny Shakespeare and upstream source installed, put the previous `large-student-{seed}.pt` and `budget-50-{seed}.pt` files in `dist/` for seeds 35, 58, 81, 104, 127 and 150. Add `deploy-35.pt` and `large-prefix-{seed}.pt` for the first three prefix seeds. The experiment overwrites the local orbit records. Rebuilding equivalent checkpoints can change file hashes, and new timings depend on machine load.

~~~sh
export PYTHONPATH=.:dist/upstream NANOCHAT_DTYPE=float32 TOKENIZERS_PARALLELISM=false
export VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
python3 -B -m unittest discover -s tests -p test_orbits.py -v
python3 -B -m examples.orbit
python3 -B -m examples.orbit_report
~~~
