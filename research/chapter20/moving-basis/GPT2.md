# What changes when the starting point is pretrained GPT-2?

**A fixed basis was a strong control.** On the final MLP output of
[pretrained GPT-2 small](https://huggingface.co/openai-community/gpt2/tree/607a30d783dfa663caf39e06633721c8d4cfcd7e),
training 246,528 coefficients in the layer's leading singular components gave lower
test perplexity than updating all 2,360,064 coefficients of that same layer.
At a peak learning rate of 0.0001 the difference was 6.1%. In a follow-up at
0.0003 it narrowed to 2.4%. Both rates favored the fixed singular coordinates
over transporting coordinates on the basis of a gradient statistic.

This is one adaptation experiment. The merged model still contains
124,439,808 parameters. The 89.55% saving is in the number of trainable
parameters **of one projection**, and reduces AdamW state for that projection.
The benchmark measures neither full-model training nor inference speed. The
native nanochat benchmark in this directory uses a different model and tokenizer.
Perplexities from the two tasks do not share units.

## Results

Frozen GPT-2 scored 90.66 validation and 85.16 test. Entries below give mean
perplexities over the same three training seeds, lower is better. Time is the
median of three 100-update runs using cached activations, in seconds.
The last column counts committed coordinate changes before the final step
across all three seeds. The pairwise follow-up checks every 5 steps. Other
policies check every 20 steps. The update-100 diagnostic also consumed time but
cannot affect any subsequent training step.

| Peak rate | Starting point and policy | Validation | Test | Train s | Changes before 100 |
|---|---|---:|---:|---:|---:|
| 0.0001 | Dense projection | 71.722 | 67.508 | 7.438 | 0 |
| 0.0001 | Fixed singular factors | 67.302 | 63.38 | 6.502 | 0 |
| 0.0001 | Fixed gradient axes | 85.259 | 79.887 | 5.904 | 0 |
| 0.0001 | Gradient axes, drift | 85.259 | 79.887 | 6.712 | 0 |
| 0.0001 | Gradient axes, periodic | 86.248 | 80.845 | 6.729 | 12 |
| 0.0001 | Singular factors, drift | 78.246 | 73.352 | 6.755 | 9 |
| 0.0001 | Singular factors, scale | 67.826 | 63.844 | 7.042 | 12 |
| 0.0001 | Singular factors, guard | 67.302 | 63.38 | 8.281 | 0 |
| 0.0001 | Singular factors, pairwise | 68.093 | 64.090 | 7.671 | 50 |
| 0.0003 | Dense projection | 51.328 | 49.408 | 7.41 | 0 |
| 0.0003 | Fixed singular factors | 49.508 | 48.228 | 6.067 | 0 |
| 0.0003 | Fixed gradient axes | 71.769 | 67.172 | 6.335 | 0 |
| 0.0003 | Singular factors, drift | 60.259 | 56.913 | 7.671 | 9 |
| 0.0003 | Singular factors, scale | 49.685 | 48.346 | 6.972 | 12 |
| 0.0003 | Singular factors, guard | 49.508 | 48.228 | 9.958 | 0 |
| 0.0003 | Singular factors, pairwise | 49.652 | 48.311 | 3.485 | 50 |

The exact pairwise follow-up used a maximum rotation of 0.08 radians, cutoff
0.08 and no scaling. Both rates gave a smaller loss penalty than full drift.
Pairwise lost to fixed factors on every seed at both rates. These additional
jobs ran at different CPU loads. The 3.485-second run is unsuitable for a
speed comparison.

The strongest fixed controls had test perplexities of 49.20, 49.54 and 49.49
for dense updates and 48.24, 48.18 and 48.27 for singular factors at the higher
rate. This gap is small compared with the effect of changing the learning rate.
The seeds vary the training windows and order. They all use the same evaluation
text. This finite check leaves open the effects of tuning each method, using
more data, or adapting other layers.

### When should the basis move?

Starting from the singular factors, the drift rule evaluates a reduction in a
gradient proxy on alternating batches of the latest eight clipped gradients.
At 0.0001 the rule committed nine changes before the end. Test perplexity worsened
from 63.38 to 73.35. Holding the initial function fixed does not preserve how AdamW
will learn in the new coordinates. The previous one-time gradient axes also
harmed adaptation. This is a direct test of that candidate, with no search
among alternative initializations.

As an exploratory response, `wittmove.gpt2.guarded_update` tests a proposed change
using two disposable AdamW branches on **training-only** data. Starting from the
same post-step parameters and optimizer state, both branches take two trial steps
at the current rate with clipping at 1. One branch first applies the basis change
and transfers its moments. A separate batch scores the two branches. Only a
strict improvement keeps the new coordinates. Both trial paths are discarded.
A rejection restores the original factors, bias and AdamW buffers.

All **24 proposals with training steps left** across the two rates and three
seeds failed the loss test. All six training traces therefore matched the
fixed singular factors exactly. Of six final diagnostics at step 100, one
passed by 0.0000124 nats, with no subsequent updates. That last change altered
test perplexity by 0.000011 through rounding. The guard cost extra time and
prevented adverse moves here. We have no positive evidence here that an
accepted move improves later training.

The guard expects one deterministic `IOProjection` in evaluation mode,
a dedicated AdamW optimizer and a loss callback free of external side effects.
Call `controller.observe()` after clipping, then `optimizer.step()`, then
`guarded_update(controller, layer, loss, support_batches, score_batch)` in place
of `controller.update()`. The returned event distinguishes `proposed` and
`changed`. The empty string in a nonempty list names the root projection.

### What can be cached exactly?

`wittmove.gpt2.ResidualProjection(W, bias, rank=64)` takes a dense CPU matrix
in PyTorch linear layout. For the last GPT-2 MLP we transpose its Conv1D weight
to obtain a 768 by 3,072 matrix. The module uses the top 64 singular values,
splitting their square roots between factors, and freezes the remainder.

```text
W = R + U₀ D₀                     with R frozen
mₜ(x) = Uₜ Dₜ x + bₜ
c = y₀ − m₀(x)
logitsₜ = embedding × LayerNorm(c + mₜ(x))
```

Here x is the input of the final MLP output projection. The residual stream y₀
is its original block output before final normalization. All upstream computation,
the final normalization parameters and the tied output matrix remain frozen.
The constant c therefore includes the skip path and the frozen tail R x.
The dense control uses the same identity with mₜ equal to its entire affine map.
Each run backpropagates through the true final normalization and all 50,257 logits.
A factor update can change W by rank up to 128, since it replaces a rank-64
component with another. The rank-64 designation describes the active component.

Calling `.merged()` gives a standalone dense weight and bias. We loaded the
transpose back into the actual GPT-2 block after the guarded seed-35 run at
0.0001 and replayed **all 4,096 evaluation targets** without the cache. There
were zero changes of the most likely token between the cached merged and full
paths. Maximum absolute logit error was 0.000153. Full-path mean negative log
likelihood differed from the training evaluation by at most 3.13e-7 nats.
This checks deployment on one run. Every run separately checks its merged
projection against the factored update on 128 test targets.

## Protocol and cost

- Base `7c91cbed57000bd261484ec819092edbd95a63ec`. Tiny Shakespeare SHA-256,
  pinned artifacts, software versions and sample hashes are in
  [gpt2-cache.json](results/gpt2-cache.json). We split text 90/5/5 by character
  before applying the checkpoint's own BPE. GPT-2 may have seen related text
  during pretraining.
- From each split choose 512/128/128 evenly spaced windows. Feed 64 tokens
  starting at position zero and score the final 16 next-token predictions.
  Validation and test each cover 2,048 targets. No validation or test batches
  participate in basis changes. The guard and learning-rate check followed
  earlier observed results, so comparisons are exploratory.
- Seeds 35, 58 and 81 shuffle 512 training windows. The first 400 provide
  100 batches of four windows, or 6,400 trained targets. Axes use 48 separate
  windows for calibration. The guard consumes 60 other windows across five
  decisions, two support and one score batch per decision, 960 unique targets.
  Equal real updates allow comparison of learning trajectories. Auxiliary
  compute and data differ.
- CPU float32, one PyTorch thread, dropout off. AdamW with default betas,
  weight decay 0.01 and global norm clipping at 1. For zero-based step j, use
  `peak × min(1, (j+1)/5) × (0.55 + 0.45 cos(πj/100))`. Transport runs
  every 20 updates with the window of eight and a 4% drift cutoff. Periodic
  always rotates. Scale is diagonal only.
- Computing frozen activations once took 66.39 s across the three splits.
  Timed training includes the synchronous loss, backward pass, clipping,
  update, basis transport and any trial jobs. It excludes cache preparation,
  model loading, setup, one-time calibration, evaluation, logging and merging.
  At 0.0001 median setup took 0.41 s for dense and 0.75 s for fixed factors,
  including factorization. Setup with axes took 1.55 s. Other jobs shared this
  machine. Treat these timings as descriptive.

## Reproduce

From the moving-basis directory, replay the recorded runs with standard
Python alone. The replay checks paired windows, per-step traces, score
arithmetic, event counts, guard decisions and merge errors.

```sh
python3 -m examples.gpt2_report
```

To rerun, use the parent project's Python environment and `dist/shakespeare.txt`.
Only preparation and full-model verification require the extra packages.
The download flag obtains three hash-checked files from the pinned repository.
Omit it when those files already exist in `dist/gpt2/`. Weights, activations
and adapted parameters stay local in that ignored directory.

```sh
python3 -m pip install transformers==5.19.0 tokenizers==0.23.3 safetensors==0.8.0
export HF_HUB_OFFLINE=1 TOKENIZERS_PARALLELISM=false
export VECLIB_MAXIMUM_THREADS=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
python3 -m unittest discover -s tests -p test_gpt2.py -v
python3 -m examples.gpt2_prepare --download
python3 -m examples.gpt2_run
python3 -m examples.gpt2_run --rate-check
python3 -m examples.gpt2_verify
python3 -m examples.gpt2_report
```
