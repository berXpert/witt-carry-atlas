# wittlearn · finding coordinates that help a network learn

**At an optimizer restart, which representation of the same function should we train next?** This research package learns a basis inside each pair of factors from training gradients. It can also search by trying short training runs and comparing their predictions on other training examples.

[Main findings and benchmarks](FINDINGS.md) · [Reproduction guide](REPLAY.md) · [Raw results](results/)

| Goal | Public API | Study |
|---|---|---|
| Keep the initial function fixed and choose new low-rank coordinates | `discover_coordinates`, `metric_transform` | [Gradient-based directions](COORDINATES.md) |
| Rescale a dense MLP with a homogeneous activation | `reparameterize_mlp_` | [Conventional nanochat](HOMOGENEOUS.md) |
| Discover a common basis or a shared projection for several maps | `fit_invariants`, `fit_shared_inputs` | [Invariant subspaces and attention](INVARIANT.md) |
| Train with compressed weights from the first update | `build_factorized_nanochat`, `random_projection`, `proportional_ranks` | [Direct initialization](SCRATCH.md) |

## Try it offline

In the extracted distribution, start with a Python environment containing PyTorch and NumPy. The core demonstration uses synthetic regression data and needs no network access. The research wheels are local. For a source checkout see [setup](REPLAY.md).

~~~sh
python3 -m pip install --no-index --no-deps wheels/*.whl
python3 -B -m examples.demo
python3 -B -m examples.report
python3 -B -m unittest discover -s tests -v
~~~

The [toy demonstration](examples/demo.py) deliberately retains a failure of naive balancing. The search can keep the original, a useful safeguard when a trained model already has favorable scales. Two upstream-specific tests need nanochat and otherwise skip.

## Use a fitted model

The previous library's activation fitting returns trainable pairs of factors. Put the model in evaluation mode for a deterministic search. Define a differentiable scalar loss and supply training-only batches. The [full runnable example](COORDINATES.md) also shows how to search when a short trial is affordable.

~~~text
from wittlearn import discover_coordinates

# model, loss(model, batch) and calibration are supplied by the caller.
student, report = discover_coordinates(model.eval(), loss, calibration,
                                       methods=("axes",))
~~~

This direct call learns a separate matrix for each factor pair and has no temporary optimizer updates. Build a fresh optimizer for the returned student. It does not carry over Adam state. With uncertain model geometry, supply `trial=...` and `score=...` on separate training batches and omit `methods` for the seven-way search. Check the outcome at the intended training horizon.

## Run a trained example

The optional language-model demonstration requires the [pinned nanochat source](https://github.com/karpathy/nanochat/tree/92d63d4e8bb4df75c3b71618f31ddde2378b2bcd/nanochat) under `dist/upstream/nanochat`. The checkpoint supplies the vocabulary. No corpus is needed for generation.

~~~sh
export PYTHONPATH=.:dist/upstream NANOCHAT_DTYPE=float32
python3 -B -m examples.generate --path dist/coords-auto-300-50-35.pt
python3 -B -m examples.generate --path dist/scratch-quarter-35.pt
~~~

The distribution includes five seed-35 student checkpoints. The other three are `coords-auto-900-50-35.pt`, `coords-auto-900-25-35.pt` and `scratch-half-iid-35.pt`. Each is a small character predictor trained on Tiny Shakespeare. The results address next-character learning, memory and forward time. They do not establish chat quality or production throughput.

## Relation to Chapter 20

The chapter asks what information a representation preserves under a subsequent operation. In the learning experiments the current function is fixed while the next step of optimization can distinguish the representations. In the shared-subspace experiments, preserving a family of products is a stronger demand than evaluating several maps on the same input. The experiments are numerical and independent of the formal arithmetic results.
