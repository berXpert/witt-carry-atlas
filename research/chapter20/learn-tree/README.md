# witthier · discover hidden channel groups

An extension to the Chapter 20 implicit matrix library. It infers binary partitions, fits low-rank interactions between siblings and exposes trainable PyTorch layers. The [experiment report](FINDINGS.md) compares against our prior `wittrank` and `witttree` models and a conventional encoder-decoder.

| What you have | Starting point | Evidence |
|---|---|---|
| A way to read selected entries of a large square operator with rank-one sibling interactions | `fit_entries`, `discover_axes` | [Hidden million-wide matrix](SKETCH.md) |
| Approximate entries with a known common leaf size | `witthier.robust.fit_noisy` | [Noise sweep](ROBUST.md) |
| A dense weight, including a rectangular or stacked QKV weight | `fit_ordered` | [Group and topology controls](FINDINGS.md#discovering-a-tree-in-a-dense-weight) |
| Training samples at a layer | Supply `covariance` to `fit_ordered` | [Activation-aware fitting](ACTIVATION.md) |
| A conventional `wittrank.LanguageModel` | `HierarchyLM.from_dense` | [Equal-update comparison](EQUAL.md) |
| Unmasked attention over visible source keys | `hierarchical_attention`, `route_model` | [Dynamic attention](ATTENTION.md) |

## Install

Use Python 3.9+ with PyTorch and NumPy. The versioned research wheels are local. From the extracted demo folder run `python3 -m pip install wheels/*.whl`. From a source worktree with the sibling wheels built, run

~~~sh
tree=../../../../witt-vela-rank-tree/research/chapter20/rank-tree
lm=../../../../witt-vela-rank-lm/research/chapter20/rank-lm
python3 -m pip install "$tree"/dist/witttree-0.1.0-py3-none-any.whl "$lm"/dist/wittrank-0.1.0-py3-none-any.whl '.[lm]'
~~~

The core requires `witttree`. The language model and calibrated flat control additionally require `wittrank`. The optional Metal path uses PyTorch with MPS shader compilation. See [replay](FINDINGS.md#replay) for the specific versions and commits.

## Try a hidden hierarchy

Run `python3 -B -m examples.demo` for a small shuffled operator. Use `--width 1048576` for the million-wide experiment. That demonstration creates a separate hidden reference and query service and uses more memory than the fitted model. Allow about 2 GiB of available memory for the process. To also sample the bundled checkpoints, add `--prompt "What is thy name?"`.

For your own operator, supply a callable returning entries at broadcastable arrays of indices. It must support random access. The exact method assumes generic nonzero directed rank-one sibling rectangles and a common leaf size. The following tiny example uses a dense matrix only to implement and verify the entry function.

~~~python
import numpy as np
import torch
from witthier import discover_axes, fit_entries

rng = np.random.default_rng(35)
a = rng.normal(size=(32, 32))
for i, j in [(0, 16), (16, 0)]:
    a[i:i+16, j:j+16] = np.outer(rng.normal(size=16), rng.normal(size=16))
a = a[rng.permutation(32)][:, rng.permutation(32)]
read = lambda rows, cols: a[rows, cols]
rows, cols, leaf = discover_axes(read, 32)
op = fit_entries(read, 32, leaf, order=rows, columns=cols)
x = torch.randn(32)
torch.testing.assert_close(op(x), torch.tensor(a, dtype=x.dtype) @ x)
~~~

With the same hidden order on both axes, use `op = fit_entries(read, width, leaf=None)` to infer depth and fit in one call. A failed split can raise `ValueError`. Always check independent entries or outputs. The [noise-tolerant option](ROBUST.md) makes more queries and requires a known leaf size.

## Fit an ordinary PyTorch layer

~~~python
import torch
from witthier import discover, fit_ordered

dense = torch.nn.Linear(96, 192)
calibration = torch.randn(256, 96)
moment = calibration.T @ calibration / len(calibration)
plan = discover(dense.weight, groups=4, budget=12)
layer = fit_ordered(dense.weight, 4, 12, bias=dense.bias, plan=plan, covariance=moment)
x = torch.randn(8, 96)
layer(x).square().mean().backward()
print(layer.ranks)
~~~

Omit `plan` for automatic discovery and omit `covariance` for ordinary weight fitting. Use the uncentered second moment in **original** coordinates. Pass `parts=3` for a stacked QKV projection with a common output order. A call like `layer(x,1,3)` computes just the K and V parts. The ordinary forward gathers inputs and restores output order. `layer.matrix()` is an explicit dense export without bias. The dense solver is offline and needs the full weight.

## Compress an encoder-decoder

~~~python
import torch
from wittrank import Config, LanguageModel
from witthier.model import HierarchyLM, moments

teacher = LanguageModel(Config()).prepare()
# Substitute real training-only calibration pairs and trained weights in use.
batches = [(torch.randint(65, (8, 32)), torch.randint(65, (8, 32)))]
covs = moments(teacher, batches)
model = HierarchyLM.from_dense(
    teacher, (8, 4, 4, 8, 2), (0, 0, 18, 0, 18),
    method="select", covariances=covs
)
print(model.generate(batches[0][0], steps=4).shape)
~~~

`select` compares the original and discovered orders for each projection. `learned` always uses the discovered order, `leaves` keeps the original recursive split topology and `fixed` retains the original channels. `task` also searches the four-leaf topologies by calibration error. `auto` adds global factors as candidates. The calibrated global control uses `method="learned", global_factor=True`. For this benchmark we recommend `select` for trees, or the calibrated global control when only prediction quality matters. Improvements from additional topology selection were inconsistent.

Call `model.train()` before further optimization. `model.save(path,alphabet)` stores the learned orders, ranks and weights. `model,alphabet = HierarchyLM.load(path)` restores an inference-ready model. `model.dense()` folds the projections back into ordinary dense weights. For frozen float32 Apple GPU inference, `PackedLM(model)` from `witthier.inference` keeps the index buffers and packs the factors. Pass MPS input IDs. Repack after training.

The [dynamic attention adapter](ATTENTION.md) is optional and is reapplied after loading or dense export. At this model size and context length, full PyTorch attention was faster.
