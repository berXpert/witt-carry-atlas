# wittprobe · learn a matrix by applying it

Given a function that applies a structured matrix, recover a smaller trainable PyTorch module. The [study](FINDINGS.md) includes a hidden million-wide symmetric matrix, variable-rank tests and 57 compact language-model runs. The [raw data](results/) are included.

| What you have | Entry point | Required structure |
|---|---|---|
| Only products, unknown grouping and depth | [reveal](wittprobe/forward.py) | Balanced shared ordering, generic rank-one sibling blocks |
| Same, and you want the fitted values | [fit_products](wittprobe/fit.py) | Cheapest with symmetry or an adjoint. Use `tie=True` with symmetry to share coefficients |
| Only symmetric products, unknown groups and ranks | [blind_symmetric](wittprobe/blind.py) | Known leaf size and small positive sibling ranks up to a supplied cap |
| Known partition, products, unknown ranks | [peel](PEEL.md) | Includes zero ranks and approximate operators. Needs an adjoint unless symmetric |
| Entry reader, unknown groups and ranks | [fit_ranked](ENTRIES.md) | Shared permutation and known leaf size. Each direction may have its own rank |
| Compact encoder and decoder trained from scratch | [compact_lm and Rewire](REWIRE.md) | Supply a group and rank budget per layer. We recommend `start="interleave"` |

## Try it

Use Python 3.10+ with PyTorch and NumPy. Inside the extracted demo bundle run the following.

~~~sh
python3 -m pip install wheels/*.whl
python3 -B -m examples.demo --mixed --prompt "What is thy name?"
python3 -B -m examples.report
python3 -B -m unittest discover -s tests -v
~~~

For the large run add `--width 1048576` to the demo. Allow several GiB of working memory for fitting, the reference and validation. Use the [source setup](FINDINGS.md#replay) for a checkout.

## Connect an operator

The library expects a deterministic linear callback on real CPU float64 tensors. A batch has shape `[vectors, width]`. Each row represents one column vector. Return `X @ A.T` in the same shape and precision. An adjoint callback returns `X @ A`. Count the individual vectors in each batch when budgeting queries.

~~~python
import torch
from wittprobe import fit_products, blind_symmetric, reveal

# Replace the test service by a matrix-free function in your application.
from examples.products import hidden
apply, _ = hidden(4096, 35, symmetric=True)
model, report = fit_products(apply, 4096, symmetric=True, tie=True)
print(report.forward, max(report.relative_errors))
x = torch.randn(4096)
y = model(x)  # float32 by default
torch.testing.assert_close(y, apply(x.double()).float(), atol=1e-5, rtol=1e-5)
~~~

A general rank-one hierarchy can use `plan = reveal(apply, n)` followed by `fit_products(apply, n, plan=plan, adjoint=transpose_apply)`. A plan includes the order and incoming directions. Reuse it only while those remain valid. The report includes discovery probes even when a plan was supplied. Without symmetry or an adjoint the fit uses another half-width of probes for two or more levels. Check the cost before applying this option to a wide model.

For shuffled symmetric matrices with varying ranks use `model, report = blind_symmetric(apply, n, leaf=8, max_rank=4)`, then `small = model.compact()`. Keep the default held-out checks. The solvers may reject unsupported structure, and passing a few probes does not guarantee all-input accuracy. For approximate kernels with known coordinate order, try [peel with an error threshold](PEEL.md).

## Direct compact training

~~~python
import torch
from wittrank import Config
from wittprobe import compact_lm

torch.manual_seed(35)
config = Config(groups=(8, 4, 4, 8, 2), rotation=1)
layout = ({}, {}, {2:12, 4:6}, {}, {2:18})
model = compact_lm(config, layout, start="interleave")
optimizer = torch.optim.AdamW(model.parameters(), lr=0.003)
~~~

The [training loop](examples/rewire.py) also shows how to exchange channels using only training data. The fixed interleaving had the best mean validation perplexity in this direct-training sweep. Dense CPU export via `model.dense().prepare()` traded additional memory for faster inference.
