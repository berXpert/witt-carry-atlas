# Experimental record and reproduction

The assignment on `codex/vela-trajectory` started at the fetched `origin/main` commit `7c91cbed57000bd261484ec819092edbd95a63ec`. Earlier research packages are pinned independent dependencies. Their source branches were not integrated here. The new results are finite measurements and implementation checks. No Lean statements changed.

| Research wheel 0.1.0 | Branch | Commit |
|---|---|---|
| wittrank | codex/vela-rank-lm | `b249d1df5fb11008b97d0c00c938408926daefe1` |
| witttree | codex/vela-rank-tree | `3c074ddab8530bd591bc597856fec50a51579f47` |
| witthier | codex/vela-learn-tree | `236f823a45517d11ac3e8d6d99c654ca8d49983d` |
| wittprobe | codex/vela-probe-tree | `0b850e2d550493f9449e7a9faef1e6185e9f1c9d` |
| wittalgebra | codex/vela-tree-algebra | `4dca5e0d774edda3c67befdcecc6d464b5afe0c9` |
| wittplan | codex/vela-tree-planner | `57e4e67a1dea2fdb90ee64e08292a82f6f136c6d` |
| wittlearn | codex/vela-learn-coords | `9462e89357bac074861a53244c4ba45698bc9405` |
| wittmove | codex/vela-moving-basis | `821aee3ea96ce530dffd0fd2e5145eafc2f7f3ea` |

## Environment and inputs

Apple M1 Pro, macOS arm64, 16 GiB, Python 3.12.13, PyTorch 2.14.1, NumPy 2.5.4, SciPy 1.18.1, tokenizers 0.23.3. CPU training used one PyTorch thread per process. Independent training jobs shared the host. Use the interleaved timings in [findings](FINDINGS.md) for performance. Parallel job durations include resource contention.

We used the unmodified GPT architecture from [nanochat at 92d63d4e](https://github.com/karpathy/nanochat/tree/92d63d4e8bb4df75c3b71618f31ddde2378b2bcd/nanochat) with the five files `__init__.py`, `common.py`, `flash_attention.py`, `gpt.py` and `optim.py` under `dist/upstream/nanochat`. The [Tiny Shakespeare](https://github.com/karpathy/char-rnn/blob/master/data/tinyshakespeare/input.txt) SHA-256 is `86c4e6aa9db7c042ec79f339dcb96d42b0075e16b8fc2e86bf0ca57e2dc565ed`. This is a matched CPU comparison. It uses a small custom training loop, data and optimizer in place of the official pretraining stack. The pretrained studies use different vocabularies and scoring windows. Compare perplexities only within each setting.

The demo archive supplies wheels, scripts and records. For a source checkout use the previous sibling package with its original inputs or rebuild the pinned dependencies. Run commands from the current package directory. Keep the previous results directory read-only.

~~~sh
prev=../../../../witt-vela-moving-basis/research/chapter20/moving-basis
mkdir -p dist
unzip -o "$prev/dist/wittmove-demo.zip" 'wheels/*' -d dist
python3 -m pip install dist/wheels/*.whl '.[bench,lm]'
cp -R "$prev/dist/upstream" dist/
cp "$prev/dist/shakespeare.txt" "$prev/dist/large-vocab.json" "$prev/dist/scale-300-35.pt" dist/
cp "$prev"/dist/large-prefix-*.pt "$prev"/dist/large-student-*.pt dist/
export VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1
export PYTHONPATH=.:dist/upstream NANOCHAT_DTYPE=float32 TOKENIZERS_PARALLELISM=false
python3 -B -m unittest discover -s tests -v
python3 -B -m examples.demo
~~~

## Nanochat test definition

* Six seeds 35, 58, 81, 104, 127, 150 from the former experiment. Each model uses six blocks of width 384 with six attention heads, a 1,536-wide MLP and a 128-token context. Split 1,115,394 characters at 1,003,854 and 1,059,624. Fit a 1,024-entry byte-level BPE on training only. Sample four 128-token windows per update with replacement, score their last 64 tokens. Validation and test score 24,448 and 24,832 targets respectively with nonoverlapping target spans. Per seed, perplexity is exp(total nats / tokens). Group values average the individual perplexities. The 360 steps score 92,160 training targets.
* With seed + 1,000 replay the original 120 draws and hash the continuation inputs and targets. Use an identical optimizer restart at step 120. AdamW, 0.01 weight decay, maximum gradient norm 1. For zero-based j multiply .0015 by `min((j+1)/30,1) × (.55+.45 cos(π j/360))`. See [the shared training code](examples/large.py), [block protocol](BUDGET.md) and [historical measurements](results/budget-controls.json).
* The [rank selector](examples/select.py) rebuilds each allocation from identical activation and Fisher profiles at offsets 4,000 and 5,000. Use twelve training calibration batches at +12,000 for gradient axes. The global result must reproduce the original student's parameter digest. Use twelve separate training steps at +39,000 and eight probe windows at +40,000. Draw the auxiliary batches before the trials, center logits over the vocabulary at each position and compare only the last 64 predictions. The comparison uses training inputs and labels exclusively. The decision is evaluated by matching each selected rank map to its full continuation with the same seed. The larger model serves as the reference and exceeds the candidate budget.
* For [online scale selection](examples/trajectory.py) at steps 120, 180, 240, 300 draw one probe and three auxiliary training batches from +30,000. A new fixed audit batch at +33,000 measures gaps after 1, 8, 24 and 60 real steps for each interval. Use the seventeenth draw at +30,000 for final-only calibration. The [ablation](examples/ablation.py) holds the first learned scales fixed across 48 real steps on the first three seeds. [Deployment](examples/deploy.py) calibrates the half-share floor on the same seventeenth training draw. All trials use deterministic probes. See [the trajectory study](TRAJECTORY.md) for the objective, assumptions and controls.
* Four policies, many pilot settings and one shared evaluation corpus make this exploratory. Match scores against archived runs with care when reserializing checkpoints. Identical file hashes depend on the original serializer. Even parameter trajectories can change with the numerical backend.

## Rerun

The following regenerate matching local JSON and checkpoints. The included score reports skip this work. When the original prefix artifacts are unavailable, `python3 -B -m examples.large --modes build fit fixed` recreates local equivalents using the original implementation. Archive fresh baselines separately if bytes change. The original checkpoints and their hashes are required for literal reproduction of this audit. The optional `examples.references "$prev"` command extracts the prior trained parameter digests and recorded losses when the original files are available.

~~~sh
python3 -B -m examples.budget
python3 -B -m examples.budget --projection --floors 50
python3 -B -m examples.budget_report --resolve
python3 -B -m examples.select
python3 -B -m examples.trajectory --previous "$prev"
python3 -B -m examples.ablation
python3 -B -m examples.deploy
python3 -B -m examples.speed
python3 -B -m examples.report
~~~

The trajectory command compares directly against the earlier trained checkpoints. Without the `--previous` option the audit reads the saved reference digests instead. Add `--lockstep` to run a simultaneous reference on every seed. The original run did this on seed 35. See [GPT-2](STACK.md) and [Qwen3](INTERNAL.md) for their model revisions, libraries, caches, scoring, and independent checks.

To bundle after the measurements use `python3 -m pip wheel --no-deps -w dist .` and `python3 -B -m examples.bundle`. The source study directory and package exclude raw weights and activation caches of the pretrained models.
