# Experimental record and reproduction

The assignment on `codex/vela-compact-path` started at the fetched `origin/main` commit `7c91cbed57000bd261484ec819092edbd95a63ec`. Earlier research packages are pinned independent dependencies. Their source branches were not integrated here. The new results are finite measurements and implementation checks. No Lean statements changed.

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
| wittpath | codex/vela-trajectory | `aa396c731b9ae3a7704b0b1c98fc0150144cd70d` |

## Environment and inputs

Apple M1 Pro, macOS arm64, 16 GiB, Python 3.12.13, PyTorch 2.14.1, NumPy 2.5.4, SciPy 1.18.1, tokenizers 0.23.3. CPU training used one PyTorch thread per process. Independent training jobs shared the host. Use the interleaved timings in [findings](FINDINGS.md) for performance. Parallel job durations include resource contention.

We used the unmodified GPT architecture from [nanochat at 92d63d4e](https://github.com/karpathy/nanochat/tree/92d63d4e8bb4df75c3b71618f31ddde2378b2bcd/nanochat) with the five files `__init__.py`, `common.py`, `flash_attention.py`, `gpt.py` and `optim.py` under `dist/upstream/nanochat`. The [Tiny Shakespeare](https://github.com/karpathy/char-rnn/blob/master/data/tinyshakespeare/input.txt) SHA-256 is `86c4e6aa9db7c042ec79f339dcb96d42b0075e16b8fc2e86bf0ca57e2dc565ed`. This is a matched CPU comparison. It uses a small custom training loop, data and optimizer in place of the official pretraining stack.

## Audit the saved evidence

From this directory or the extracted demo, with assertions enabled, the following use the Python standard library only. [The main audit](examples/report.py) recomputes the selection rules, counts, training digests comparisons, aggregation and timing medians from the saved numbers. Raw hashes are observations, so rechecking model bytes requires checkpoints. The [long audit](examples/long_report.py) checks training windows across runs and the sampled evaluation panel. The other audits cover integer deployment and symmetry controls.

~~~sh
python3 -B -m examples.report
python3 -B -m examples.long_report --suffix
python3 -B -m examples.native_report
python3 -B -m examples.orbit_report
~~~

## Source setup

The research wheel dependencies come from the pinned experiments above. The local demo includes them under `wheels/`. For a source checkout with the prior sibling directory and its experimental files present, run from `research/chapter20/compact-path` in a fresh environment. The previous package's own replay instructions describe rebuilding the archived artifacts. Avoid overwriting the saved reference evidence when rerunning these commands. Use a separate experiment directory for fresh results.

~~~sh
prev=../../../../witt-vela-trajectory/research/chapter20/trajectory
mkdir -p dist results
unzip -o "$prev/dist/wittpath-demo.zip" 'wheels/*' -d dist
python3 -m pip install dist/wheels/*.whl '.[bench,lm]'
cp -R "$prev/dist/upstream" dist/
cp "$prev/dist/shakespeare.txt" "$prev/dist/large-vocab.json" "$prev/dist/deploy-35.pt" dist/
cp "$prev"/dist/large-prefix-*.pt "$prev"/dist/large-student-*.pt "$prev"/dist/budget-50-*.pt dist/
export VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
export PYTHONPATH=.:dist/upstream NANOCHAT_DTYPE=float32 TOKENIZERS_PARALLELISM=false
python3 -B -m unittest discover -s tests -v
python3 -B -m examples.demo
~~~

## Nanochat test definition

* Six seeds 35, 58, 81, 104, 127, 150 from the former experiment. Each model uses six blocks of width 384 with six attention heads, a 1,536-wide MLP and a 128-token context. Split 1,115,394 characters at 1,003,854 and 1,059,624. Fit a 1,024-entry byte-level BPE on training only. Sample four 128-token windows per update with replacement, score their last 64 tokens. Validation and test score 24,448 and 24,832 targets respectively with nonoverlapping target spans. Per seed, perplexity is exp(total nats / tokens). Group values average the individual perplexities. The 360 steps score 92,160 training targets.
* With seed + 1,000 replay the original 120 draws and hash the continuation inputs and targets. Use an identical optimizer restart at step 120. AdamW, 0.01 weight decay, maximum gradient norm 1. For zero-based j multiply .0015 by `min((j+1)/30,1) × (.55+.45 cos(π j/360))`.
* The previous records were imported from the pinned `budget-controls.json`, six `budget-50` records and saved checkpoints. The [starting-state script](examples/starts.py) verifies prefix file hashes, the tokenizer and all reconstructed compact starting scores. It reuses the six historical rank maps and fits them on 16 batches of four with seed + 4,000. Derive the fixed training axes from 12 more batches at seed + 12,000. No held-out samples drive the fit or the four-step selector. See [findings](FINDINGS.md) for thresholds, candidate sets and failures.
* The [paired audit](examples/paired.py) alternates model order, checking equality at every update of seed 35. The [six-seed replay](examples/runs.py) uses final parameter digests and the earlier saved losses every 40 steps. Final quality uses the original full forward, including for the reduced training variants. `associate` checkpoints keep both factors. Apply `reassociate` again after reloading those particular files to restore the multiplication order.
* [Timing](examples/speed.py) uses seeds 35, 58, 81. In each phase, pre-draw the same training batches, rotate the order of eight models each round, warm up twice, and time 24 rounds. The score phase excludes gradients, the train phase includes the loss, backward, clipping and AdamW. Report the median of the three per-seed medians. Check that the final parameter digests after 26 updates agree within each ordinary/stable pair. Timers exclude model creation, fitting, one-time selection, data drawing, evaluation and I/O. The two larger models have [separate timings](LONG.md) that account for the dense prefix and fitting.
* For the [larger replay](examples/replay.py), first generate the larger training records and checkpoints using [the long protocol](LONG.md). Reuse the same 240-step prefix and fitting procedure, verify the rank map, then replace the loss computation with stable suffix execution through step 720. Check all 480 continuation losses per seed and the full final model against the recorded floor checkpoint.

## Remeasure

These commands write the corresponding JSON and model files. The archive command needs the prior experiment's local checkpoints. It may be skipped when using the supplied [previous records](results/previous.json). The CPU and PyTorch build matter for exact arithmetic comparisons. Binary checkpoint files may have different container hashes after reserialization.

~~~sh
python3 -B -m examples.starts --archive "$prev"
python3 -B -m examples.starts
python3 -B -m examples.runs --modes full bias associate fold future
python3 -B -m examples.paired --kind dense --seed 35
python3 -B -m examples.paired --kind compact --seed 35
python3 -B -m examples.speed
~~~

Follow [the long experiment](LONG.md), [the integer inference experiment](NATIVE.md) and [the symmetry controls](ORBITS.md) for their respective inputs and commands. Once the long checkpoints exist, run the following.

~~~sh
python3 -B -m examples.replay
python3 -B -m examples.report
python3 -B -m examples.long_report --suffix --verify-data
python3 -B -m examples.native_report --resolve
python3 -m pip wheel --no-deps -w dist .
python3 -B -m examples.bundle
~~~

The archive contains all records, source and wheels plus three optional seed-35 Shakespeare checkpoints. Large training inputs, third-party nanochat code, WikiText-2 checkpoints, Python dependencies and native binaries are excluded. A C++17 compiler is required for the native tests and demo. The research branch stores source, documentation and JSON. Local generated archives and weights are ignored.
