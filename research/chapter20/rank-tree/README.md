# witttree · hierarchical low-rank corrections

A PyTorch extension to the Chapter 20 implicit matrix experiments. It trains and applies nested block maps, fits a small dense weight to a tree, reallocates Transformer ranks during training and optionally packs inference kernels for Apple GPUs.

**Start with [the benchmark](FINDINGS.md).** A million-wide structured matrix ran without allocating its 4 TiB dense representation. In the language model, online allocation narrowed the gap to the previous flat correction. For this corpus the earlier flat model remains the better compression default.

[Matrix fitting and recovery](FIT.md) · [Apple GPU kernels](KERNEL.md) · [Recorded results](results/) · [Reproduction](FINDINGS.md#replay)

## Installation

From this directory install the core with `python3 -m pip install .`. It needs Python 3.9+, NumPy and PyTorch. The language-model adapter reuses the previous `wittrank` 0.1.0 implementation. With its local wheel available, run

~~~sh
previous=../../../../witt-vela-rank-lm/research/chapter20/rank-lm
python3 -m pip install "$previous"/dist/wittrank-0.1.0-py3-none-any.whl '.[lm]'
~~~

These are local research packages. The older branches remain separate from the base of this assignment. See [replay](FINDINGS.md#replay) for their exact commits and how to rebuild the wheels. The core and the standalone Metal projection work independently of the earlier packages.

## Use a tree without forming its weight matrix

~~~python
import torch
from witttree import TreeProjection, levels

width, groups = 65536, 8192
op = TreeProjection(width, width, groups, {h: 1 for h in levels(groups)})
with torch.no_grad():
    # Training starts with zero up factors. Activate them for this example.
    for edge in op.edges.values():
        edge.up.normal_(std=0.1)
    y = op(torch.randn(width))
print(y.shape, sum(t.numel() for t in op.parameters()))
~~~

Each input is split into `groups` contiguous leaves, a power of two. A leaf has a free dense map. At level `h` the input is split into `h` children. Child `j` sends a short vector to child `j ^ 1`, the sibling defined by toggling the last bit. Level 2 connects opposite halves. The final level connects adjacent leaves. Optional level 1 is the previous unrestricted low-rank correction. Omit a level to spend zero rank there.

For input width $i$, output width $o$ per part, $p$ parts, $g$ leaves and total rank $R$, the coefficient count and approximate multiply-adds per vector are

$$ p o i/g + (i + p o) R. $$

A bias adds $p o$ parameters. Each level uses independent directed factors. At fixed leaf size and bounded rank per level, square operators take $O(n\log n)$ coefficients and work. The implementation swaps only projected summaries. Calling `matrix()` explicitly builds the dense weight without its bias. Reserve it for small reference checks or exports.

## Fit or train a projection

~~~python
import torch
from witttree import TreeSVD, fit_projection

weight = torch.randn(288, 96)
plan = TreeSVD(weight, groups=4, parts=3)
print(plan.ranks(12), plan.relative_error(12))
qkv = plan.project(12)
x = torch.randn(2, 32, 96)
q = qkv(x, 0, 1)
kv = qkv(x, 1, 3)
torch.testing.assert_close(torch.cat((q, kv), -1), qkv(x))
qkv(x).square().mean().backward()
# Equivalent one-shot API
fitted = fit_projection(weight, groups=4, budget=12, parts=3)
~~~

`TreeSVD` accepts a dense weight in stacked part order. It uses offline CPU float64 SVDs and returns editable factors on the original device and dtype. Its guarantee covers squared matrix error for a fixed hierarchy with one rank per level. For a very large matrix, construct the factors directly. A dense fitting step would erase the storage advantage.

## Use the encoder and decoder

~~~python
import torch
from witttree.model import TreeLM
from witttree.recovery import RecoveredLM

# Checkpoints produced by examples.train and examples.recover respectively
trained, alphabet = TreeLM.load("dist/96-online-35.pt")
model, alphabet = RecoveredLM.load("dist/fit-chosen-35.pt")
text = "To be, or to be "
src = torch.tensor([[alphabet.index(c) for c in text]])
ids = model.generate(src, 32)
print(text + "".join(alphabet[i] for i in ids[0].tolist()))
dense = model.dense()   # folds all factors into a conventional model
~~~

`TreeLM(config, layout)` accepts a `wittrank.Config` and five rank dictionaries. In order they control encoder self-attention, encoder feed-forward, decoder self-attention, decoder cross-attention and decoder feed-forward. Both maps within a module use the same ranks. The shared learned orthogonal rotation is cached by `prepare()` for evaluation. `TreeLM.from_flat(grouped_model)` imports an earlier all-grouped model. `RecoveredLM.from_dense(dense, groups, budgets)` fits each weight separately in the original coordinates, which allows QKV and output ranks to differ by level.

For online allocation follow [the training loop](examples/train.py). Initialize a `RankController` from `witttree.allocate`. On a selected training step, call `controller.capture()` before forward, then do backward, clip and step as usual. Call `controller.rebalance(optimizer, step)` once after the update. Call `cancel()` if abandoning a capture. Use single-group AdamW over the entire model. Shape changes replace parameter objects. Training and rank scoring were tested on CPU float32. Save the fitted model after training. Checkpoints store the final layout and weights, excluding optimizer and controller state.

For float32 Apple GPU inference with a compatible PyTorch build, use `MetalLM(model)` from `witttree.inference`, pass MPS token tensors and call `generate` or forward. It is a frozen snapshot. Repack after training. The [kernel notes](KERNEL.md) cover optional rank padding and standalone projections. CPU and eager PyTorch remain available on machines without this compiler.
