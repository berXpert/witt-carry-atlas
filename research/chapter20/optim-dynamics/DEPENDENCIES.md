# Which token rows does this loss actually need?

**The mask determines how far an optimization can go.** On the original full-attention nanochat model, a loss at the last token can still need every token in the preceding block. For a last-token loss on a model with a four-token left window in every block, only 25 of 127 rows reach the first block. Computing those dependencies reduced median paired training step time by a factor of 2.85 on dense weights and 3.22 on the earlier compressed weights. The window was deliberately restricted for this experiment. Both implementations in each comparison used the same mask. Those speedups do not describe unmodified full attention.

A second finding applies to the **unmodified** attention mask. At batch size four, keeping one extra output row restored exact agreement through 12 tested updates when the shortest possible suffix failed on the compressed checkpoints. The [library](wittdyn/depend.py) exposes both a structural planner and an optional empirical check for floating-point agreement.

## Using the library

~~~python
from wittdyn.depend import RowProgram, calibrate_suffix, dependency_plan

# A pure planning example with two separated requests and one repeat
plan = dependency_plan(100, [64, 4, 64], windows=[1, 2])
assert plan.layers[0] == (1, 2, 3, 4, 61, 62, 63, 64)

# model is a pinned nanochat GPT. ids has shape (batch, 127).
program = RowProgram(model, 127, [30, 78, 126])
logits = program(ids)                  # shape (batch, 3, vocabulary)
print([len(rows) for rows in program.plan.layers])

# If matching training numerics matters, probe an alternative on one batch.
# targets holds one next-token id per requested row, here shape (batch, 1).
checked = calibrate_suffix(model, ids, [126], targets)
print(checked.span)
next_logits = checked(other_ids)       # same batch shape and model
~~~

The planner starts from the distinct requested output rows. Moving backwards through a causal residual block, a query q needs keys and values from max(0, q − w) through q, including both endpoints. A width of −1 denotes unlimited history. Merge the intervals and keep q for its residual. The MLP, normalization and output projection are row-local. The required sets grow monotonically towards earlier layers, so they already cover the inputs injected at each layer and the mid-layer residual read by the final subtraction. Add one predecessor for the embedding smear. Zero weights never certify a missing dependency.

The executor reads actual layer windows, reuses unchanged blocks on contiguous equal query and key ranges, and builds explicit masks for the others. It preserves absolute rotary indices even across gaps, selects value embeddings at key positions and gathers the final logits in request order, including repeats. It can reuse a plan with updated model parameters. Rebuild it on structural changes. The masks can cost O(number of queries × number of retained keys) memory per partial block. This is an adapter for a known architecture. It does not trace arbitrary Python.

Use the pinned CPU float32 GPT with valid integer tokens, standard modules or the earlier single-part affine factors. Positions must be shared across the batch. Training autograd is supported. Caches, hooks, autocast, arbitrary model overrides, concurrent calls to the suffix adapter and dynamic masks are outside the contract. The adapter checks module types, local hooks, windows, dimensions and dtypes. It cannot detect arbitrary patches to upstream Python. The structural executor preserves mathematical dependencies for finite inputs. Changing matrix shapes and reduction order can change numerical results.

## Paired optimizer timings

| Model | Case | Full ms | Suffix ms | Cropped suffix ms | Rows ms | Full / rows | Suffix / rows | Projection work saved |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| dense | suffix | 132.96 | 131.45 | — | 134.65 | 0.99× | 1.07× | 8.42% |
| dense | scattered | 144.69 | 135.08 | — | 132.44 | 1.07× | 1.11× | 15.90% |
| dense | early | 121.22 | 123.67 | 73.69 | 70.04 | 1.73× | 1.77× | 57.09% |
| dense | narrow | 118.52 | 111.13 | — | 45.43 | 2.85× | 2.71× | 91.11% |
| dense | islands | 136.97 | 140.63 | — | 51.24 | 2.58× | 2.65× | 85.49% |
| floor | suffix | 112.07 | 110.51 | — | 93.26 | 1.22× | 1.14× | 6.98% |
| floor | scattered | 99.25 | 87.81 | — | 108.39 | 0.92× | 0.80× | 13.18% |
| floor | early | 105.77 | 102.21 | 60.64 | 52.53 | 1.86× | 2.08× | 55.81% |
| floor | narrow | 106.17 | 104.28 | — | 36.25 | 3.22× | 3.40× | 88.00% |
| floor | islands | 115.44 | 126.33 | — | 45.71 | 2.72× | 2.71× | 80.83% |

* **Full** computes all logits then selects positions. **Suffix** uses the smallest covering suffix with the previous `wittstep.suffix_logits(stable=True)`. **Cropped suffix** also truncates inputs just after the final request. **Rows** uses the reusable structural plan. Each ordinary case uses the original full window of 128 at all six layers.
* **Suffix** supervises positions 63–126 inclusive. **Scattered** uses every 18th position from 0 through 126. Its prior suffix necessarily spans the entire input, providing a useful noise check. **Early** scores 7, 15, …, 63. Cropping explains much of the benefit there. Relative to the already cropped path the paired speedups are 1.09× dense and 1.16× compressed.
* **Narrow** scores position 126 with left distance 4 in every block. It requires 25, 21, 17, 13, 9, 5, 1 rows from the first block input to the last output, plus one predecessor embedding. **Islands** scores 30, 78 and 126 with left distance 2 everywhere. The first block needs three separate 13-row intervals. These two masks override the checkpoint defaults in every arm as controlled tests of local attention. They change model semantics relative to the ordinary cases. No language quality inference follows from those changes.
* Work saved is the median reduction from full in forward multiply–adds for the 36 learned matrix maps plus the vocabulary head. Keys and values use input counts. Queries, attention output and the two MLP maps use output counts. Count actual matrix entries of each dense map or both factors, excluding biases. This estimate excludes attention scores, value mixing, small gates, indexing, elementwise operators, backward and optimizer work.
* Times include forward, cross entropy, backward, gradient clipping and AdamW, excluding input preparation, one-time planning and diagnostics. Plans took a median 0.57 ms and a maximum 1.58 ms rounded up. Each cell uses the median of nine update times after three warmup updates, then the median of the three seed medians. Each speedup uses the median of within-seed ratios, which may differ from dividing the displayed times. Order rotates every step. The shared Apple M1 Pro ran multiple jobs with one CPU thread per process. Short close timings are noisy. In particular the compressed scattered case slowed down despite saving matrix operations.

## Where equality failed

For the [main comparison](examples/depend.py), start from the same [dense prefix and half-share floor plan](results/previous.json) as the previous Tiny Shakespeare experiment. The dense checkpoint has six width-384 blocks, six heads and 12,583,166 parameters. The compressed variant has approximately 7.27 million. Both start after the shared 120 dense updates. Use seeds 35, 58 and 81, four 127-token inputs per step, and the train-only 1,024-token BPE. Draw 13 batches with replacement at seed + 31,000 from the training split. Position i predicts token i+1. Restart AdamW per case at 0.00015 with default moments, 0.01 weight decay and norm clipping to 1. Train on the first 12 batches. For each trained state evaluate the full model at the selected positions on batch 13.

Across 30 seed, model and mask combinations, the first update with the structural executor had a maximum absolute logit difference of 2.87 × 10⁻⁶ and clipped gradient difference of 4.10 × 10⁻⁸, rounded up. All 30 had at least one different parameter after 12 steps. The largest relative logit difference on batch 13 was 3.29 × 10⁻⁶ and the largest absolute loss difference was 1.44 × 10⁻⁶ nats per target. This is a short numerical test, with no claim of trajectory preservation over long training or validation perplexity.

The earlier suffix method matched the final parameters in 27 of 30 cases. All three discrepancies involved a single supervised row on the compact model. A [follow-up sweep](examples/depend_round.py) used only the final target from batch 1, testing suffix lengths 1 through 8, 16, 32, 64, 96 and 127 against full execution. It checked logits and every unscaled cross-entropy gradient. Both the original mask and the width-4 control showed the same result. Every dense comparison matched. Every compressed run differed at length 1, with agreement at all larger tested lengths. Preserving gradient reduction length alone cannot force the initial forward to use the same floating-point order.

[Calibration](examples/depend_confirm.py) tried the shortest covering suffix, doubling it on any unequal supervised logit or parameter gradient, with full length as fallback. It used batch 13 as a calibration example, with no optimizer update. This separate experiment then replayed batches 1–12 on each compact checkpoint at both widths. **All six calibrations selected length 2.** All 72 subsequent updates matched on supervised logits, clipped gradients, parameters, both AdamW moment tensors and step counters. The median calibration cost was 0.554 seconds. The [records](results/depend-confirm.json) are finite checks using the same corpus and checkpoints as the sweep. Agreement on a probe offers no general guarantee. The timing table measures the original shortest suffix and structural executor. It excludes the adaptive calibration experiment.

## Reproduction and independent checks

Base `7c91cbed57000bd261484ec819092edbd95a63ec`. Use [upstream nanochat GPT at 92d63d4](https://github.com/karpathy/nanochat/blob/92d63d4e8bb4df75c3b71618f31ddde2378b2bcd/nanochat/gpt.py), PyTorch 2.14.1 and the source setup for this directory. The standard-library audit reads the committed JSON and the previous rank archive. It independently expands every live set and reconstructs the projection counts. The optional local verification uses the original checkpoints and corpus. Preserve assertions.

~~~sh
python3 -B -m examples.depend_report
export PYTHONPATH=.:dist/upstream NANOCHAT_DTYPE=float32 TOKENIZERS_PARALLELISM=false
export VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
python3 -B -m unittest discover -s tests -p test_depend.py -v
python3 -B -m examples.depend_report --verify
~~~

After restoring the previous start checkpoints, regenerate the records with the following commands.

~~~sh
python3 -B -m examples.depend
python3 -B -m examples.depend_round
python3 -B -m examples.depend_confirm
python3 -B -m examples.depend_report --verify
~~~

The [tests](tests/test_depend.py) enumerate all 31 nonempty subsets of five positions and all 64 three-layer patterns over left distances −1, 0, 1 and 2. Pinned-model checks use nonzero residual branches, GQA, padded vocabulary, repeated outputs, disconnected intervals, factorized maps, gradients and rejected unsupported inputs. This is finite evidence and an architectural argument. No formal theorem or Lean change is claimed.
