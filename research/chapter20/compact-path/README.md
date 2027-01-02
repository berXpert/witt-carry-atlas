# wittstep · Which computations can a model skip while preserving learning?

[Findings](FINDINGS.md) · [Larger WikiText-2 benchmark](LONG.md) · [Integer inference](NATIVE.md) · [Signed copies](ORBITS.md) · [Reproduce](REPLAY.md)

**Skip the unscored rows after the last attention mix. Preserve how parameter gradients are summed.** In paired CPU language modeling, this reduced the work of the last attention output projection, MLP and vocabulary head. The previous compact nanochat took 75.90 ms per update, the new version 74.25 ms and conventional dense nanochat 90.28 ms. The compact and new models finished with identical parameter bytes on six Shakespeare and three WikiText-2 runs. The dense and compact models learn differently.

The Chapter 20 question is what information must survive a change of representation for a future operation. Here the future operation is an optimizer step. Two factors can give almost the same predictions as their product yet train quite differently. A row whose output cannot reach a supervised position can instead be omitted. The backward pass still has to account for how floating-point operations are grouped. These are finite engineering experiments inspired by the chapter.

## Use the training path

With the [pinned upstream GPT](REPLAY.md) and either dense or ordinary fitted projections, replace the suffix slice in a next-token objective. Construct `targets` from a separate, shifted sequence. In this study `ids` has shape (4, 127) and `targets` has shape (4, 64).

~~~python
import torch
from torch.nn import functional as F
from wittstep import suffix_logits

optimizer.zero_grad(set_to_none=True)
z = suffix_logits(model, ids, targets.size(1))
loss = F.cross_entropy(z.flatten(0, 1), targets.flatten())
loss.backward()
torch.nn.utils.clip_grad_norm_(model.parameters(), 1., error_if_nonfinite=True)
optimizer.step()
~~~

The [suffix implementation](wittstep/suffix.py) takes ordinary token IDs. It uses every prefix key and value and returns only the requested predictions. The default `stable=True` keeps the original reduction lengths for weights and biases. If every position is supervised, the whole model runs as usual. Floating-point equality depends on backend, dtype, dimensions and the exact model. Verify a paired run before relying on it elsewhere.

Use the specified GPT revision, CPU FP32, ordinary eager execution, a nonempty suffix and one caller at a time. The routine temporarily replaces modules and restores them even when evaluation raises. It assumes the original squared-ReLU final MLP and pointwise output operations. Do not use with custom forward logic, hooks, checkpointed recomputation, KV caches, compiled graphs, concurrent forwards or additional losses on omitted positions. The native deployment modules and the training shortcut are separate execution choices.

## Choose a representation

| Goal | Library entry point | Evidence and limitations |
|---|---|---|
| Preserve learning in a suffix objective | `suffix_logits` | Matched final weights in nine compact replays. Works on the dense reference too. |
| Keep factor parameters while changing multiplication order | `reassociate` | Same exact-arithmetic function. Changed FP32 trajectories. |
| Remove expensive pairs permanently | `fold_expensive`, `choose_products` | Faster in some settings. Restart the optimizer. The short preview sometimes accepted damaging folds. |
| Identify duplicate signed coordinates | `find_orbits`, `fold_orbits`, `orbit_clip_`, `expand_orbits` | Preserves multiplicities and per-copy AdamW state under [specified symmetry](ORBITS.md). No such copies found in our ordinary checkpoints. |
| Decode one token at a time | `native_model`, `mixed_native_model` | Optional packed C++17 kernel. Fastest practical high-quality variant here uses 8-bit weights and intermediate activations. Inference only. |

[Projection costs and selectors](wittstep/products.py) work with the previous `wittalgebra.observe.IOProjection`. Transformations create independent models. The [selection example](examples/reduce.py) supplies probes, fresh optimizers and training batches. The [native example](NATIVE.md) uses calibrated factors, training-only calibration for mixed precision and inference mode.

## Run the demos

From the extracted local archive, with Python 3.12, PyTorch, NumPy, SciPy, threadpoolctl and tokenizers installed, run the following. The source checkout instructions are in [REPLAY.md](REPLAY.md).

~~~sh
python3 -m pip install --no-index --no-deps wheels/*.whl
python3 -B -m examples.demo
python3 -B -m examples.report
python3 -B -m unittest discover -s tests -v
~~~

The optional language demo requires the upstream nanochat files in `dist/upstream`. The archive includes a Shakespeare tokenizer, the seed-35 compact model, the model trained after folding all expensive pairs, and the previous scale-calibrated deployment for 8-bit inference. These are small research models trained from scratch. Greedy decoding repeated newlines on the default prompt. The demo uses seeded sampling, and the generated text can be incoherent. The native path compiles locally on first use.

~~~sh
export NANOCHAT_DTYPE=float32 PYTHONPATH=.:dist/upstream
python3 -B -m examples.large_demo --prompt "What is thy name?"
python3 -B -m examples.large_demo --path dist/run-fold-35.pt
python3 -B -m examples.large_demo --native
~~~
