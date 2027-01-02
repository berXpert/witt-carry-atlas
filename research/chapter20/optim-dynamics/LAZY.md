# Replaying AdamW on dormant token rows

**Skipping an embedding lookup lets us delay optimizer work. How much can we actually avoid?** In the paired nanochat trials only 24.2% of the vocabulary appeared per update, yet 43.8% of row updates still had to replay momentum for missed tokens. The remaining 32.0% needed only weight decay. Over longer training the fraction eligible for this shortcut fell further. The exact implementation cost more optimizer time on nanochat. I would reserve it for extremely sparse, large tables.

[Library](wittdyn/lazy.py) · [Tests](tests/test_lazy.py) · [Short paired runs](examples/lazy.py) · [Historical replay](examples/lazy_suffix.py) · [Sparse control](examples/lazy_control.py) · [Audit](examples/lazy_report.py)

## What must be preserved

Take an ordinary AdamW step at time t on a row whose gradient is the zero vector. In real arithmetic with bias correction the update is

~~~text
mₜ = β₁ mₜ₋₁
vₜ = β₂ vₜ₋₁
wₜ = (1 − ηₜ λ) wₜ₋₁
     − ηₜ mₜ / [(1 − β₁ᵗ) (√vₜ / √(1 − β₂ᵗ) + ε)]
~~~

The row can still move even with zero weight decay. A row with no prior use and fresh moments only needs the first term in the weight equation. Every row uses the optimizer's global step for bias correction, including on its first use. A missing parameter gradient (`grad is None`) has different PyTorch semantics and is rejected.

The controller finds ordinary trainable embedding tables and packs the two moment matrices horizontally so each vocabulary ID identifies one row across tables. Before each forward, `prepare` deduplicates input IDs. Previously used rows are sorted by the time of their last update. For each pending time, one vectorized operation on a prefix of this ordering catches up all rows due at that time. The code matches PyTorch's first-moment interpolation with an explicit zero gradient. It omits the zero second-moment increment. For new rows, it replays each decay in order to retain intermediate rounding. After backward and normal whole-model gradient clipping, it advances the requested rows for the current step. The gradient elsewhere is zero by the embedding lookup rule.

By induction, every requested row is current when read and hence produces the same activation, gradient, global clipping factor and update in exact arithmetic. Unread rows may temporarily be stale. A flush applies all pending updates, including those for untouched IDs. The measured checks below also compare finite-precision results. Other devices, kernels and optimizers can round differently.

## Paired measurements

We used the original input table and three value-embedding tables, each 1,024 × 384. They account for 1,572,864 parameters. The output head is untied and remains dense. Each run draws four Tiny Shakespeare windows, with 127 input IDs per window and loss on the last 64 targets. Seeds 35, 58 and 81 use identical input streams across arms. We restored both the 7,270,910-parameter compact start and the 12,583,166-parameter conventional nanochat at update 120. Each starts fresh AdamW moments as in the previous experiment.

| Model | Metric | PyTorch AdamW ms | Replay ms | Median paired speed ratio |
|---|---|---:|---:|---:|
| Compact | All optimizer work | 13.02 | 16.09 | 0.767 |
| Compact | Whole update | 118.49 | 120.81 | 0.981 |
| Conventional | All optimizer work | 20.03 | 23.49 | 0.893 |
| Conventional | Whole update | 141.64 | 140.95 | 0.998 |

Each row covers 32 updates. Times are medians of the three per-seed means. Speed ratios take the median of the paired baseline time divided by replay time, so values below one favor baseline. Timing includes first-step state initialization, the replay controller's setup, index discovery, all catch-up work and final flush, amortized over 32 steps. The whole update also includes gradient clearing, forward, loss, backward and clipping. We alternated arm order at every update on one PyTorch CPU thread, with other processes sharing the host. These timings give no evidence of a consistent end-to-end advantage. Both arms had identical recorded losses and gradient norms at every step and matching final SHA-256 digests of the parameter bytes and both moment matrices across all six pairs.

**Historical comparison.** On all three compact starts we also ran the full 240-update continuation and flushed before evaluation. All three final parameter digests, validation scores and test scores matched the [archived baseline](results/previous.json) exactly. Mean test perplexity across this subset was 102.368 for both compact runs and 102.163 for the historical dense reference. This comparison uses 24,832 test targets per seed. Replay preserved the previous outcome.

## Which sparsity matters?

Let Aₜ count distinct IDs in update t and Cₜ count distinct IDs since initialization through t. With vocabulary size V, the row counts after final flush are Aₜ for ordinary gradient work, Cₜ − Aₜ for delayed zero-gradient work and V − Cₜ for decay alone. This identity follows because an ID touched at time k requires a moment update at every subsequent time, even during gaps. It assumes fresh moments, positive weight decay and a single flush at the end, as in the runs below. These are fractions of embedding row updates. They do not count complete training FLOPs.

| Experiment | Current inputs | Delayed momentum | Decay alone | Distinct IDs by end |
|---|---:|---:|---:|---:|
| Nanochat, 32 steps | 24.19% | 43.83% | 31.98% | 788–791 of 1,024 |
| Nanochat, 240 steps | 24.34% | 52.56% | 23.10% | 804–806 of 1,024 |
| Synthetic, 48 steps | 0.59% | 12.53% | 86.88% | 3,998–4,064 of 16,384 |

A practical screening statistic for future runs is **the cumulative vocabulary coverage curve**. The area above it gives the fraction of row updates that can bypass both moment calculations. On nanochat this shrank as more IDs entered the training stream. On the much sparser control it remained large enough to pay for gathering and scattering.

**Synthetic positive control.** On one 16,384 × 128 FP32 embedding table we sampled 96 distinct rows per step, generated dense gradients zero outside those rows and used normally distributed values inside. Seeds 35, 58 and 81 are offset by 17,000. AdamW used a learning rate of 0.001 × (1 − j/48) from j = 0 through 47 with the same default betas, epsilon and weight decay as the language runs. Rotate execution order among dense, replay and an intentionally incorrect control that discards pending steps. Exclude gradient generation and the read checks from timing. Dense and replay include optimizer state initialization. Replay also includes controller setup and the terminal flush.

Across three seeds, the median total for these 48 optimizer updates was **171.48 ms dense and 65.90 ms replay**. The median of the three paired speed ratios was **2.52×**. Every row read matched exactly and final weight and moment digests agreed. The intentionally skipped control produced a maximum absolute discrepancy of 0.00621 on later reads. The timing experiment measures optimizer work only. Dense gradients and both full moment matrices are still allocated. The controller also stores per-ID timestamps, the learning-rate sequence and transient gather buffers.

## Opt-in use

~~~text
from wittdyn.lazy import LazyEmbeddings

rows = LazyEmbeddings(model)
rest = torch.optim.AdamW(rows.other_parameters, lr=0.001, weight_decay=0.01)
for ids, targets, lr in stream:
    model.zero_grad(set_to_none=True)
    rest.param_groups[0]["lr"] = lr
    rows.prepare(ids)
    loss_fn(model(ids), targets).backward()
    torch.nn.utils.clip_grad_norm_(model.parameters(), 1.0, error_if_nonfinite=True)
    rows.step(lr)
    rest.step()
moments = rows.flush()
~~~

Use fresh AdamW with identical, constant betas, epsilon and decay across the embedding tables. Each step can supply a different scalar learning rate. If there are only embeddings, omit the other optimizer. Pass the union of all IDs to be read before any forward for that update. Use standard untied CPU float32 or float64 dense embeddings with contiguous weights, common vocabulary size and widths divisible by 16. There must be no other reads, penalties, parameter mutations or hooks involving these weights. Do not combine with tied output heads, sparse gradients, AMSGrad, alternate state codecs or distributed optimizers. The ledger expects gradients on all included tables each step.

The default step checks for nonfinite selected gradients and nonzero gradients outside the supplied IDs. It cannot catch every stale read. The measured runs used `verify=False` for the known upstream lookup path, with nonfinite global norms rejected in the language experiments. Always flush before scoring, checkpointing or directly reading weights. Flush returns moment views by table name, and the shared step is `len(rows.history)`. Preserve these separately from the ordinary optimizer when recording state. To switch permanently when the cumulative vocabulary becomes large, call `table_opt = rows.as_adamw(lr)` at a completed step. It flushes pending work and builds a standard AdamW optimizer for the embeddings, with independent moments and the correct step count. Retire the controller and continue with both `table_opt` and the existing ordinary optimizer for the rest of the model. A unit test checks five further dense steps after ten deferred updates. There is no loader for resuming a partially deferred run.

## Reproduction

Starting main commit `7c91cbed57000bd261484ec819092edbd95a63ec`. The nanochat source is pinned to `92d63d4e8bb4df75c3b71618f31ddde2378b2bcd`. Our CPU loop uses plain AdamW on the upstream architecture. The findings are finite checks on PyTorch 2.14.1. The ten JSON records include row counts, per-step timings for the paired controls and digests for the actual outputs.

From the package directory, audit the archived records with `python3 -B -m examples.lazy_report`. For a full rerun, use the package dependencies and prepared `dist/start-{seed}.pt`, `dist/large-prefix-{seed}.pt`, `dist/shakespeare.txt`, and `dist/upstream/nanochat/` inputs. The following commands overwrite the local lazy records. The language runs use a 1,024-entry training-only BPE and the same training batches as the previous study. Seed the generator with seed + 1,000, discard 120 draws, then use 32 or 240 draws. AdamW takes betas (0.9, 0.999), epsilon 10⁻⁸, weight decay 0.01 and the original cosine schedule at zero-based j starting at 120. Use 0.0015 × (0.55 + 0.45 cos(π j / 360)) and clip the global norm at 1.

~~~sh
export PYTHONPATH=.:dist/upstream NANOCHAT_DTYPE=float32 TOKENIZERS_PARALLELISM=false
export VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
python3 -B -m unittest discover -s tests -p test_lazy.py -v
python3 -B -m examples.lazy_control
python3 -B -m examples.lazy
python3 -B -m examples.lazy_suffix
python3 -B -m examples.lazy_report
~~~
