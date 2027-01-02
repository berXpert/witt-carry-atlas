# Dynamic source attention

**Content-based routing won all 24 paired test comparisons against fixed routing with the same number of dot products.** In the conventional width-96 model, opening one of four source blocks per head and query scored 7.922 test perplexity. The equivalent fixed policy scored 7.992. Opening two dynamically brought the score to 7.888, near the original 7.877. This is a tradeoff between prediction quality and the number of attention scores. The measured runtime also includes the routing and data movement.

## The operator

Use the [PyTorch implementation](witthier/attention.py) on **fully visible** keys. Each query and head scores contiguous source blocks by $q^T\bar k / \sqrt d + \log m$, where $m$ is the number of tokens in the block. For a requested number of blocks, open those with highest scores. Gather their individual keys and values and compute their token scores. Replace the selected summaries with these scores, then use a single softmax over all remaining summaries and opened tokens. Unopened blocks contribute their mean value. A partial block uses its true count. Scores for padding are excluded.

The logarithm preserves multiplicity. If all keys within an unopened block agree, its replacement is exact for any values because all token logits in that block agree. More generally the proxy for a block's mass is a lower bound by convexity of the exponential. That bound can be loose for an isolated high score. The selection rule has no guarantee of optimal task loss.

The encoder's self-attention and decoder's cross-attention see all source positions. The decoder's causal self-attention remains conventional throughout, including cached generation. The static comparison opens the query's own block and then preceding blocks with wraparound in the encoder. For cross-attention it opens the last source blocks. Both treatments compute every coarse score. Only the dynamic policy uses top-k. There are no new trainable parameters, no calibration, no fine-tuning and no choice based on test data.

~~~python
import torch
from witthier.attention import hierarchical_attention, route_model, score_count

q, k, v = torch.randn(3, 2, 4, 32, 24)
out = hierarchical_attention(q, k, v, block=8, refine=1)
assert out.shape == q.shape and score_count(32) == 12

# With an existing wittrank-compatible encoder-decoder named model
# routed = route_model(model, mode="dynamic", block=8, refine=1).prepare()
# with torch.no_grad():
#     logits = routed(source_ids, decoder_prefix)
#     ids = routed.generate(source_ids)
~~~

The adapter copies the model, retaining the same weights. Apply it on load or after exporting dense weights. The policy is external to the weights. The standalone operator accepts batch × heads × tokens × channels tensors. Call it only when all keys are visible to every query. The adapter assumes conventional wittrank source layers with their usual QKV, output and rotation semantics.

## Measured prediction quality

Frozen Tiny Shakespeare checkpoints on the prior three seeds 35, 58 and 81. Same 32-character source, 32-character targets, 55,712 scored characters per split. Means of per-seed perplexity, lower is better. Every entry in the table is test perplexity. The [raw data](results/attention.json) include validation, accuracy, input checksum and individual seeds.

| Checkpoint | Full | Static 1 | Dynamic 1 | Static 2 | Dynamic 2 |
|---|---:|---:|---:|---:|---:|
| Dense 96 | 7.8770 | 7.9918 | 7.9221 | 7.9460 | 7.8878 |
| Previous flat joint8 | 8.2703 | 8.3500 | 8.3014 | 8.3094 | 8.2816 |
| Previous fixed tree | 8.4916 | 8.5923 | 8.5451 | 8.5425 | 8.5156 |
| Previous online tree | 8.3160 | 8.4200 | 8.3703 | 8.3721 | 8.3383 |

Dynamic 1 even beat Static 2 on the mean for three of four checkpoint families, though the margin was tiny for the online tree. Full attention retained the best mean prediction quality in each family. The 24 comparisons reuse seeds, weights and data, so they are correlated.

Each routed query computes 4 summary dots plus either 8 or 16 fine dots. That gives 12 or 20 in place of 32. Counting both routed layers, all four heads and the decoder's unchanged 528 permitted causal pairs per head gives 5,184 or 7,232 logical query-key dots per window, compared with 10,304 in the original. **The reduction is 49.7% or 29.8% across all attention layers.** This counts logical scores, excluding projections, pooling, top-k, gathering, softmax, value aggregation and any internal padding of fused PyTorch kernels.

## CPU speed

Median of three seed medians, in ms. Nine timed calls after two warmups, rotating policy order, one thread, PyTorch float32, arm64. The two forward columns measure 32 source plus 32 target characters. Generate includes encoding and 32 cached greedy steps. [Individual measurements](results/attention-speed.json) also cover Static 2 and Dynamic 2 and include the runtime metadata.

| Model and routing | Forward 1 | Forward 16 | Generate 32 |
|---|---:|---:|---:|
| Dense full | 0.327 | 1.497 | 3.949 |
| Dense static 1 | 0.510 | 2.424 | 5.975 |
| Dense dynamic 1 | 0.511 | 2.582 | 5.953 |
| Flat full | 0.651 | 3.324 | 6.871 |
| Flat static 1 | 0.839 | 4.261 | 8.901 |
| Flat dynamic 1 | 0.840 | 4.415 | 8.881 |
| Fixed tree full | 0.812 | 3.686 | 9.705 |
| Fixed tree static 1 | 1.000 | 4.641 | 11.807 |
| Fixed tree dynamic 1 | 0.998 | 4.781 | 11.747 |
| Online tree full | 1.065 | 4.338 | 12.681 |
| Online tree static 1 | 1.254 | 5.290 | 14.722 |
| Online tree dynamic 1 | 1.253 | 5.442 | 14.695 |

The fused PyTorch reference wins at 32 characters. Routing requires extra tensor operations, gathers and softmax. Cached decoding reuses projected source keys and values but recomputes block summaries on each step.

## Where could it help?

A separate **synthetic single-head** test uses 24 channels and independent standard Gaussian queries, keys and values, one seed (35). Open one block per query. Block width tracks the square root of sequence length with a floor of eight. Values below are milliseconds and the dynamic approximation's Frobenius error relative to the full output. This measures the attention operation alone.

| Length | Block | Full | Static | Dynamic | Relative error |
|---:|---:|---:|---:|---:|---:|
| 32 | 8 | 0.007 | 0.080 | 0.074 | 59.3% |
| 256 | 16 | 0.098 | 0.169 | 0.185 | 76.6% |
| 1,024 | 32 | 1.270 | 1.609 | 1.897 | 80.4% |
| 4,096 | 64 | 20.212 | 7.625 | 8.075 | 82.3% |

At 4,096 the dynamic kernel was about 2.5 times faster than full attention. **Its error there is substantial.** The technique needs meaningful grouping. The gathered K and V tensors each store up to one block per query for this policy. Memory can exceed the fused full-attention implementation's workspace even when the number of scores falls.

### A failure and a repair

[Additional synthetic probes](results/attention-probe.json) reuse the 4,096-token Gaussian keys and values. Add four times a shared random prototype of norm $\sqrt{24}$ to each key in one block, with a different prototype for each block. Each query equals a uniformly chosen prototype. Dynamic error drops to 0.020% while the static control gives 75.8%. Add the same signal to only the first key in each block and dynamic error rises to 83.1%. The mean hides that single key.

This motivated the optional `mode="salient"` guard. Each query scores the largest-norm key in each block in addition to the summary. The larger of the two log scores determines priority. That key only affects routing, so an unopened block still contributes its mean. The guard brought the single-key error to **0.157%** and the independent Gaussian error remained 82.0%. There is no guarantee that the largest-norm key has the strongest alignment with the query.

The [follow-up language experiment](results/attention-salient.json) uses one opened block plus four extra key scores per source query, 6,208 logical scores overall (39.8% fewer than full). [Full-model timings on the new compressed model](FINDINGS.md#end-to-end-speed) include this additional policy.

| Checkpoint | Full | Dynamic 1 | Salient 1 |
|---|---:|---:|---:|
| Dense | 7.8770 | 7.9221 | 7.8900 |
| Flat | 8.2703 | 8.3014 | 8.2744 |
| Fixed tree | 8.4916 | 8.5451 | 8.5039 |
| Online tree | 8.3160 | 8.3703 | 8.3297 |

The guard recovered much of the lost language quality on this corpus. A larger evaluation with naturally long contexts is still needed.

## Reproduction

Assignment base `4139cae1322ade352f797564576cad01268fa247`. The benchmark reads the archived rank-lm and rank-tree sibling checkpoints, plus the pinned corpus under `dist/`. From this directory, with the project dependencies installed, run the following. Keep the machine idle for the timing command.

~~~sh
python3 -B -m unittest discover -s tests -p test_attention.py -v
python3 -B -m examples.attention
python3 -B -m examples.attention --speed
python3 -B -m examples.attention --probe
python3 -B -m examples.attention --salient
~~~

The tests cover explicit repeated-key and gradient comparisons, variable-length blocks, exact fallback, input dependence, an isolated high key, causal prefix invariance and incremental decoding. These are numerical checks and an elementary argument about repeated keys.
