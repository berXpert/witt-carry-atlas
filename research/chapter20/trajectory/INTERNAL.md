# An adapter inside Qwen3 4B Instruct

**Changing the last feedforward layer improved next-token prediction on our held-out Shakespeare windows.** At rank two this used 27,136 trainable parameters, 40.1% fewer than our earlier readout adapter. The gain persisted when both methods were allowed to change the same 256 vocabulary entries.

[Library](wittpath/internal.py) · [Feature cache](examples/internal_cache.py) · [Full training](examples/internal_fit.py) · [Restricted training](examples/internal_restricted.py) · [Live check](examples/internal_live.py) · [Score replay](examples/internal_report.py)

## Matched results

Perplexities are arithmetic means over the six seeds in the previous Qwen3 Instruct follow-up. Lower is better. The selected column uses the checkpoint with minimum validation loss, and the last column always uses step 80. The frozen score comes from the native model.

| Adaptation | Trainable | Logits allowed to change | Validation | Selected test | Step 80 test |
|---|---:|---:|---:|---:|---:|
| Frozen | 0 | 0 | 50.240 | 52.665 | 52.665 |
| Previous fixed readout, rank 16 | 45,312 | 256 | 47.077 | 49.643 | 49.643 |
| Previous pairwise readout, rank 16 | 45,312 | 256 | 47.256 | 49.684 | 49.684 |
| Restricted internal, rank 2 | 27,136 | 256 | 45.291 | 47.994 | 47.999 |
| Restricted internal, rank 4 | 51,712 | 256 | 44.653 | 47.582 | 47.538 |
| Fixed internal, rank 2 | 27,136 | 151,936 | 43.854 | 46.762 | 46.764 |
| Fixed internal, rank 4 | 51,712 | 151,936 | 43.036 | 46.150 | 46.138 |
| Pairwise internal, rank 4 | 51,712 | 151,936 | 42.982 | 46.020 | 46.010 |

The full rank-two adapter lowered mean test perplexity by 5.80% relative to the previous fixed readout. At rank four, bounded pairwise rotations lowered mean test perplexity by 0.28% relative to the same internal adapter with fixed factors. Pairwise won on 5 of six seeds with a paired mean difference of -0.129 and a sample standard deviation of 0.111. The small incremental change is exploratory. Most of the improvement was already present in the fixed internal arm.

**A control for vocabulary coverage.** The earlier readout could change only the 256 most frequent training targets. The full internal adapter influences the entire vocabulary through a frozen projection. To separate these effects, we retrained the same internal correction from scratch and applied only its 256 corresponding logit changes, leaving every other logit fixed. Cross entropy still includes the other 151,680 logits through the earlier cache's log-sum-exp bucket and target correction. The restricted rank-two run beat the prior fixed readout on all six seeds, by 3.32% on average. This comparison also changes input features, gain, initialization and parameterization, so it does not isolate one cause. Restricting eligible outputs after the correction is a diagnostic that needs an unchanged reference branch.

## What the library trains

Let x be the 9,728-dimensional SwiGLU output in block 35 and h the 2,560-dimensional residual just after adding that block's feedforward output. The adapter computes

~~~text
h' = h + 3.75 × (U D x + b)
logits' = E × (gamma ⊙ RMSNorm(h'))
~~~

E is Qwen's tied vocabulary matrix. The model changes **before** its final normalization. Training backpropagates through both the full vocabulary head and that normalization. The original model, including all 36 blocks and E, stays frozen. We chose a fixed scale near the training RMS ratio 18.879 / 5.037, without tuning it per seed.

`InternalAdapter(features, width, rank, gain=...)` takes the two activation tensors as inputs. Start U and b at zero and D at standard Gaussian divided by the square root of feature width. This keeps the initial function unchanged. The number of trainable scalars is `rank × (features + width) + width`. For a compatible floating-point projection, calling `adapter.fold(weight, bias)` returns the updated matrix and bias on a copy. The [unit tests](tests/test_internal.py) compare predictions and gradients against directly folding into a dense projection, including after pairwise changes. Quantized GGUF deployment would require a separate bias and quantization treatment. The live check uses the residual addition directly.

For a frozen projection with input `features` and skip connection `skip`, train the small adapter as follows. The tensors may have arbitrary batch and sequence dimensions as long as they align. Only the adapter enters this optimizer.

~~~python
import torch
from wittpath.internal import InternalAdapter

adapter = InternalAdapter(9728, 2560, rank=4, gain=3.75)
optimizer = torch.optim.AdamW(adapter.parameters(), lr=0.0005)
for features, frozen_output, targets in cached_batches:
    optimizer.zero_grad(set_to_none=True)
    hidden = adapter(features, frozen_output)
    loss_after_frozen_head(hidden, targets).backward()
    torch.nn.utils.clip_grad_norm_(adapter.parameters(), 1.)
    optimizer.step()
~~~

Here `frozen_output` includes the skip connection. The [complete training script](examples/internal_fit.py) implements the downstream full-vocabulary loss.

## Does the trajectory controller work inside the adapter?

We also tested the new [execution scales](wittpath/frames.py) on the restricted rank-four arm. The [path replay](examples/internal_path.py) chose powers of two at steps 16, 32, 48 and 64. At each opportunity it used 64 fresh training positions (generator seeded at seed + 7,000). A private model and optimizer took four auxiliary steps (seed + 6,000), scoring the hidden projection's squared error under simulated signed four-bit rounding at horizons 0, 1 and 4. The first lookahead included the planned optimizer restart. Real training kept full precision and the same optimizer coordinates.

**All 60 recorded validation losses and six final test losses matched the original unframed runs exactly.** The chosen scales changed 11 times in 24 opportunities, including returns to identity. The path search differed from the immediate-only choice twice. With only four bottleneck channels, uniform rounding was already competitive. At step 80, mean test perplexity was 47.5383 unrounded, 47.5397 with uniform four-bit rounding, 47.5472 with the last immediate-only scales and 47.5450 with the last path scales. Only seed 104 used nonuniform scales at the last checkpoint. This demonstrates a trajectory-preserving intervention, with no measured advantage over uniform rounding here. The simulated rounding covers just the adapter bottleneck. It does not quantify end-to-end low-precision savings.

## Native-model verification

The Ollama manifest for `qwen3:4b-instruct-2507-q4_K_M` here resolves to Qwen3 4B Instruct 2507. [Cache metadata](results/internal-cache.json) pins the manifest digest, text hash and token hashes. We used llama-cpp-python 0.3.38 on Metal directly and captured the actual `ffn_swiglu-35` and `l_out-35` tensors. No server or model files were changed. The adapter is downstream of all causal attention, so the frozen features do not need to be recomputed at each optimizer step.

For fast differentiable training we read the tied Q6_K weight from the same file, dequantized in blocks and used float16 matrix products on Metal. RMSNorm with epsilon 10⁻⁶ and the loss use float32. This approximates the native quantized head. At initialization the reconstructed test perplexity was **52.66293** versus **52.66451** native. Two of 2,848 test argmaxes differed. The maximum absolute token loss difference was 0.01187 nats or less. [Baseline measurements](results/internal-baseline.json) include validation.

For a direct check, we inserted the selected rank-four seed-104 adapter during an actual full forward pass using llama.cpp's graph callback. It changes only the transient last-block residual. All 5,012 validation and test features were checked against the cache before applying the update. **Native test perplexity was 45.89040, versus 45.88921 in cached evaluation.** The adapter changed 594 test argmaxes relative to the frozen model. The absolute mean NLL differences between native and cached adapted runs were 0.000054 nats or less on both splits. This [live replay](results/internal-live-fixed-104.json) covers one fixed adapter. Other adapted scores use the differentiable head.

## Protocol and limits

* The [previous readout records](results/internal-reference.json) are from commit `821aee3ea96ce530dffd0fd2e5145eafc2f7f3ea`. This study began at `7c91cbed57000bd261484ec819092edbd95a63ec`. The cache matches the earlier split lengths, native token hashes and mean native NLL on every split.
* Use the pinned Tiny Shakespeare corpus and a contiguous 90/5/5 split. For each split exclude any 320-character window intersecting the earlier pilot windows, then select evenly from the remaining nonoverlapping grid. The 96/24/32 excerpts give 8,181/2,164/2,848 targets. Reset context between excerpts, verify tokenizer round trips and score every token after the first.
* Seeds 104, 127, 150, 173, 196 and 219. Each run draws 64 training positions with replacement for 80 updates using seed + 1,000. CPU float32 AdamW at 0.0005 with default moments and weight decay 0.01, norm clip 1 and a common fresh optimizer after step 16. Evaluate validation every eight updates. The paired variant starts tracking at the restart and checks every four updates using the existing `PairwiseBasis` defaults of 0.08 radians and correlation threshold 0.08. Each change checks 16 training residuals with a relative norm cutoff of 10⁻⁵. Step 80 changes have no subsequent learning effect.
* The earlier readouts used normalized final hidden states. Their pairwise arm included additional one-time calibration. The new internal pairwise arm starts from exactly the same initialized factors and first 16 updates as its fixed control. We did not introduce another calibration step.
* Extraction took about 48 seconds and preparing the full head took about six seconds once. For the fixed rank-four arm, the median cached training loop took 14.83 seconds, or 24.68 seconds including validation and test scoring. The restricted rank-four run took a median 1.02 seconds including validation with both feature caches prepared. This speed difference reflects the vocabulary computation, distinct CPU and Metal kernels, and cache reuse. Other jobs shared this machine. These measurements give no estimate of end-to-end generation throughput.
* All seeds share evaluation windows. The restricted experiment followed the initial full runs. This is exploratory short-context literary domain adaptation with possible pretraining overlap. It supplies no evidence about instruction following, unrelated domains, long contexts or full-model tuning. Nanochat and GPT-2 benchmark perplexities use different tokenizers and contexts.

## Replay

Run `python3 -B -m examples.internal_report` for the archived comparison using only standard Python. To rerun the costly measurements, use the main experiment environment, the pinned local Qwen3 Instruct GGUF via its Ollama manifest, an Apple Silicon Metal host, and the earlier matched Qwen cache. The callback uses private llama.cpp graph names and the macOS native library from the pinned Python build. It checks the layout and rejects unsupported versions. It is specific to this experiment. The adapter library itself depends only on PyTorch and the existing research packages.

~~~sh
prev=../../../../witt-vela-moving-basis/research/chapter20/moving-basis
python3 -m pip install gguf==0.19.0 llama-cpp-python==0.3.38 --extra-index-url https://abetlen.github.io/llama-cpp-python/whl/metal
export VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1
python3 -B -m unittest discover -s tests -p test_internal.py -v
python3 -B -m examples.internal_cache
python3 -B -m examples.internal_fit
python3 -B -m examples.internal_live
python3 -B -m examples.internal_restricted "$prev/dist/qwen-repeat-instruct.pt"
python3 -B -m examples.internal_path "$prev/dist/qwen-repeat-instruct.pt"
python3 -B -m examples.internal_report --archive "$prev/results"
python3 -B -m examples.internal_report
~~~

The previous `examples.qwen_cache --replication --labels instruct` can regenerate the earlier cache from its worktree. The strict audit checks the archived file digest, which can vary across builds. Rebuild the corresponding readout records if reserializing the earlier cache. The new raw activations and adapter checkpoints remain under ignored `dist/internal/`. All original weights remain in their existing location.
