# wittmove · changing coordinates during training

Two low-rank factors can change while their product stays fixed. This package lets you choose a new basis between AdamW updates, carry gradient statistics across the change, or move rank to another layer under a parameter budget. It extends the Chapter 20 `wittlearn` experiments.

**Start with a fixed learned basis.** In the small character task, bounded pairwise changes were competitive with that baseline. The advantage did not hold reliably at larger scale. Repeated full rotations hurt learning in our controlled comparisons.

[Findings and comparisons](FINDINGS.md) · [Experiment setup](REPLAY.md) · [Model measurements](results/)

| Task | Where to start |
|---|---|
| Rotate or rescale while preserving the function | [PairwiseBasis](wittmove/pairs.py), [EvolvingBasis and move_pair_](wittmove/transport.py) |
| Change rank with a cap on the logit error | [Rank study and API](RANK.md) |
| Train the larger BPE nanochat | [Dense, fixed and two online models](LARGER.md) |
| Adapt a pretrained projection with a frozen residual | [GPT-2, ResidualProjection and guarded_update](GPT2.md) |
| Learn a correction on top of a frozen vocabulary | [Local Qwen experiment](QWEN.md), [pack_logits and subset_nll](wittmove/subset.py) |

## Try it on a CPU

From the unpacked demo with Python 3.12, PyTorch, NumPy and SciPy installed, run the commands below. The core demo uses synthetic data. The reports replay saved measurements without model downloads. For a source checkout follow [setup](REPLAY.md).

~~~sh
python3 -m pip install --no-index --no-deps wheels/*.whl
python3 -B -m examples.demo
python3 -B -m examples.report
python3 -B -m examples.large_report --timing
python3 -B -m examples.rank_report
python3 -B -m examples.gpt2_report
python3 -B -m unittest discover -s tests -v
~~~

## Use an online basis

The [complete example](examples/demo.py) trains an `IOProjection`. A larger model can contain many such modules. Construct the controller with a fresh AdamW. In this loop the loss takes a model and a training minibatch.

~~~python
import torch
from wittmove import PairwiseBasis

opt = torch.optim.AdamW(model.parameters(), lr=0.001)
basis = PairwiseBasis(model, opt, interval=25, angle=0.08, cutoff=0.08)
for batch in batches:
    opt.zero_grad(set_to_none=True)
    loss(model, batch).backward()
    torch.nn.utils.clip_grad_norm_(model.parameters(), 1.0, error_if_nonfinite=True)
    basis.observe()
    opt.step()
    event = basis.update()
~~~

The controller consumes the same clipped gradients as AdamW. It returns a record at every boundary, including when no layer changed. For a scaling-only controller use `angle=0., scale=1.04`. For a full basis use `EvolvingBasis(model, opt, interval=100, window=8)`. Every change keeps parameter objects in place and clears their consumed gradients. For rank changes follow [the separate protocol](RANK.md).

**Scope.** Use independent CPU float32 or float64 trainable factors with ordinary AdamW, finite gradients on both factors, constant betas and no skipped updates, optimizer hooks or externally modified moments. Pairwise requires even ranks. Keep the factor shapes and identities fixed during tracking. Do not combine a running pairwise controller with manual basis or rank edits. A new search at a restart can use a fresh optimizer. The rank experiment rebuilds the full controller at its boundaries. The loss guard supports a single deterministic factor pair and the windowed controller only.

For exact pairwise resume, save model, optimizer and controller `state_dict()` after a completed step along with your data and RNG state. Restore the model, build a new optimizer and controller, load optimizer state, then controller state with the same settings and layer names. The windowed controller has no mid-window checkpoint format. Resume it at an interval boundary with a new controller. The packaged inference checkpoints omit optimizer state.

## Try a trained character or subword model

With [pinned upstream nanochat](REPLAY.md) under `dist/upstream` and `tokenizers` installed for BPE, use the packaged weights. No text corpus is needed for these examples.

~~~sh
export PYTHONPATH=.:dist/upstream NANOCHAT_DTYPE=float32
python3 -B -m examples.generate
python3 -B -m examples.generate --path dist/rank-release-24-35.pt
python3 -B -m examples.large_demo --temperature .8 --seed 42 --steps 32
~~~

The distribution also includes the seed-35 initial compact character model. These short training runs are for measuring learning behavior. Generation can be repetitive. The upstream code, source text, pretrained GPT-2 and Qwen weights, and caches of pretrained activations are excluded.
