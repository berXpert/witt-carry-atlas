# wittrank

Learn and apply block matrices with low-rank corrections. This companion to wittcommon trains a one-layer encoder and one-layer causal decoder on text. All five attention and feed-forward modules can choose different block sizes and ranks. The optional bridge exports the trained function into the previous Transformer.

[Research findings and benchmarks](FINDINGS.md) · [Matrix fitting and bounds](FIT.md) · [Reproduction](FINDINGS.md#replay) · [Chapter 20](../README.md)

## Install

Use Python 3.9+ with NumPy and PyTorch. From this directory run `python3 -m pip install .` or install the local wheel under `dist/`. The benchmark uses Python 3.12.13, NumPy 2.5.4 and PyTorch 2.14.1 on Apple arm64 CPU. The optional legacy bridge needs the earlier wittcommon 0.1.0 wheel. With the previous sibling checkout available, install it using

~~~sh
python3 -m pip install ../../../../witt-vela-common-basis/research/chapter20/common-basis/dist/wittcommon-0.1.0-py3-none-any.whl
~~~

## Work with an implicit operator

~~~python
import numpy as np
from wittrank import fit, error_floor

rng = np.random.default_rng(35)
d = np.kron(np.eye(4),rng.normal(size=(24,24)))
a = d + rng.normal(size=(96,8)) @ rng.normal(size=(8,96))
p = fit(a,groups=4,rank=8)
x = rng.normal(size=96)
print(p.slots,p.relative_error,error_floor(a,4,8))
np.testing.assert_allclose(p @ x,a @ x,atol=1e-9)
np.testing.assert_allclose((p @ p) @ x,a @ (a @ x),atol=1e-8)
~~~

The fitter supports rectangular matrices, fixed small orthogonal rotations on either axis and compatible `wittcommon.local.Local` plans via `q_in` and `q_out`. The measured relative Frobenius error is a property of a fit. The independent error floor assumes the specified block layout, rank and coordinates. Fitting reads a dense input. Once fitted, `p @ x` and compatible products stay implicit. A product stores the sum of the two factor widths. Use `p.dense()` only when you need the entries.

## Generate from the trained checkpoint

Local runs save weights under `dist/`. Starting from a fresh checkout, run the [replay](FINDINGS.md#replay) to produce them. Generation needs only the model checkpoint and its embedded alphabet.

~~~python
import torch
from wittrank import LanguageModel

model,alphabet = LanguageModel.load("dist/recovered-35.pt")
text = "If all the stars should fade away"
ids = torch.tensor([[alphabet.index(c) for c in text[-model.config.context:]]])
out = model.generate(ids,steps=32)
print("".join(alphabet[i] for i in out[0]))
~~~

The model makes a greedy continuation using cached self-attention and cross-attention keys and values. Its vocabulary has 65 characters and the trained context permits up to 32 input and 32 output characters. It is a benchmark model with a short training budget.

## Build a model or compress an existing one

~~~python
import torch
from wittrank import Config, LanguageModel

cfg = Config(width=96,groups=(8,8,4,4,2),rank=(0,0,20,0,20))
m = LanguageModel(cfg).prepare()
x = torch.randint(0,65,(2,32))
y = torch.randint(0,65,(2,32))
with torch.no_grad():
    torch.testing.assert_close(m(x,y),m.dense()(x,y),rtol=1e-4,atol=1e-4)
~~~

The five settings refer in order to encoder self-attention, encoder feed-forward, decoder self-attention, decoder cross-attention and decoder feed-forward. One group uses a dense projection. An integer rank applies to all grouped modules. More groups give narrower blocks. The default rotation size is four. Use `rotation=1` for the original feature order. For training call `m.train()`. Before inference use `m.prepare()` to cache the orthogonal basis. The low-rank outputs start at zero and train from the first update.

The following example measures sensitivity using validation text and compresses a previously trained dense model. No hidden rotation is needed. The plain conversion is lossy. The [recovery experiment](examples/tune.py) fine-tunes the projected model on additional training batches.

~~~python
from wittrank import Corpus, LanguageModel, calibrate

dense,alphabet = LanguageModel.load("dist/dense-35.pt")
corpus = Corpus("dist/shakespeare.txt")
assert alphabet == corpus.alphabet
plan = calibrate(dense,corpus)
print(plan.groups,plan.ranks)
small = plan.compress(dense)
~~~

`calibrate` profiles masks in the existing channel order. The defaults try 2, 4 and 8 groups per module under the budget of four groups everywhere. They spend 40 total ranks on the two most sensitive modules. For other widths set compatible divisors, reference group count and rank budget explicitly. You can pass a custom validation provider implementing `batches("valid")` with triples of source, shifted decoder input and target tensors.

`m.to_wittcommon()` exports a standard dense Transformer with matching forward logits when given the same source and prefix. Its original generation routine uses a different start token. Use `m.generate` for the continuation convention here. Dense export gives up the storage savings. The raw corpus and checkpoints are local build artifacts, excluded from Git.
