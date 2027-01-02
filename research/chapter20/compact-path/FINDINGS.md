# When does doing less work preserve future learning?

[API](README.md) · [Protocol and pins](REPLAY.md) · [Audit](examples/report.py) · [Raw results](results/previous.json)

**The reliable shortcut in this experiment came from the objective.** A causal language model can read a long context while computing only the supervised positions in its final pointwise layers. The unsupervised prefix remains available to attention. With full-length parameter reductions, the shortcut recovered all six earlier compact Shakespeare models and all three new compact WikiText-2 models exactly at the end of training.

The smaller experiment measured a 2.18% further reduction in training step time from this change. Most of the 17.76% reduction from dense nanochat comes from the previous factorization. The evidence for unchanged learning is relative to each model's own reference. Dense and factorized models have different training histories.

## Smaller comparison

Tiny Shakespeare, six seeds, 360 updates with 120 shared dense prefix steps. Each of the 240 continuation updates uses the same 256 targets in all arms of a seed. Arithmetic mean perplexity across seeds, lower is better. Parameters include embeddings, biases and gates. Timings are fresh interleaved measurements on the first three seeds. Dashes indicate historical arms that were not retimed.

| Method | Mean parameters | Validation PPL | Test PPL | Forward ms | Update ms |
|---|---:|---:|---:|---:|---:|
| Conventional dense nanochat | 12,583,166 | 97.995 | 100.545 | 25.214 | 90.278 |
| Dense with suffix execution¹ | 12,583,166 | — | — | 23.570 | 87.998 |
| Earlier global allocation, fixed axes | 7,269,886 | 101.224 | 104.880 | — | — |
| Earlier pair rotations | 7,269,886 | 101.132 | 105.139 | — | — |
| Earlier evolving basis | 7,269,886 | 106.066 | 110.526 | — | — |
| Earlier half-share block floor | 7,269,886 | 97.353 | 100.241 | 22.009 | 75.902 |
| **Block floor with stable suffix** | **7,269,886** | **97.353** | **100.241** | **20.636** | **74.248** |
| Shorten weight reductions, preserve bias sum | 7,269,886 | 97.525 | 100.933 | 20.605 | 73.559 |
| Multiply factors first where cheaper | 7,269,886 | 97.854 | 101.205 | 21.955 | 75.556 |
| Permanently fold all expensive pairs | 6,308,350 | 99.282 | 102.531 | 20.972 | 70.920 |
| Select folds by four pilot updates | 6,936,062 | 98.598 | 101.692 | 21.689 | 74.814 |

¹ Dense suffix was compared step by step on seed 35 and timed on seeds 35, 58 and 81. Six full suffix continuations were run on the block floor. Dense scores come from the six archived controls.

The block floor reserves at least half of an even share of the projection budget for every transformer block. Its mean test advantage over dense was 0.304 points, with paired sample SD 2.941 and only 3 of 6 wins. Treat the small model results as similar quality. The records compare against the same earlier training windows, tokenizer and starting checkpoints. This corpus has been reused for exploratory experiments. The WikiText-2 comparison below provides a separate check.

## Why the backward pass matters

For a loss on a suffix of rows, the omitted output gradients in a final pointwise affine map are zero. Write the input as X, the weights as W and the output gradient as G. The forward product XWᵀ and the input gradient GW need only the supervised rows. For the weight gradient GᵀX the same rows suffice algebraically. Reducing fewer rows, however, can change floating-point summation. The default [implementation](wittstep/suffix.py) restores zero rows in both operands of that reduction and in the bias sum. It avoids storing or recomputing the original unobserved activations for those rows. Native kernel choice can still change with shape.

This applies after the last attention mix, where a prefix value cannot affect any later prediction except through mixing already performed. All queries, keys, values and attention scores still run. We shorten the final attention output projection, two MLP projections and vocabulary head, from 508 to 256 rows. Unobserved residual positions receive zero padding where required by the upstream block. The method yields no savings when every token is scored.

| Program | Forward GMAC | Training GMAC |
|---|---:|---:|
| Dense | 5.5931 | 16.7793 |
| Dense suffix | 5.1596 | 15.9123 |
| Block floor | 2.8834 | 8.6503 |
| Stable suffix | 2.7141 | 8.3117 |
| Bias-only preservation | 2.7141 | 8.1424 |
| Product first where cheaper | 2.8088 | 8.4265 |
| Permanent folds | 2.3950 | 7.1849 |
| Pilot-selected folds | 2.7138 | 8.1415 |

Billions of scalar multiply-accumulates per four-window batch, averaged over six seeds. Scope is the 36 main affine projections and vocabulary head. Each product normally requires three matrix products in training. The stable suffix shortens two, saving 5.87% of forward and 3.91% of training work within this scope over the previous compact program. Excluded work includes attention scores and value mixing, gates, bias, padding, clipping, optimizer updates and setup. The latency columns measure the whole forward to logits or the whole update, including these runtime costs.

**What matched.** For [compact seed 35](results/paired-compact-35.json) and [dense seed 35](results/paired-dense-35.json), we ran the full and reduced methods side by side. Suffix logits, loss, each parameter gradient before and after clipping, parameters, both AdamW moments and optimizer step counters were equal at every one of 240 updates. Across all six compact replays, SHA-256 over parameter names and raw bytes matched the earlier final checkpoint, along with six recorded losses per seed and full held-out scores. This is stronger than matching perplexity alone. It is finite evidence for the CPU shapes used here.

The bias-only path diverged on every compact seed. Its first unequal recorded loss came between the second and sixth updates. A separate larger-model comparison found discrepancies from the first gradient update under both shortened reductions. Preserving bias order alone was insufficient.

## Which factors could disappear?

For n input rows, width i, rank r and output width o, applying two factors costs n r (i + o). Forming the product first costs (n + r) i o. Replacing the pair permanently costs n i o per forward after a one-time r i o conversion. The [cost selector](wittstep/products.py) changes execution only for strict savings. It assumes one unsplit call per projection for the training benchmarks.

* **Reassociation** keeps both parameters and differentiates through their product. All six final digests changed. Every seed lost test quality relative to the previous compact model despite a maximum initial relative logit discrepancy of only 2.55 × 10⁻⁷ on training probes. Floating-point ordering matters over many steps.
* **Permanent replacement** removes a factor pair and changes the optimizer coordinates. Even ordinary gradient descent on U and D induces a first-order product update involving both U Uᵀ and Dᵀ D. Updating a single matrix directly omits those terms. Folding saved 13.2% of parameters versus the previous compact model and 6.6% of update time. Mean test perplexity rose by 2.291 points.
* **Short pilot** tested folding the first, first half rounded up, or all eligible pairs in order of decreasing savings. It compared centered suffix logit changes from each model's own start to the reference changes after one and four pilot updates. The selector accepted the cheapest candidate with worst relative error at most 0.20, falling back to the original. The training-only probe and four batches came from seed + 42,000. The four independent trials including the reference cost 16 extra updates, median 4.04 s of setup under shared load. The timed steps exclude setup.

| Seed | Accepted / eligible | Previous test PPL | Pilot choice test PPL |
|---|---:|---:|---:|
| 35 | 1 / 9 | 102.604 | 112.256 |
| 58 | 1 / 9 | 97.599 | 98.436 |
| 81 | 7 / 7 | 106.901 | 106.063 |
| 104 | 4 / 8 | 99.119 | 96.809 |
| 127 | 1 / 9 | 95.057 | 96.424 |
| 150 | 0 / 10 | 100.164 | 100.164 |

On seed 35 the accepted candidate had only 0.183 relative error in the preview but lost 9.65 test perplexity points. The short pilot is an experimental diagnostic. It does not justify an automatic training conversion. The [signed-copy census](ORBITS.md) also found no exact removable copies among 62,880 coordinate observations. Its speedups require constructed redundancy.

## Does the result transfer?

The [larger comparison](LONG.md) used 720 updates on WikiText-2. Both compact variants beat conventional dense nanochat on each of three seeds. Mean test perplexities were 166.017 dense, 159.554 global and 159.684 with a block floor. The block floor's advantage over global on Shakespeare did not consistently transfer. With the floor, median time savings were 30.33% for updates after conversion and 14.84% counting the shared prefix and fitting. These measurements come from paired ordinary training.

In an additional [full replay](examples/replay.py) we regenerated each floor model from the 240-step prefix and used stable suffix execution for all 480 continuation steps. All 1,440 scalar losses, final parameter digests and final validation and test metrics matched the ordinary floor runs. See [35](results/replay-35.json), [58](results/replay-58.json) and [81](results/replay-81.json). We did not add the smaller benchmark's percentage savings to the larger timings.

For [inference](NATIVE.md), 8-bit factors and intermediate activations brought coefficient storage down to 13.33 MB and cached decoding to 1.796 ms/token, while mean Shakespeare test perplexity rose by 0.015 from the previous compact model. Four-prompt batches were slower than compact FP32, and one of 288 forced cached predictions differed from the packed model's own full forward. Keep precision, latency and training equivalence as separate decisions.

A useful next test would vary the fraction of supervised tokens at fixed context and on a second backend, measuring both parameter equality and break-even time. A longer pilot would need to improve the worst cases enough to cover its search cost. The present small runs provide no production-scale or GPU guarantee.
