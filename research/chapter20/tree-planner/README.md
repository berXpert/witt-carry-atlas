# wittplan · computing in discovered coordinates

This Chapter 20 research library learns when a sequence of large matrices can share one change of basis. It also profiles the alternatives and tests how the choice of coordinates affects a small Transformer during training.

| Start here | What you can do |
|---|---|
| [Million-coordinate results](FINDINGS.md) | Recover a hidden tree from products. Multiply, transpose, invert and take powers using small blocks. See where the approach fails. |
| [Planner](PLANNER.md) | Compare NumPy, PyTorch, low rank, FFT, hierarchical and compiled candidates at a fixed tolerance and storage budget. |
| [Scaling nanochat](SCALE.md) | Fit 24 projections from activations, allocate ranks, balance factors and resume training. |
| [Metal inference](METAL.md) | Run accelerated full prompts on compatible Apple hardware and compare against equally optimized dense models. |

## Run the local demo

In the extracted distribution, use an environment with Python 3.10 or newer, CPU PyTorch and NumPy already installed. We tested Python 3.12 and PyTorch 2.14.1. The commands below use only local files. To work from a source checkout, see the [environment and replay guide](FINDINGS.md#replay).

~~~sh
python3 -m pip install --no-index --no-deps wheels/*.whl
python3 -B -m examples.demo --plan --save dist/example.pt
python3 -B -m examples.report
python3 -B -m unittest discover -s tests -v
~~~

The [demo](examples/demo.py) starts at width 4,096. Try `--width 1048576` for the large experiment, allowing several GiB of working memory. Planning builds multiple candidates. Timing and plan choices vary. The optional nanochat tests need the pinned upstream checkout. The core library has no nanochat import.

## From actions to a reusable operation

The callable convention is row batches. For a mathematical column operator A, `op(x)` returns `x @ A.T` on the last axis. A product `a @ b` applies b first. Use CPU real float32 or float64. The fitting stage below queries float64 actions and stores float32 coefficients.

~~~python
import torch
from examples.chain import Diffusion
from wittplan import discover_uniform, reduce_family, compile_chain, profile_chain

torch.set_num_threads(1)
n = 4096
p,report = discover_uniform(Diffusion(n,35), n, leaf=8)
q,_ = discover_uniform(Diffusion(n,135), n, leaf=8)
fit = reduce_family([p,q], max_rank=2)
a,b = fit.operators
print(report.probes, fit.level_ranks, fit.relative_errors)
x = torch.randn(3,n)
product = (a @ b).power(4)
y = product(x)
solution = a.shifted(0.25).inverse()(x)
torch.testing.assert_close(a(solution)+0.25*solution,x,rtol=1e-5,atol=2e-6)
same = compile_chain([p,q], repeat=4, max_rank=2)
torch.testing.assert_close(same(x),y)
catalog = profile_chain([p,q], torch.randn(8,n), repeat=4, ranks=(2,))
plan = catalog.choose(calls=1000, rtol=1e-5)
print(plan.name, plan.nbytes, plan.call_s, catalog.search_s)
torch.testing.assert_close(plan(x),y,rtol=1e-5,atol=2e-6)
~~~

- [Discovery](wittplan/uniform.py) assumes constant symmetric interactions between siblings, a known leaf size, identifiable splits and accurate forward products. Arbitrary dense square leaf blocks are allowed. For more general low-rank interactions, import a previously fitted tree from `wittprobe` or `wittalgebra` directly into [reduce_family](wittplan/nested.py).
- The joint fit needs compatible partitions. It can reconcile sibling flips and within-leaf reordering. `max_rank` caps the number of active directions **per node**. `rtol` controls local subspace detection. `max_error` checks each matrix's relative Frobenius loss before storage rounding. Use `max_error=None` only to inspect an approximation. The reported `saturated` tuple lists levels that requested more directions than the cap.
- Algebra between fitted matrices requires the same basis object. Use `a+b`, `a-b`, `a.T`, `a.shifted(t)`, `a @ b`, `a.inverse()` and integer powers. For reuse, save `torch.save(product.state_dict(), path)` and restore with `Reduced.from_state_dict(torch.load(path, weights_only=True, map_location="cpu"))` from `wittplan`. This restores one standalone operation. Keep all fitted tensors fixed.
- [Chain profiling](wittplan/sequence.py) measures the complete composition. Opt into a circulant hypothesis using `periodic=True`, or supply extra candidates. Different caps may produce identical discovered ranks. `max_bytes` bounds deployed tensor state. Search can take more memory. Check fresh vectors and application-specific directions against the original source, especially after a long sequence or before trusting an inverse.

## How the two experiments connect

A coordinate can matter in one task and disappear in another. The matrix experiment asks which directions can ever carry information between groups, even after another operation acts locally. The Transformer experiment keeps the represented map fixed and changes the units in which the optimizer updates two factors. Both give testable predictions. The Transformer study uses activation-fitted projections and a separate execution path. It makes no assumption that learned Transformer weights have uniform sibling blocks.
