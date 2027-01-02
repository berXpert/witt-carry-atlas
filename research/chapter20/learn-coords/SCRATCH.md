# Directly initializing and training low-rank nanochat

**A quarter-budget model trained from its first step in compressed coordinates reached 6.3363 mean test perplexity.** The conventional model reached 6.3407 and the previous quarter-budget late transfer 6.4485. The direct model used 491,650 trainable parameters throughout training, 73.0% fewer than the 1,819,522-parameter conventional model. Its validation perplexity was 2.09% higher than conventional. The cleanest learning result came from two half-budget models starting at exactly the same function. Changing only the scale of eight hidden inputs brought mean test perplexity from 6.5708 to 6.3323. A Gaussian initialization reached 6.2375 on the same seeds. Validation and test differences against dense point in opposite directions.

[Initializer](wittlearn/scratch.py) · [Training runner](examples/scratch.py) · [Timing runner](examples/scratch_speed.py) · [Checks](tests/test_scratch.py) · [Recorded measurements](results/)

## Direct construction

~~~python
import torch
from nanochat.gpt import GPTConfig
from wittlearn.scratch import build_factorized_nanochat

cfg = GPTConfig(sequence_len=64,vocab_size=65,n_layer=4,n_head=4,
                n_kv_head=4,n_embd=192,window_pattern="L")
model,ranks = build_factorized_nanochat(cfg,seed=35,fraction=.25)
assert len(ranks)==24
assert sum(p.numel() for p in model.parameters())==491650
optimizer = torch.optim.AdamW(model.parameters(),lr=.003,weight_decay=.01)
~~~

Use CPU float32 and the [pinned nanochat implementation](https://github.com/karpathy/nanochat/blob/92d63d4e8bb4df75c3b71618f31ddde2378b2bcd/nanochat/gpt.py), with `NANOCHAT_DTYPE=float32` set before importing it. The function creates the GPT on PyTorch's metadata device, removes the 24 target maps there, and materializes only the remaining parameters and buffers. The factor modules use the existing `IOProjection` interface. No dense projection values, prior trained weights, training examples or activation traces are inputs. Use the returned model directly for AdamW training. The upstream optimizer's parameter grouping for ordinary linear maps is outside this experiment.

The implementation consumes discarded random draws in chunks of 1,024 scalars to align CPU initialization with the reference generator while avoiding allocation of the dense maps. This uses initialization time proportional to the original parameter count. The common embedding, output, value tables, gates and scalars reproduce the conventional run. The two residual outputs are initially zero in each block, giving **identical starting logits** at width 192. A [dispatch test](tests/test_scratch.py) checks for any materialized tensors of shapes 192 × 192, 192 × 768 or 768 × 192 during direct construction. It separately compares all shared weights and initial logits to the upstream model. This is a finite allocation check for the benchmark configuration. The later generic checkpoint reload uses a transient dense model, after the recorded training run and memory peak.

### Data-free rank choice

`proportional_ranks(shapes,budget,step=8)` accepts ordered (input, output) shapes. Each affine map from i to o takes r(i+o)+o parameters, including a trainable bias initialized at zero. Reserve one step per map, then give each next step to the map with smallest resulting factor-to-dense weight ratio among those that fit. Ties favor earlier modules. Ranks are capped at min(i,o). This deterministic heuristic is independent of observed prediction quality.

The fraction applies to 1,769,472 original weights across the 24 projections. All variants at width 192 keep 50,050 other parameters. Half budget uses attention ranks 48 or 56 and MLP ranks 72 or 80. Quarter budget uses attention ranks 24 or 32 and MLP ranks 32 or 40. Each leaves 768 allowable scalars unused. The previous transfer study spent the same total parameter counts with ranks learned from a dense model. The conventional architecture has bias-free target projections, so changing the rank and introducing affine biases are simultaneous differences.

### How to set the scale

`random_projection(i,o,r,generator=...)` draws a trainable pair U, D such that the output is UDx + b. For Q, K, V and the first MLP map, draw independent orthonormal columns for U and orthonormal rows for D. Multiply both by the same scalar s satisfying s² = g √(o/r), with g = 1 for attention and 0.4 for the first MLP map. Then ‖UD‖²_F = r s⁴ = o g², matching the expected squared norm of the corresponding upstream random weights. The latent coordinates have equal factor norms.

For each attention output and MLP output, initialize U at zero. Two zero factors would block gradients through both. Leave D active with orthogonal rows of norm √(i/r). If entries of a first update to U were independent with common variance σ², its effective row update would have expected squared norm σ² ‖D‖²_F = i σ², matching a full dense row under the same idealization. Actual AdamW updates depend on data, so this argument motivates a scale without guaranteeing the best one. An ablation uses unit rows, and another uses independent Gaussian factors of matched expected norm throughout.

## Benchmark design

Each run used a fresh process and one CPU thread. We followed the earlier four-block decoder at width 192 with four heads and full causal windows, character vocabulary 65, sequence length 64 and minibatches of 16. We included standard dense variants at widths 136 and 96 with the same depth and number of heads. These are close parameter controls, respectively 1.15% and 4.92% below our two direct models. Narrowing also changes the embedding, head dimension and size of intermediate activations. Their common parameters cannot be paired elementwise with width 192.

For each initialization seed 35, 58 and 81, train 900 steps with AdamW then restart for another 300. Weight decay 0.01, clipping at norm one, 40-step linear warmup and cosine decay to 10% in each phase, with base learning rates 0.003 then 0.001. The two random window streams use seed + 1,000 then seed + 8,000, verified against saved hashes. The factor seed is initialization seed + 10,000. Each 63-character input scores its last 32 next-token predictions, for 614,400 targets over 1,200 updates. The contiguous Tiny Shakespeare split is 90/5/5. Validation and test separately score 55,712 targets. We reload every checkpoint and verify exact logits on a fixed input before evaluation.

We compare **21 complete training runs** in this experiment. Two additional rows come from the previous study. Those transferred the dense model after update 900 using training activations, Fisher rank selection and balanced factors before resuming AdamW. They had the same training windows and final parameter counts as their corresponding direct models but required calibration. Their ranks differ. The comparison changes both the allocation and the training path.

### Quality

Rows show arithmetic means of per-seed character perplexities. Lower is better. The dense width-192 reruns reproduce the earlier scores.

| Training path | Parameters | Validation | Test | Seed 35 test | Seed 58 test | Seed 81 test |
|---|---:|---:|---:|---:|---:|---:|
| Dense 192 | 1,819,522 | 5.8315 | 6.3407 | 6.3338 | 6.2949 | 6.3934 |
| Previous half transfer | 934,018 | 5.8571 | 6.3456 | 6.3301 | 6.2978 | 6.4089 |
| Direct half | 934,018 | 5.9463 | 6.3323 | 6.3382 | 6.3410 | 6.3178 |
| Direct half, unit residual rows | 934,018 | 6.1880 | 6.5708 | 6.4839 | 6.5178 | 6.7107 |
| Direct half, Gaussian | 934,018 | 5.8728 | 6.2375 | 6.1807 | 6.3048 | 6.2270 |
| Dense 136 | 923,298 | 5.9984 | 6.4136 | 6.3852 | 6.4950 | 6.3606 |
| Previous quarter transfer | 491,650 | 5.9641 | 6.4485 | 6.4080 | 6.3655 | 6.5719 |
| Direct quarter | 491,650 | 5.9533 | 6.3363 | 6.3569 | 6.3202 | 6.3317 |
| Dense 96 | 467,458 | 6.2549 | 6.6288 | 6.7358 | 6.6007 | 6.5498 |

Direct quarter improved the previous quarter transfer's test perplexity on all three seeds, by 1.74% in the mean. Against full dense, both direct models finished slightly worse on seeds 35 and 58 and better on seed 81. The third seed reversed both mean differences. Validation favored full dense over these two direct models by around 2%. The data do not establish that compressed training beats full dense or that their quality is equivalent.

**The scale of a hidden factor mattered before it affected any prediction.** The two orthogonal half-budget runs used identical draws and differed only in the length of the input rows of the eight initially zero residual maps. Both parameterizations represent exactly the same function at initialization. Scaling a row by c multiplies its corresponding output-factor gradient by c while the gradient of the input factor starts at zero. A [test](tests/test_scratch.py) checks this directly. The larger rows improved validation and test on every seed. Mean test perplexity fell 3.63% from 6.5708 to 6.3323, with no change in the number of parameters or training windows.

**Orthogonality itself was a poor guide to the best coordinates in this small trial.** Keeping the same rank allocation and expected factor scales but replacing the QR bases by independent Gaussians (`method="iid"`) gave 6.2375 mean test perplexity. It improved test on each seed against the orthogonal half model. Against conventional dense its mean test score was 1.63% lower but validation was 0.71% higher. This exploratory control changed the hidden factors' singular values, correlations and individual norms together. It was tested at half budget only. A claim about which of these changes helped would need a separate intervention.

**At similar parameter counts, keeping width helped quality.** The quarter-budget model beat dense width 96 on both splits for all three seeds, reducing mean validation perplexity by 4.82% and mean test perplexity by 4.41%. Both standard direct half and Gaussian half improved test on every seed compared with dense width 136, by 1.27% and 2.75% respectively on average. The narrower models remain useful speed controls. The six projection pairs per block require 877,056 and 434,688 total forward multiply-accumulates per position across the entire half and quarter models, compared with 887,808 and 442,368 for the narrower dense models. This arithmetic counts weight products only, excluding attention mixing, nonlinearities, biases, embeddings and readout.

### Timing and memory

The [time comparison](results/scratch-speed.json) uses the final checkpoints from the runs above. We timed one direct execution per budget because all three half-budget initializers have the same tensor dimensions and call sequence. We benchmarked 16 windows of 63 positions per batch. The forward measurement covers all logits with gradients disabled. A training step measures prediction, cross-entropy on 32 targets per example, backpropagation, gradient clipping and AdamW updates on independent in-memory model copies. It excludes input sampling, optimizer construction and checkpoints. All models receive identical batches within each round. We warmed twice and rotated the ordering over 28 measurements per model per seed, covering all seven order positions four times. The reported milliseconds are medians of seed medians on one thread.

| Model | Forward ms | AdamW step ms |
|---|---:|---:|
| Dense 192 | 14.083 | 48.251 |
| Direct half | 13.590 | 46.459 |
| Direct quarter | 12.562 | 41.771 |
| Dense 136 | 11.738 | 39.390 |
| Dense 96 | 8.833 | 29.170 |
| Previous half transfer | 13.657 | 46.829 |
| Previous quarter transfer | 12.541 | 42.252 |

The direct quarter model took 10.8% less time per forward and 13.4% less time per training step than full dense by these medians. Its time per step exceeded dense width 96 by 43.2%. The narrower dense models were fastest for their respective size bands. Host contention was substantial. Dense step medians varied from 45.2 to 76.0 ms across the three separate timing rounds, but the ordering of the dense, direct half, direct quarter and two narrow models for training steps repeated each time. These timings are workload-specific. They establish no end-to-end training speedup.

The full runs also recorded wall time for both training phases including optimizer construction, random sampling and data-stream checksums. Other experiments ran concurrently on this host with different levels of contention. These raw clocks cannot isolate the effect of model choice. Use the interleaved timings for comparisons.

| Model | Init s | Training s | Training state MiB | Peak RSS MiB |
|---|---:|---:|---:|---:|
| Dense 192 | 0.012 | 45.3 | 27.76 | 476.2 |
| Direct half | 0.168 | 89.7 | 14.25 | 522.1 |
| Direct half, Gaussian | 0.212 | 102.9 | 14.25 | 517.2 |
| Direct half, unit residual rows | 0.212 | 106.2 | 14.25 | 495.7 |
| Direct quarter | 0.178 | 73.1 | 7.50 | 472.5 |
| Dense 136 | 0.010 | 54.7 | 14.09 | 456.6 |
| Dense 96 | 0.006 | 45.4 | 7.13 | 436.4 |

Optimizer memory is the sum of model parameters, their actual gradients and tensor state of AdamW observed just after its first step. RoPE buffers are separate, adding 0.117 MiB at width 192. RSS is each process's high-water mark through training before checkpointing, including imports, initialization, working memory, allocator retention and CPU library workspaces. The quarter-budget parameter, gradient and optimizer payload shrank by about 73% while the median process peak changed little. Width-dependent activations still occupy memory. There is no comparable end-to-end memory saving in these measurements.

## Reproduction

Assignment base `7c91cbed57000bd261484ec819092edbd95a63ec`. The reference study used `wittplan` at `57e4e67a1dea2fdb90ee64e08292a82f6f136c6d`. The [archived controls](results/scratch-history.json) retain the configuration, scores and data stream identifiers. All runs used upstream nanochat `92d63d4e8bb4df75c3b71618f31ddde2378b2bcd`, Python 3.12.13, PyTorch 2.14.1, NumPy 2.5.4 and an Apple M1 Pro CPU.

Use the installed research wheels, upstream code under `dist/upstream`, and the pinned Tiny Shakespeare corpus at `dist/shakespeare.txt`. The SHA-256 digest is `86c4e6aa9db7c042ec79f339dcb96d42b0075e16b8fc2e86bf0ca57e2dc565ed`. The score replay uses the standard library only. The full training commands overwrite the corresponding result files and checkpoints. Each training invocation starts a new process so memory high-water marks remain separate.

~~~sh
python3 -B -m examples.scratch_report
export PYTHONPATH=.:dist/upstream NANOCHAT_DTYPE=float32 VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1
python3 -B -m unittest discover -s tests -p test_scratch.py -v
for mode in dense half quarter half-unit half-iid narrow136 narrow96; do
  for seed in 35 58 81; do
    python3 -B -m examples.scratch "$mode" "$seed"
  done
done
prev=../../../../witt-vela-tree-planner/research/chapter20/tree-planner
python3 -B -m examples.scratch_speed --previous "$prev/dist"
python3 -B -m examples.scratch_report
~~~

For comparison with only the current runs, omit the `--previous` argument and its path. Refresh historical metrics only if needed with `python3 -B -m examples.scratch_report --archive "$prev/results"`. The [paired replay](examples/scratch_report.py) verifies both minibatch stream hashes per seed, configuration, parameter budgets, data and upstream revision, matching allocation across ablations, and agreement of rerun dense scores with earlier scores within 10⁻⁵. Other machines may give different timing, allocation peaks and numerical optimization trajectories.
