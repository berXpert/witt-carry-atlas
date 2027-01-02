# Learning projections from observed responses

**Ten Transformer projections can be replaced without reading their weights.** The model runs on training inputs while hooks collect the input and output of each projection. A second comparison with the running model measures how much each candidate changes next-character probabilities. At a 358,916-byte model budget, the mixture of ranks selected this way gave 7.9485 mean test perplexity immediately, against 7.8770 for the original 819,716-byte dense model.

The [library](wittalgebra/observe.py) learns ordinary low-rank affine maps. Every projection has its own data-derived input and output directions. Channel groups and a shared basis were unnecessary in this experiment. Its execution path uses two PyTorch linear calls per projection, with an optional dense fold. The 56.2% saving is in deployed tensor state.

## How to apply it

~~~python
import torch
from torch import nn
from wittalgebra.observe import capture_io, project_layers, sensitivity_costs, allocate_ranks

torch.manual_seed(35)
net = nn.Sequential(nn.Linear(32, 64), nn.GELU(), nn.Linear(64, 16)).eval()
modules = {"0": net[0], "2": net[2]}
with torch.no_grad(), capture_io(modules) as io:
    for _ in range(8):
        net(torch.randn(64, 32))
paths = {k: moments.fit() for k, moments in io.items()}
x = torch.randn(128, 32)
reference = net(x).detach().log_softmax(-1)
def divergence():
    return nn.functional.kl_div(net(x).log_softmax(-1), reference,
                                reduction="batchmean", log_target=True)

costs = sensitivity_costs(modules, paths, divergence)
ranks = allocate_ranks(paths, 1600, losses=costs)  # scalar coefficients, biases included
layers = project_layers(paths, ranks)
for name, replacement in layers.items():
    net[int(name)] = replacement
net.eval()
print(ranks, sum(p.numel() for p in net.parameters()))
~~~

Use `IOMoments().add(x, y)` when activations arrive as data. A generic hook works with a single floating input and a single floating output preserving leading axes. We also handle the earlier language model's optional start and end indices for stacked projections. All distinct slices must form a disjoint cover. Supply a mapping of module names to part counts for stacked outputs. Collect the same slices when measuring sensitivity. For direct fitting without repeated model calls, omit the `losses` argument and use the activation-energy objective.

Observation sites must expose the underlying activations. For the language experiment the untouched embedding, positions, layer normalizations and vocabulary readout are copied, and attention and GELU keep their original code. The original model is still needed to generate calibration examples and score sensitivity. This is layer substitution. A logits-only API is insufficient for these hooks.

Run the teacher in deterministic evaluation mode without competing hooks or stateful caches. Sensitivity scoring uses a temporary output override hook, removed even on exceptions. For non-CPU or non-float32 modules, pass matching `device` and `dtype` to `sensitivity_costs` and `project_layers`. The fitted modules own independent trainable parameters. Construct any optimizer after replacement. Save a map's `state_dict()` and `projection_layout(map)`, then call `load_projection(state, layout)`. [The demo loader](examples/observe_demo.py) handles complete model checkpoints.

## Regression and rank allocation

Let centered rows of X and Y be observations, with N rows and d input channels. The [streaming accumulator](wittalgebra/observe.py) merges counts, means, centered input Gram matrices, input-output cross moments and scalar output energy. The merge includes the between-batch mean correction. It keeps no full activation history. Sufficient statistics use CPU float64.

For a rank bound r, minimize

$$\|Y-XB\|_F^2+\lambda\|B\|_F^2,\qquad
\lambda=10^{-6}\,\operatorname{tr}(X^T X)/d.$$

Factor $X^T X+\lambda I=LL^T$ using Cholesky. Completing the square gives an objective differing from $\|L^T B-L^{-1}X^T Y\|_F^2$ by a constant independent of B. Left multiplication by the invertible factor preserves rank. Hence if $L^{-1} X^T Y=U S V^T$, a minimizing coefficient matrix is

$$ B_r=L^{-T}U_r S_r V_r^T.$$

Split the singular values' square roots equally between the two learned factors, then choose the intercept to match the measured output mean. Positive ridge handles constant linear combinations of channels. If every observed input is identical, the estimator rejects the map. The full-rank regression can match held-out predictions despite nonidentifiability of individual teacher weights.

A rank-r model with input width d and output width m costs $r(d+m)+m$ coefficients. For each candidate, estimate an additive cost in three ways.

* **Energy.** Centered output energy minus the retained squared singular values, divided by sample count. This minimizes the sum of per-map regularized errors.
* **Relative.** Divide that cost by centered output energy per sample. This gives similar importance to weak and strong maps.
* **Sensitivity.** Substitute one map into the running teacher, then measure mean forward KL divergence from the teacher's next-character distribution to the substituted network on 32 extra training windows. For the separately called query and key/value modules, use the full regression for the companion slice. Try ranks 2, 4, …, 48 on each of 11 segments, giving 264 candidate forwards. This can charge downstream mistakes where local error understates their effects.

An integer dynamic program computes the optimal sum of the supplied costs under the scalar budget. Its state tracks feasible costs after dividing by their greatest common divisor. The sensitivity objective is a proxy. Interactions among simultaneously replaced maps can invalidate an additive estimate. Ranks near the upper cutoff suggest there may be value in extending the candidate family. The implementation also accepts arbitrary positive candidate ranks up to the minimum channel width.

The fitting process needs $O(d^2+dm)$ storage per map, in addition to the source model, factors and temporary arrays. In the width-96 study the sufficient statistics alone took 2,751,832 bytes. A large GPU Transformer would need a memory and transfer strategy before using these CPU hooks at scale. The DP also scales with the reduced budget. None of these fit-time costs are included in deployed tensor bytes.

## Language benchmark

The earlier one-layer encoder and one-layer decoder use width 96, four heads, 65 characters, 32 past characters and 32 causal targets. The corpus is Tiny Shakespeare with a contiguous 90/5/5 split. Seeds are 35, 58 and 81. Each held-out split has 55,712 scored characters per seed. Perplexities are arithmetic means over runs. Lower is better.

At each checkpoint, the training-only sampler uses seed 9000 plus model seed. Eight batches of 32 windows yield 8,192 activation rows for each of eleven maps. Both self-attention QKV stacks are fitted jointly. Cross-attention uses one regression on decoder queries and another on key/value outputs for encoder memory. The next batch of 32 training windows measures sensitivity. A further batch serves only to diagnose logit mismatch. No target labels enter the regressions, rank allocation or teacher-only refinement. The supervised continuation arms use the stated additional training targets. The corpus training draws are with replacement.

The prior checkpoint comparisons include the exact same 358,916-byte deployment budget. Of 89,729 float32 scalars, the replacements consume 69,696, including 1,728 intercepts. Full-rank regression folded into dense matrices takes 824,324 bytes because it fits intercepts even on the originally bias-free attention maps.

### Fitting the 1,200-update teacher

[Runner](examples/observe.py) · [seed 35](results/observe-35.json) · [seed 58](results/observe-58.json) · [seed 81](results/observe-81.json)

| Method | Validation PPL | Test PPL | CPU batch 16 | Generate 32 |
|---|---:|---:|---:|---:|
| Conventional dense teacher | 7.5130 | 7.8770 | 1.472 ms | 4.036 ms |
| Full affine regression folded dense | 7.5129 | 7.8770 | 1.511 ms | 3.825 ms |
| Relative-energy budget | 8.3388 | 8.6509 | 1.511 ms | 4.060 ms |
| Absolute-energy budget | 7.8439 | 8.1919 | 1.530 ms | 4.079 ms |
| **Sensitivity budget, immediate** | **7.5953** | **7.9485** | **1.519 ms** | **4.215 ms** |
| Prior directly trained interleaved tree | 7.8053 | 8.1269 | 3.969 ms | 10.489 ms |
| Sensitivity + 300 teacher-only updates | 7.5544 | 7.9071 | 1.519 ms | 4.191 ms |
| Sensitivity + 300 labeled updates | 7.4032 | 7.6926 | 1.514 ms | 4.172 ms |
| Prior selected tree + 300 labeled updates | 7.4885 | 7.7870 | 3.845 ms | 10.463 ms |
| Dense + 300 labeled updates | 7.3054 | 7.6522 | 1.472 ms | 4.044 ms |

The prior selected tree scored 8.3171 immediately after its fit, from the archived equal-byte results. The new sensitivity fit reduced the mean diagnostic KL from 0.0542 under absolute-energy allocation to 0.0110. The full regression gave mean relative logit error 0.00175 on fresh training diagnostics. Its near-identical mean test score does not imply identical outputs. Median capture and regression time was 0.104 s and the sensitivity search added 0.831 s. Search needs many complete model evaluations, unlike the passive energy version.

The sensitivity method assigned ranks 2–10 to encoder maps and 44–48 to decoder self-attention. The decoder feed-forward expansion received rank 48 in every seed. This leaves a clear empirical lesson on this corpus. Optimizing equal *relative* precision across layers uses too much capacity on weak contributions to the final prediction.

For the 300 additional updates, both teacher-only distillation and ordinary supervised training reuse the previous sampler seeded at 8000 plus seed, AdamW with 0.01 weight decay, 50 steps warming to 0.001 and cosine decay to 0.0001, gradient clipping at 1, batch 16. Both update the entire compact model. The teacher-only arm targets the teacher's next-character probabilities, incurring a teacher forward per batch. Logged input-window fingerprints match across those two arms. Supervised comparison models use the same training recipe and streams as the previous study.

### Equal 1,200 optimizer updates

[Matched runner](examples/observe_equal.py) · [seed 35](results/observe-equal-35.json) · [seed 58](results/observe-equal-58.json) · [seed 81](results/observe-equal-81.json)

We reproduced the dense prefix of 900 training steps, checked that its nine loss samples match the archived reference, fitted the sensitivity replacements, reset AdamW and used the same final 300 training draws as the prior experiment. All three 1,200-update input and target hashes match the archived baselines. Dense and selected-tree controls come from the prior equal-update checkpoints, rescored and retimed here. The new model scored 8.2714 immediately after fitting at step 900.

| Method | State bytes | Valid PPL | Test PPL | CPU batch 16 | Generate 32 |
|---|---:|---:|---:|---:|---:|
| Conventional dense with restart | 819,716 | 7.4830 | 7.8463 | 1.432 ms | 3.971 ms |
| Previous selected hierarchy | 358,916 | 7.6602 | 7.9843 | 3.810 ms | 10.169 ms |
| **Observed projections** | **358,916** | **7.5193** | **7.8562** | **1.492 ms** | **4.133 ms** |

At this budget the observed model used 56.2% fewer stored bytes than dense. Its mean test perplexity was 0.13% higher, with a reversal in the seed-35 comparison. The previous selected hierarchy trailed the observed model on every seed. The new model ran **2.55× faster than the prior compact tree** on batch 16, with a 4.2% latency penalty relative to dense. Runtime benchmarks use one PyTorch CPU thread on arm64 macOS, two warmups and nine rotating trials per task, then median across the three seed medians. Batch 16 means 16 paired windows, each with 32 source and 32 decoder characters. Generation includes the encoder and 32 cached greedy steps for one sequence. Model loading and fitting are excluded. Some host work overlapped.

Equal update counts do not equalize search costs. The older tree's calibration has 256 training windows. The new sensitivity policy uses an additional 32 replayed training windows, and 32 diagnostic windows do not influence its choices. Computation for candidate overrides includes the original model and candidate. Three seeds at one width and one short character corpus do not establish parity on larger models. Generated text can repeat.

## Replay

Assignment base `4139cae1322ade352f797564576cad01268fa247`. The [seven unit tests](tests/test_observe.py) check streaming moments, agreement with a separate augmented least-squares/SVD construction, optimality against exhaustive small allocations, split projections with inaccessible weights, failed hook cleanup, rank-deficient calibration and serialized projections. The matched script reloads each complete checkpoint, comparing its logits exactly and its generated token sequence. The demo requires only the supplied seed-35 checkpoint, PyTorch and library dependencies.

~~~sh
python3 -B -m unittest discover -s tests -p test_observe.py -v
python3 -B -m examples.observe_demo --prompt "What is thy name?"
python3 -B -m examples.observe_report
~~~

For full training replay the historical worktrees must contain their archived logs, checkpoints and pinned corpus. The runners use Python 3.12.13, PyTorch 2.14.1, NumPy 2.5.4 and local 0.1.0 wheels. They read the `rank-lm` corpus and teacher checkpoints, `rank-tree` window hashes, `learn-tree` matched teacher and selected-tree checkpoints, and `probe-tree` directly trained interleaved models. The Tiny Shakespeare checksum is `86c4e6aa9db7c042ec79f339dcb96d42b0075e16b8fc2e86bf0ca57e2dc565ed`. From this package directory with assertions enabled, regenerate the records and local checkpoints with the following commands.

~~~sh
python3 -B -m examples.observe
python3 -B -m examples.observe_equal
python3 -B -m examples.observe_report
~~~
