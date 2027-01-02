# wittalgebra · compute with a discovered matrix

A CPU extension to the Chapter 20 library. [Research results](FINDINGS.md) cover two million-wide matrices, factorization, dense controls and practical limits. See also [noisy discovery](NOISY.md), [correcting approximate solves](ITERATIVE.md), [learning neural projections](OBSERVE.md) and [upstream nanochat](NANOCHAT.md).

| Task | Function | Decision |
|---|---|---|
| Convert a fitted module | `snapshot(m)` | Fixed coefficient copy, independent of subsequent training |
| Apply AB to a few vectors | `A(B(x))` or `compose(A,B)(x)` | Keep factors separate. Different partitions are fine |
| Store AB or read its diagonal | `block_product(A,B)` | Keeps the diagonal updates at their original scale |
| Produce a conventional sibling tree | `multiply(A,B)` or `product.as_tree()` | Can increase rank at every finer level |
| Reduce ranks | `small, report = compress(tree, max_rank=4)` | Read `report.relative_error` before accepting the loss |
| Reuse a solve | `f = factorize(A)`, then `f.solve(b)` | Also supports batches and `f.slogdet()` |
| Read the inverse diagonal | `inverse_diagonal(f)` | Avoids one solve for each coordinate |
| Get an explicit inverse tree | `inverse(f)` | Larger than the reusable solver |
| Check a solve against the original map | `refine(apply,b,f.solve)` or `pcg` | Inspect convergence and residual. PCG requires positive definiteness |
| Infer groups with noise | `fit_noisy_ranked(read,n)` | Needs entry access, shared labels, leaf width and a small rank cap |
| Replace network projections | `capture_io`, `allocate_ranks`, `project_layers` | Needs access to intermediate activations |

## Run the portable demo

Inside the extracted bundle with Python 3.10+, PyTorch and NumPy installed, run

~~~sh
python3 -m pip install --no-index --no-deps wheels/*.whl
python3 -B -m examples.demo
python3 -B -m examples.observe_demo
python3 -B -m examples.report
python3 -B -m unittest discover -s tests -v
~~~

The demo uses width 4,096 by default. To repeat the two-operator discovery at width 1,048,576 add `--width 1048576`. Allow several GiB of free memory. The [nanochat demo](NANOCHAT.md) additionally needs the specific upstream code. Source checkout instructions and pinned dependencies are in [Replay](FINDINGS.md#replay).

## Example

~~~python
import torch
from wittalgebra import block_product, factorize, inverse_diagonal
from examples.compiled import pair

# Stand-ins for two wittprobe fits with different weights on the same labels.
a, b, first, second, _, _ = pair(4096, 35, torch.float32)
p = block_product(first, second)
v = torch.ones(4096)
print(p(v).shape, p.diagonal()[:3])
f = factorize(first, shift=16)  # explicitly solve (A + 16I)x = v
x = f.solve(v)
print(f.slogdet(), inverse_diagonal(f)[:3])
with torch.no_grad():
    print(float((a(x.double()) + 16*x.double() - v).norm()/v.norm()))
~~~

Vectors are real CPU tensors. For row batches of shape `[..., n]`, the result represents `X @ A.T`. The input dtype must match the snapshot. Use `snapshot(model,dtype=torch.float64)` for double precision. Matrix arithmetic takes detached snapshots of `wittprobe` symmetric, ranked, compact and peeled fits, `witthier.OrderedTree` and square `witttree.TreeProjection` layers. It supports one common order on both axes, a balanced binary subdivision, no global edge and no bias. Mixed-rank fits are padded within each level. Leave snapshots unchanged while reusing products or factorizations. Refactor after model changes.

Two distinct discovered trees can differ in sibling orientation and within-leaf order. Compiled products realign those permutations. For incompatible partitions use `compose`. A singular child can defeat direct factorization even for an invertible matrix. The default shift is zero. Any nonzero shift changes the equation. Validate using the intended operator, including its intended shift.
