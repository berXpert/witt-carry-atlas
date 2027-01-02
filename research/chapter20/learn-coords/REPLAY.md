# Experimental protocol and replay

Branch `codex/vela-learn-coords` began at the fetched `origin/main`, `7c91cbed57000bd261484ec819092edbd95a63ec`. Earlier independent assignments are pinned dependencies. We used their wheels and controlled records without merging those branches. This is a research and library assignment. There are no new Lean statements.

| Research wheel 0.1.0 | Branch | Commit |
|---|---|---|
| wittrank | codex/vela-rank-lm | `b249d1df5fb11008b97d0c00c938408926daefe1` |
| witttree | codex/vela-rank-tree | `3c074ddab8530bd591bc597856fec50a51579f47` |
| witthier | codex/vela-learn-tree | `236f823a45517d11ac3e8d6d99c654ca8d49983d` |
| wittprobe | codex/vela-probe-tree | `0b850e2d550493f9449e7a9faef1e6185e9f1c9d` |
| wittalgebra | codex/vela-tree-algebra | `4dca5e0d774edda3c67befdcecc6d464b5afe0c9` |
| wittplan | codex/vela-tree-planner | `57e4e67a1dea2fdb90ee64e08292a82f6f136c6d` |

## Benchmark definition

We used Apple M1 Pro, macOS arm64, 16 GiB RAM, Python 3.12.13, PyTorch 2.14.1, NumPy 2.5.4, SciPy 1.18.1 and threadpoolctl 3.8.0. Each CPU training job used one PyTorch thread. Multiple independent jobs ran concurrently. The final timing experiments ran sequentially after the training jobs. Numerical trajectories, timing and even chosen eigenspaces can vary by hardware and software version.

- Use the upstream [karpathy/nanochat GPT](https://github.com/karpathy/nanochat/blob/92d63d4e8bb4df75c3b71618f31ddde2378b2bcd/nanochat/gpt.py) at `92d63d4e8bb4df75c3b71618f31ddde2378b2bcd`. The optional upstream package needs its initializer, gpt, common, flash_attention and optim modules. Run on float32 with PyTorch AdamW. No released weights or upstream pretraining stack were used.
- The [Tiny Shakespeare corpus](https://github.com/karpathy/char-rnn/blob/master/data/tinyshakespeare/input.txt) SHA-256 is `86c4e6aa9db7c042ec79f339dcb96d42b0075e16b8fc2e86bf0ca57e2dc565ed`. Use the fixed contiguous 90/5/5 split and 65-symbol vocabulary. Draw 16 training windows per update with replacement. The first 32 characters and the next 31 are the input. Only the last 32 next-character predictions count. Validation and test each cover 55,712 targets. Perplexity is exp(mean cross entropy) per seed. Group scores are arithmetic means of those perplexities.
- [Reference training](examples/model.py) follows the previous four-block, four-head, width-192 model, 768 MLP width, full attention, no grouped KV, context 64. AdamW uses weight decay .01, gradient clipping at 1, a 40-step warmup times cosine decay to 10% and LR scales .003 for 900 updates, .001 for the last 300. Both arms restart at step 900. For a transfer at 300 both also restart at 300 while continuing the first learning rate schedule. Each 1,200-step trajectory uses 614,400 scored targets. AdamW updates outside the actual trajectory, projection calibration and sensitivity estimation are separately disclosed.
- The corpus generator uses seed + 1,000 for the first 900 updates and + 8,000 for the last 300. At an early cut we replay the sampled training stream up to the cut without updating. The stored hash includes the skipped windows. At transfer, use + 4,000 for the activation fit and rank probe, + 5,000 for the Fisher estimator. Coordinate calibration, trial optimization, scoring and a separate logit check use + 12,000, + 13,000, + 14,000 and + 15,000 respectively. Random rotations use + 16,000. Each scoring fold uses only training data.
- The first six seeds use stored step-300 and step-900 checkpoints from the previous study. [Prior scores](results/previous.json) include stream hashes and rank choices. The step-900 balanced half and quarter fits were rerun on the original three seeds. Three further seeds were trained afresh. The early follow-up, longer-trajectory and alternate-initializer checks are exploratory. No independent corpus or statistical superiority test was used.

## Setup

The zip distribution has all research wheels and saved measurements. Its top-level scripts run from the extracted directory. The committed source checkout relies on the previous worktree for the research wheels and optional inputs. From this package directory, in a fresh Python environment with PyTorch, NumPy and filelock available, use the following to prepare the checkout. Skip the copies if you have already arranged these files.

~~~sh
prev=../../../../witt-vela-tree-planner/research/chapter20/tree-planner
mkdir -p dist results
unzip -o "$prev/dist/wittplan-demo.zip" 'wheels/*' -d dist
python3 -m pip install dist/wheels/*.whl '.[bench]'
cp -R "$prev/dist/upstream" dist/
cp "$prev/dist/shakespeare.txt" dist/
export PYTHONPATH=.:dist/upstream NANOCHAT_DTYPE=float32
export VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1
python3 -B -m unittest discover -s tests -v
python3 -B -m examples.demo
python3 -B -m examples.report
~~~

The source, corpus, large intermediate checkpoints and local build outputs stay outside Git. The standalone [score replay](examples/report.py) needs only Python and the saved JSON. Use assertions. It validates the stored rank allocations, data hashes, unchanged-input audit, selection logic, reuse of identical trajectories and previous baselines. Use the per-study replays for the remaining measurements.

## Full learning runs

Running these commands regenerates local checkpoints and overwrites matching results. For the original six seeds, use the earlier prefix checkpoints from the sibling package or recompute them with the script below. The extra three seeds use a separate script that builds its own prefix. The six-way search in the experiment is preserved for reproducibility. The additional unchanged candidate is scored separately.

~~~sh
python3 -B -m examples.prefix --seeds 35 58 81 104 127 150
python3 -B -m examples.prepare
python3 -B -m examples.prepare --percent 25
python3 -B -m examples.prepare --cut 300
python3 -B -m examples.coordinates --modes auto balanced metric axes rms diagonal random
python3 -B -m examples.coordinates --percent 25
python3 -B -m examples.coordinates --cut 300 --modes auto
python3 -B -m examples.challenge
python3 -B -m examples.early
python3 -B -m examples.extra
python3 -B -m examples.unchanged
~~~

Follow the [direct initialization](SCRATCH.md#reproduction), [dense symmetry](HOMOGENEOUS.md#replay) and [subspace](INVARIANT.md#reproduction) guides for their runs on the original seeds. The direct initialization commands are needed before the extended timing study. Complete the additional direct runs and comparison as follows.

~~~sh
for seed in 173 196 219; do
  for mode in half half-iid quarter; do
    python3 -B -m examples.scratch "$mode" "$seed"
  done
done
python3 -B -m examples.cost
python3 -B -m examples.scratch_speed --extended --previous "$prev/dist"
python3 -B -m examples.report
python3 -B -m examples.inference --report
~~~

The CPU timing replay needs prior fitted `scale-balanced-{seed}.pt` and `scale-balancedquarter-{seed}.pt` files for seeds 35, 58 and 81. The GPU summary reads saved measurements. To retime full-prompt inference on compatible Apple Metal hardware run `python3 -B -m examples.inference`. The inference comparisons use the same 63 tokens per window across variants. Prompt transfers are outside the synchronized timings. All logits are returned. This is a prefill comparison. It does not cover cached decoding.

The prior score extractors read existing historical JSON from the matching source branches. In particular `examples.history` can refresh the included `results/previous.json` from the prior sibling. They are optional for replaying the included data.

## Build

For a source build with the previous research wheels under `dist/wheels` and the five seed-35 student checkpoints under `dist`, run

~~~sh
python3 -m pip wheel --no-deps -w dist .
python3 -B -m examples.bundle
bash ../run.sh quick
~~~

The local distribution lives under the ignored `dist` directory. It contains seven research wheels, the new source under `source`, documentation, five compact checkpoints, tests, examples and the measurements. Upstream code and corpus are excluded.
