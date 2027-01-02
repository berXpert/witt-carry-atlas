# wittdyn · Which representations preserve optimizer dynamics?

[Findings](FINDINGS.md) · [Reproduction](REPLAY.md) · [Automatic token dependencies](DEPENDENCIES.md) · [Dormant embeddings](LAZY.md) · [Integer training](PRECISION.md)

**Start with `partition_adamw` for the tested CPU model.** It uses ordinary PyTorch AdamW and automatically checks when the local fused implementation agrees with the original. In paired Shakespeare timing trials, a compact step took 70.31 ms versus 75.66 ms for the previous compact path and 92.09 ms for conventional nanochat. This preserves the earlier factorized reference, whose trajectory differs from dense training. See the [measured limits](FINDINGS.md).

## Try the library

For an existing compact model with contiguous CPU FP32 parameters, create the optimizer before starting a fresh continuation. The first call runs a small deterministic test on synthetic inputs. No native compiler is needed for this path.

~~~python
import torch
from torch.nn import functional as F
from wittdyn import partition_adamw
from wittstep import suffix_logits

opt = partition_adamw(model.parameters(), lr=0.0015)
for ids, targets, lr in stream:
    for group in opt.param_groups:
        group["lr"] = lr
    opt.zero_grad(set_to_none=True)
    logits = suffix_logits(model, ids, targets.size(1))
    loss = F.cross_entropy(logits.flatten(0, 1), targets.flatten())
    loss.backward()
    torch.nn.utils.clip_grad_norm_(model.parameters(), 1., error_if_nonfinite=True)
    opt.step()
~~~

`suffix_logits` is specific to the [pinned nanochat GPT](REPLAY.md) and a suffix objective. An ordinary full forward also works with this optimizer. Keep the same model parameter order for gradient clipping. Schedule all groups. Save and load with the same partition. A prior one-group state dictionary cannot be directly restored into a two-group optimizer. For warm single-group AdamW checkpoints the native `StreamAdamW` implementation accepts compatible default FP32 state dictionaries and can export via `as_torch()`.

## Use the history to choose factor coordinates

After at least one complete update, pass the active model and optimizer to the selector. It reads second moments of the two factors in each independent `IOProjection`. It keeps optimizer state and parameters in a fixed coordinate system. Use the returned object for the forward within the usual training step. Autograd then maps gradients back before clipping. Repeat discovery between complete steps when appropriate.

~~~python
from wittdyn import discover_frame

frame = discover_frame(model, opt)
logits = frame.call(model, ids, forward=lambda net, x: suffix_logits(net, x, 64))
print(frame.before, frame.after)
~~~

The objective measures squared gradients in execution coordinates. It does not predict language quality. A scale can be useful for one downstream operation and harmful for another. `frame.export(model)` gives an independent deployment copy. Training that copy with ordinary AdamW directly changes the optimizer coordinates. Use eager mode, no checkpointed recomputation, no shared factors or concurrent forwards. The transformed representation has extra runtime cost.

| Question | Entry points |
|---|---|
| Can an update run in a single pass? | [StreamAdamW](wittdyn/stream.py), [C++ kernel](wittdyn/stream.cpp), [partition_adamw](wittdyn/partition.py) |
| Which factor scales preserve the canonical update? | [discover_frame](wittdyn/frame.py) |
| How much prefix information does a loss need? | [dependency_plan, RowProgram, calibrate_suffix](wittdyn/depend.py) |
| When can unused embedding rows wait? | [LazyEmbeddings](wittdyn/lazy.py) |
| Can the model train with integer factors? | [integer_training, integer_forward](wittdyn/precision.py), [packed_weight_error](wittdyn/precision_error.py) |

## Local demonstration

From the extracted archive with Python 3.12, PyTorch, NumPy, SciPy, threadpoolctl and tokenizers available, install the bundled wheels offline. See [source setup](REPLAY.md) for use from a checkout.

~~~sh
python3 -m pip install --no-index --no-deps wheels/*.whl
python3 -B -m examples.demo
python3 -B -m examples.report
python3 -B -m unittest discover -s tests -v
~~~

The optional language examples require the pinned nanochat source. The native C++17 paths compile locally on first use. Three seed-35 Shakespeare checkpoints are included. The integer demo packs the FP32 master from the late four-bit training run on load. Sampling uses a fixed seed. These small models can generate repetitive or incoherent text.

~~~sh
export PYTHONPATH=.:dist/upstream NANOCHAT_DTYPE=float32
python3 -B -m examples.large_demo
python3 -B -m examples.large_demo --path dist/model-rms16-35.pt
python3 -B -m examples.large_demo --native
~~~
