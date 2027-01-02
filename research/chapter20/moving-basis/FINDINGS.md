# What should keep changing while a model learns?

**Keep a good starting basis by default.** The experiments give a reason to support small coordinate changes as an option. The additional gain over a fixed basis was tiny on the character task and did not carry over consistently. Removing capacity during training was useful when the goal was a smaller final model.

[Library and demo](README.md) · [Exact protocol](REPLAY.md) · [Paired measurements](results/) · [Recompute](examples/report.py)

## The difference between the same prediction and the same next update

In the Chapter 20 language, the immediate test asks whether two descriptions have the same value. A stronger test asks how they will respond to the next operation. Here that operation is one optimizer step. A coordinate change preserves the map at the boundary. AdamW uses coordinate-by-coordinate normalization, so it can give the two descriptions different futures even with correctly transformed past moments. This is an empirical analogy with the arithmetic investigation.

In the [larger nanochat replay](LARGER.md), the first full change preserved logits to within 3.15 × 10⁻⁷ in relative norm. On the next matched minibatch, the size of the logit update dropped to **45–54%** of the fixed update. With small pairwise moves the corresponding fraction was **99.58–99.95%**. The two controllers first move at different times, steps 170 and 145 respectively. These are separate comparisons with matched fixed copies. The pairwise method also restricts the angle and preserves more history. No single cause is isolated.

## Character benchmark

Mean perplexities on the same Tiny Shakespeare targets. Lower is better. The conventional baseline uses upstream nanochat’s dense GPT in the small CPU configuration. The first 300 updates are dense in every row. The compact rows then fit the same rank allocation and continue for 900 more updates. They store **934,018 parameters, 48.67% fewer** than the dense 1,819,522. The parameter count excludes optimizer history. The full set has nine seeds. Test wins and paired sample standard deviations below use the previous one-time gradient axes as the reference.

| Method | Validation | Test | Mean test change | Paired SD | Lower test |
|---|---:|---:|---:|---:|---:|
| Conventional dense | 5.84854 | 6.31407 | +0.04712 | 0.04539 | 1/9 |
| Previous balanced factors | 5.84186 | 6.30574 | +0.03880 | 0.03983 | 0/9 |
| Previous one-time axes | 5.81189 | 6.26694 | — | — | — |
| Online scaling | 5.81308 | 6.26845 | +0.00151 | 0.00727 | 3/9 |
| Pairwise rotations | **5.80955** | **6.26398** | −0.00297 | 0.00691 | 6/9 |
| Scaling and pairwise rotations | 5.81029 | 6.26638 | −0.00056 | 0.00980 | 3/9 |

Pairwise beat dense in eight of nine seeds and reduced mean test perplexity by **0.79%**. Most of that was already present with the one-time axes. The incremental **0.047%** is smaller than the seed variation. On the last three seeds the mean difference versus one-time axes reversed to +0.00091. These exploratory comparisons reuse a corpus and multiple historical seeds. They offer no evidence of a general advantage. The [archive](results/controls.json) records the prior scores and paired hashes. Re-running fixed axes through the new training loop on the first three seeds reproduced both held-out scores exactly.

There were 34 opportunities per run and 46,297 actual pair rotations across nine runs. Maximum relative logit change on the boundary probes was 3.51 × 10⁻⁷. Scaling alone needs no cross moments. Pairwise used 1,754,112 additional bytes of persistent history for these factors. The eight-batch window below held 31,574,016 bytes at its peak. These counts exclude workspace, the usual optimizer buffers and model weights.

## What failed in the first three seeds

All rows below share seeds 35, 58 and 81. Every full-basis schedule had seven opportunities per run. Drift changed 211 of 504 eligible projections. The other three full-basis schedules changed all 504. All passed the boundary checks below 4.2 × 10⁻⁷ and all lost to fixed axes on every seed. Replaying recent moments alone did not resolve this.

| Method | Validation | Test |
|---|---:|---:|
| Conventional dense | 5.82172 | 6.36135 |
| Previous balanced | 5.81484 | 6.32676 |
| Fixed axes and exact rerun | **5.77952** | **6.28281** |
| Triggered full basis with recent history | 5.82276 | 6.32554 |
| Periodic full basis with recent history | 5.85393 | 6.35472 |
| Periodic with diagonal approximation | 5.86014 | 6.35946 |
| Periodic with factor state reset | 5.86254 | 6.34585 |

**Rank can be traded or released.** At equal budget, moving components to layers with a new gradient direction gave 6.28589. Reseeding locally gave 6.28533, random destinations 6.29052, and full drift plus rank changes 6.32379. Guarded pruning averaged **742,786 final parameters** at 6.34490, or 20.47% fewer than the compact start for a 0.99% test penalty. Dense was slightly worse on test and better on validation. See [rank intervention records and costs](RANK.md).

## Larger and pretrained tests

Each row has a different unit of perplexity or test sample. Compare only within a row. “Fixed” means the selected fixed control specified in that row. The four model families share a text source, with different windows, predictions, budgets and tokenizations.

| Task and reference | Reference | Fixed | Pairwise | Full drift |
|---|---:|---:|---:|---:|
| [12.58M nanochat](LARGER.md), dense vs 7.27M one-time axes, 6 seeds | **100.545** | 104.880 | 105.139 | 110.526 |
| [GPT-2 small](GPT2.md), dense last projection vs rank-64 singular factors at 0.0003, 3 seeds | 49.408 | **48.228** | 48.311 | 56.913 |
| [Qwen3 4B Instruct](QWEN.md), frozen vs rank-16 fixed adapter, repeat, 6 seeds | 52.665 | **49.643** | 49.684 | 50.140 |
| [Qwen3 4B Thinking](QWEN.md), frozen vs rank-16 fixed adapter, repeat, 6 seeds | 59.290 | **55.346** | 55.449 | 56.049 |

Qwen’s moving variants also received one-time calibration. See the separate calibrated fixed control in [QWEN.md](QWEN.md). The GPT-2 and Qwen results measure adaptation of one component. We ran actual pretrained weights locally and cached the frozen work. We did not train either full model. GPT-2 is a reference point for [nanochat](https://github.com/karpathy/nanochat). Its native GPT is a separately trained architecture.

## What it costs

For the character model we measured two sequential passes on one Apple M1 Pro CPU thread in opposite orders. The [timer](examples/speed.py) uses the seed-35 shapes, 16 × 63 inputs, five warmups then 20 forwards per pass. For steps it warms up on five batches, restarts AdamW and measures 100 more, including clipping, controller and lazy state allocation. Inputs were precomputed. Fitting, calibration, evaluation and probes are excluded. Values are pooled over both passes. The release row uses the final pruned model.

| Character run | Median forward ms | Mean step ms |
|---|---:|---:|
| Dense | 10.800 | 36.580 |
| Fixed axes | 10.694 | 35.815 |
| Scaling | 10.673 | 36.751 |
| Pairs | 10.720 | 37.307 |
| Full drift | 10.721 | 36.750 |
| Released rank | 10.395 | — |

The coefficient reduction brought little wall-clock advantage at this size. Factorization replaces one matrix product with two and introduces additional operations. For the larger model, see the [interleaved timing](LARGER.md#cpu-cost). Those figures use a different batch size and shape.

## Where to spend the next training run

The larger allocator spent 72–80% of the replacement budget on the first two blocks. A useful controlled test would reserve a minimum rank budget per block and keep total parameters fixed. Separately, test a decision rule that compares the *next* logit update with the original on training data before allowing a move. The GPT-2 trial-loss guard already showed the value of declining proposals. It rejected all 24 proposals with training steps left, paying additional compute. A longer run and another corpus would be needed to establish any reliable learning benefit.
