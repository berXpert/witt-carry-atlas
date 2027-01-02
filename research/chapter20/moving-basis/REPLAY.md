# Protocol, assumptions and replay

The assignment on `codex/vela-moving-basis` started at the fetched `origin/main` commit `7c91cbed57000bd261484ec819092edbd95a63ec`. The earlier research branches supplied separate, pinned Python dependencies, checkpoints and records. No prior branch was merged into this worktree. The statements here are finite numerical checks and algebraic descriptions of the implementation. Lean is unchanged.

| Research wheel 0.1.0 | Branch | Commit |
|---|---|---|
| wittrank | codex/vela-rank-lm | `b249d1df5fb11008b97d0c00c938408926daefe1` |
| witttree | codex/vela-rank-tree | `3c074ddab8530bd591bc597856fec50a51579f47` |
| witthier | codex/vela-learn-tree | `236f823a45517d11ac3e8d6d99c654ca8d49983d` |
| wittprobe | codex/vela-probe-tree | `0b850e2d550493f9449e7a9faef1e6185e9f1c9d` |
| wittalgebra | codex/vela-tree-algebra | `4dca5e0d774edda3c67befdcecc6d464b5afe0c9` |
| wittplan | codex/vela-tree-planner | `57e4e67a1dea2fdb90ee64e08292a82f6f136c6d` |
| wittlearn | codex/vela-learn-coords | `9462e89357bac074861a53244c4ba45698bc9405` |

## What a change preserves

[Implementation](wittmove/transport.py) · [Pairwise method](wittmove/pairs.py) · [Independent replay tests](tests/test_transport.py)

For a layer with matrix `U D` choose an invertible R. Replace U by `U R` and D by `inverse(R) D`. Bias is unchanged. In row notation, U gradients transform on the right by `T = inverse(R).T` and rows of transposed D gradients by `T = R`. The first Adam moment uses the gradient rule. A full raw second moment C would transform as `T.T C T`. The optimizer stores only the diagonal. Retaining the original step counter preserves bias correction. Neither preserving the current product nor transporting past moments makes subsequent AdamW steps invariant.

* **Pairs.** Keep one extra exponentially weighted product of the two gradient components in each fixed pair, for every row. Start at zero and use that parameter's Adam beta2. This makes the complete two-by-two second moment available whenever the basis moves. The extra storage is half the trainable factor count. Transform the covariance and return its diagonal to AdamW. This recovers the second moments of the actual past gradients re-expressed at the current coordinates, up to rounding. It cannot recover gradients from a hypothetical different training trajectory.
* **Choosing a move.** Sum U and transposed-D gradient squares over rows by coordinate, obtaining a and b. When enabled choose `s = ((a+f)/(b+f))^(1/4)` clipped to reciprocal limits with `f = .01 mean(a+b) + 1e-30`. This balances the two squared energies in the unregularized case. For each consecutive pair, sum the corresponding two transformed covariance blocks. If twice the absolute off-diagonal divided by trace plus floor reaches .08, take the nearest Jacobi diagonalization angle modulo a quarter turn, capped at .08 radians. Set R to the diagonal scales times these block rotations. Scaling-only uses a 1.04 cap and no cross storage. The pairwise-only run sets scales to one. Joint uses both. The stored field `gain` for pairs is the average normalized off-diagonal magnitude, independent of whether the cutoff is met. Each interval is 25 steps in the character runs.
* **Full changes.** For the most recent eight clipped gradients form rank-space Grams A and B of the same two factor row sets, alternating batches into two folds. Use the earlier `metric_transform` with ridge .01 relative to the joint mean trace and limit 1.35, then rotate by the eigenvectors of the sum of the transformed Grams. The drift rule requires a fractional reduction above .04 in the sum of square roots of the diagonal of the combined Gram on the second fold. Refit accepted layers on both folds. This proxy differs from measured loss. Periodic accepts all. Both check every 100 updates on characters.
* **History controls.** For general rotations the diagonal approximation multiplies each second-moment row by the elementwise square of T. Window replay projects the moment at the beginning of the window this way, decays it, then adds the eight transformed gradient squares with their correct exponential weights. This is exact for that window. Earlier correlations remain unknown. The reset control drops both moments and step age only for changed factors. All modes leave other parameters alone. The optimizer must see the same gradients that the controller observed.
* **Checks.** Direct double-precision tests independently recover the applied change by least squares and re-express all stored past gradients across multiple moves. They include complete and partial windows, rejection, invalid inputs, exact pairwise resume and the vocabulary likelihood identity. The probe in the training script checks a small batch at each change. There is no uniform error bound for arbitrary ill-conditioned matrices.

## Character controls

[Training loop](examples/moving.py) · [Model and evaluation](examples/model.py) · [Historical controls](results/controls.json) · [Score audit](examples/report.py)

* Apple M1 Pro, 16 GiB, macOS arm64, Python 3.12.13, torch 2.14.1, NumPy 2.5.4, SciPy 1.18.1 and threadpoolctl 3.8.0. Each training job uses one PyTorch thread. Some seeds and model tasks ran concurrently. Use the separate sequential CPU measurements for speed. Wall times are hardware and load specific.
* The dense baseline uses the unmodified [nanochat GPT](https://github.com/karpathy/nanochat/blob/92d63d4e8bb4df75c3b71618f31ddde2378b2bcd/nanochat/gpt.py) in the earlier four-block, width-192, four-head, full-attention configuration with a 768-wide MLP. We use its architecture with a custom CPU training loop. The comparison does not reproduce upstream pretraining, instruction tuning or its optimizer stack.
* [Tiny Shakespeare](https://github.com/karpathy/char-rnn/blob/master/data/tinyshakespeare/input.txt), SHA-256 `86c4e6aa9db7c042ec79f339dcb96d42b0075e16b8fc2e86bf0ca57e2dc565ed`, contiguous 90/5/5 splits. Learn the 65-symbol alphabet from training. Each of 16 examples per batch supplies 63 inputs and scores the final 32 next characters. Each validation and test result uses 55,712 targets. Report arithmetic means over per-seed perplexities.
* Use seeds 35, 58, 81 for all controls. Add 104, 127, 150 and 173, 196, 219 for exact transport variants. Use AdamW at .003 for 900 updates then .001 for another 300, each times 40-step warmup and cosine decay to 10%, weight decay .01 and clip at norm 1. Restart both arms after 300 and 900 updates, continuing the first rate schedule after the early restart. Each run scores 614,400 training targets. These are matched update counts. Fitting, calibration, rank edits and probes cost extra.
* All compressed continuations load the previous step-300 activation fit at the 50% projection budget. Each of the nine earlier searches chose axes. Fit that choice directly with 12 training batches at seed + 12,000. Use seed + 1,000 and + 8,000 for the two schedules, replaying the first 300 draws without stepping. Check logits on four independent training draws at +24,000. Skip boundary changes at the end of each optimizer's lifetime. Full moves therefore occur at most at 400, 500, 600, 700, 800, 1000 and 1100. The 25-step schedule has 23 then 11 opportunities.
* The archive compares prior rank maps, corpus, revisions and stream digests. Six dense and balanced scores originated in the tree-planner records, three in the learn-coords follow-up. The score replay requires identical training streams and starting compact checkpoint digests. Regenerating a checkpoint on a different PyTorch build can change serialization, eigenvectors and trajectories. Keep new records separate if fingerprints differ. All seeds are exploratory, with repeated inspection of held-out results, no fresh corpus and no claim of statistical superiority.

## Reproduce

The [offline demo](README.md) includes all wheels and measurements. The four score replays there also run with standard Python in a clean checkout, without the wheels. For source builds use the sibling learn-coords artifacts or rebuild its dependencies from the listed commits. The commands below assume the indicated worktree layout and an environment containing PyTorch. The previous checkout needs its `dist/upstream/nanochat` directory with the pinned initializer, gpt, common, flash_attention and optim files, plus the pinned corpus. The release zip supplies the seven earlier wheels as well.

~~~sh
prev=../../../../witt-vela-learn-coords/research/chapter20/learn-coords
mkdir -p dist
unzip -o "$prev/dist/wittlearn-demo.zip" 'wheels/*' -d dist
python3 -m pip install dist/wheels/*.whl '.[bench,lm]'
cp -R "$prev/dist/upstream" dist/
cp "$prev/dist/shakespeare.txt" "$prev/dist/scale-300-35.pt" dist/
cp "$prev"/dist/initial-300-50-*.pt dist/
export PYTHONPATH=.:dist/upstream NANOCHAT_DTYPE=float32 TOKENIZERS_PARALLELISM=false
export VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1
python3 -B -m unittest discover -s tests -v
python3 -B -m examples.demo
~~~

To regenerate missing step-300 inputs, run the prior checkout's `examples.prefix --seeds 35 58 81 104 127 150 173 196 219` and `examples.prepare --cut 300 --seeds 35 58 81 104 127 150 173 196 219` as modules from that directory after following its setup. Full reruns replace matching local JSON and checkpoints. From this directory run the character jobs below. For the speed script also generate the seed-35 release checkpoint from [the rank commands](RANK.md).

~~~sh
python3 -B -m examples.moving --modes fixed drift periodic diagonal reset
python3 -B -m examples.moving --modes ema pairs joint --seeds 35 58 81 104 127 150 173 196 219
python3 -B -m examples.speed
python3 -B -m examples.report --archive "$prev/results" --only character
~~~

See [rank](RANK.md), [BPE nanochat](LARGER.md), [pretrained GPT-2](GPT2.md) and [local Qwen3](QWEN.md) for the other runs, inputs, exact cutoffs and failed guesses. To rebuild the distribution after generating the documented checkpoints and tokenizer, run `python3 -m pip wheel --no-deps -w dist .` and `python3 -B -m examples.bundle`. The bundle includes the evidence and four locally trained checkpoints. No third-party pretrained files are included.
