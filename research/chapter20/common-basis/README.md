# wittcommon

Give the library two or more real square matrices in one feature order. It looks for shared coordinates where products stay inside small blocks. The optional PyTorch module trains an encoder–decoder Transformer and recovers a common basis from its exported attention weights.

[Experiments and speed comparisons](FINDINGS.md) · [Chapter 20 proof and prediction](UNIT.md) · [Transformer](wittcommon/transformer.py) · [Replay](FINDINGS.md#replay)

## Install

From this directory install with `python3 -m pip install .` or use the locally built wheel. The core needs Python 3.9+ and NumPy 1.23+. For the Transformer and timings install with `python3 -m pip install '.[transformer,bench]'`. The experiments used Python 3.12.13.

The optional cycle solver uses the earlier local **wittbasis 0.1.0** package, including its permutation search helpers. Install that wheel first for the cycle examples. When the two sibling research checkouts are available the following command installs it.

~~~sh
python3 -m pip install ../../../../witt-vela-basis/research/chapter20/basis/dist/wittbasis-0.1.0-py3-none-any.whl
~~~

## Multiply in the recovered basis

~~~python
import numpy as np
import wittcommon as wc

rng = np.random.default_rng(35)
q = np.linalg.qr(rng.normal(size=(4,4)))[0]
def sample():
    blocks = rng.normal(size=(4,8,8))
    return np.einsum("ij,jrs,kj->irks",q,blocks,q).reshape(32,32)

a,b,c = sample(),sample(),sample()
p = wc.discover([a,b,c])
assert p is not None
print(p.kind, p.widths, p.slots)
x = rng.normal(size=32)
np.testing.assert_allclose(p.product([0,2,1],x), a @ c @ b @ x, atol=1e-10)
cached = p.compose([0,2,1])
np.testing.assert_allclose(cached @ x, a @ c @ b @ x, atol=1e-10)
~~~

`apply(i,x)` applies a member. `product(indices,x)` interprets indices in written multiplication order, so the rightmost acts first. Both accept vectors and arrays of shape `(n,k)`. `compose(indices)` retains a compact operator for one fixed order. The plans also expose `to_basis` and `from_basis`.

| Method | What it tries | Costs and limits |
|---|---|---|
| `local` | One small orthogonal matrix mixing equal groups | Default at most 32 groups. The internal blocks may differ and need not commute. |
| `cycles` | A permutation inferred from shared entry patterns, with one orientation per matrix | Uses wittbasis. Confirms every symmetry entry exactly, then uses complex FFTs. |
| `orthogonal` | General real invariant subspaces | Dense fit and one dense change of basis. Allows unequal block widths. |
| `auto` | First successful method in the order above | Skips cycles if wittbasis is absent. May reach the cubic dense solver. |

Pass `method="orthogonal"` for a real block partition even if a Fourier layout is available. A failed search returns `None`. Unsupported inputs raise. A numerical fit uses the relative Frobenius tolerance `tol=1e-10` per matrix by default. Its `residuals` report the discarded coupling for local plans or reconstruction error for general plans. Cycle plans expose `members`, `permutation` and `signs`. The `slots` property counts real coefficients including the common basis for real plans, or complex spectral coefficients excluding layout metadata for cycles. The two counts have different byte costs.

## Predict a family from two members

The following runs from this directory against the Chapter 20 archive.

~~~python
import numpy as np
import wittcommon as wc

a = np.loadtxt("../data/81.csv",delimiter=",")
def partner(k):
    return a[k*np.arange(len(a)) % len(a)]
p = wc.discover([a,partner(2)],method="orthogonal")
assert p.extend([partner(5)]) is not None
assert p.extend([partner(3)]) is None
for t,operator in enumerate(p.unit_sequence(54)):
    np.testing.assert_allclose(operator @ np.eye(81),partner(pow(2,t,81)),atol=1e-10)
~~~

`extend` verifies new members in the frozen basis and returns a new plan on success. `unit_sequence` assumes the specific unit action in the [research argument](UNIT.md). Its predictions require independent validation on an unfamiliar family.

## Try the Transformer

~~~python
import torch
from wittcommon.transformer import Transformer

torch.manual_seed(35)
model = Transformer(width=64, heads=4, groups=4).eval()
dense = model.dense()
recovered = dense.compress()
assert recovered is not None
src = torch.tensor([[3,16,10,10,8,4,7,15]])
prefix = torch.tensor([[0,4,12]])
torch.testing.assert_close(recovered(src,prefix),dense(src,prefix),
                           rtol=1e-4,atol=1e-4)
~~~

The snippet checks numerical equivalence on random initial weights. To run the **trained** model after the [replay](FINDINGS.md#replay) or with the local checkpoint, use

~~~python
import torch
from wittcommon.transformer import Transformer

m = Transformer.load_compact("dist/compact-64.pt")
src = torch.tensor([[3,16,10,10,8,4,7,15]])
print(m.generate_cached(src).tolist())
# [[4, 12, 9, 13, 15, 15, 5, 8]]
~~~

The training task reverses eight symbols from 1 through 16 and shifts each symbol forward five places cyclically. Zero starts decoding. The demo uses learned positions, fixed lengths, no padding and no dropout. `Transformer()` learns unrestricted weights. With `groups>1` the model learns the shared rotation and small blocks. `dense()` exports ordinary fused attention projections. `compress()` receives the dense model, searches all twelve canonical projection matrices together, and returns a model with a fixed recovered rotation or `None`. For unrestricted learned weights the search declined in all three trials.

`generate_cached` uses a fresh key/value cache for each request. `generate` recomputes prefixes. Both return as many symbols as the source length. The local checkpoints and wheel are build artifacts under `dist/`, excluded from Git. The scripts regenerate them.
