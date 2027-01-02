# Experimental record and reproduction

The assignment on `codex/vela-optim-dynamics` started at the fetched `origin/main` commit `7c91cbed57000bd261484ec819092edbd95a63ec`. Earlier research packages are pinned independent dependencies. Their source branches were not integrated here. The new results are finite measurements and implementation checks. No Lean statements changed.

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
| wittstep | codex/vela-compact-path | `0d2c21e8ae8c2739e0c85adb855113f8c98002bc` |

## Environment and inputs

Apple M1 Pro, macOS arm64, 16 GiB, Python 3.12.13, PyTorch 2.14.1, NumPy 2.5.4, SciPy 1.18.1, tokenizers 0.23.3. CPU training used one PyTorch thread per process. Independent training jobs shared the host. Use the interleaved timings in [findings](FINDINGS.md) for performance. Parallel job durations include resource contention.

We used the unmodified GPT architecture from [nanochat at 92d63d4e](https://github.com/karpathy/nanochat/tree/92d63d4e8bb4df75c3b71618f31ddde2378b2bcd/nanochat) with the five files `__init__.py`, `common.py`, `flash_attention.py`, `gpt.py` and `optim.py` under `dist/upstream/nanochat`. The [Tiny Shakespeare](https://github.com/karpathy/char-rnn/blob/master/data/tinyshakespeare/input.txt) SHA-256 is `86c4e6aa9db7c042ec79f339dcb96d42b0075e16b8fc2e86bf0ca57e2dc565ed`. This is a matched CPU comparison. It uses a small custom training loop, data and optimizer in place of the official pretraining stack.

## Audit without retraining

Run from the extracted archive or this package directory. With Python assertions enabled, these reports recompute the tables and check consistency of the shipped JSON. No external libraries are required to run these four commands. Model digests are recorded observations. Checking the actual bytes again requires the relevant checkpoints.

~~~sh
python3 -B -m examples.report
python3 -B -m examples.depend_report
python3 -B -m examples.lazy_report
python3 -B -m examples.precision_report
~~~

## Setup for a source checkout

The research packages above are independent dependencies. Use the preceding experiment's wheels or extract this experiment's archive, which includes all eleven. The commands assume the previous sibling experiment still has its generated checkpoints. The earlier replay instructions cover their construction. Run in a fresh Python 3.12 environment with the pinned PyTorch build, SciPy, NumPy, threadpoolctl and tokenizers. A local C++17 compiler is required for the native kernels. The calibrated PyTorch optimizer runs without it.

~~~sh
prev=../../../../witt-vela-compact-path/research/chapter20/compact-path
mkdir -p dist/long dist/wheels results
cp "$prev"/dist/wheels/*.whl "$prev"/dist/wittstep-*.whl dist/wheels/
python3 -m pip install dist/wheels/*.whl '.[lm,bench]'
cp -R "$prev/dist/upstream" dist/
cp "$prev"/dist/shakespeare.txt "$prev"/dist/large-vocab.json dist/
cp "$prev"/dist/start-*.pt "$prev"/dist/large-prefix-*.pt "$prev"/dist/long-prefix-*.pt dist/
cp "$prev"/dist/long/data.pt "$prev"/dist/long/vocab.json dist/long/
export VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1 TOKENIZERS_PARALLELISM=false
export PYTHONPATH=.:dist/upstream NANOCHAT_DTYPE=float32
python3 -B -m unittest discover -s tests -v
python3 -B -m examples.depend_report --verify
~~~

The [previous controls](results/previous.json), six `run-full` records, `paired-dense-35`, three `speed` records, `long-data`, three each of `long-prefix`, `long-run` and `replay` were copied from the preceding experiment. All other records are generated in this assignment. Use a separate copy for remeasurement as the following commands replace individual results.

## Experiments

* Shakespeare uses seeds 35, 58, 81, 104, 127, 150. The split points in the 1,115,394-character corpus are 1,003,854 and 1,059,624. Use a 1,024-entry byte-level BPE trained on the training split only. Six blocks of width 384, six heads, 1,536-wide MLP, 128-token context, full causal attention. The 120-step dense prefix precedes a fresh optimizer and 240 continuation steps. Compact starts reuse the prior fitted factors and fixed gradient coordinates with at least half an even share of projection storage reserved per block. Validate the initial parameter digest. Score 24,448 validation and 24,832 test targets without overlapping target spans.
* [WikiText-2 raw](https://huggingface.co/datasets/Salesforce/wikitext/tree/b08601e04326c79dfdd32d625aee71d232d685c3/wikitext-2-raw-v1) uses separate official splits, a train-only 1,024-entry BPE and seeds 35, 58, 81. The [preparation script](examples/long_text.py) and [manifest](results/long-data.json) pin file hashes. Six blocks of width 512, eight heads and a 2,048-wide MLP. Refit from the same 240-step prefix using 16 four-window batches and an eight-window probe at seed + 4,000, four Fisher probes at +5,000 and 12 batches at +12,000 for gradient axes. Match the earlier half-share allocation at rank increments of 16 and the same total spend. Check on four windows at +15,000. Continue to update 720. Validation and test each use 512 evenly spaced 128-token windows with disjoint scored suffixes of 64. Compare against earlier 480-loss traces, dense and compact metrics and compact final digests.
* Both tasks draw four training windows at a time from a generator at seed + 1,000. Skip the dense prefix draws and verify the SHA-256 of all continuation inputs and targets. The first 127 tokens predict the last 64. For update j from zero and run length T, learning rate is `0.0015 × min((j+1)/30,1) × (0.55+0.45 cos(π j/T))`. AdamW uses default betas, epsilon 10⁻⁸, weight decay 0.01 and global gradient norm clipping at 1. Each final evaluation executes the full model. Perplexity is exp(total negative log likelihood / target count), averaged over seeds after exponentiating. The corpora have different tokenizers and evaluation sets.
* [Training](examples/train.py) uses the previous stable suffix path. [Frame selection](examples/frames.py) uses optimizer state after 16, 64, 128 and 192 updates. Its permanent-switch control moves at 16. [Isolated comparisons](examples/check.py) replay the very same clipped gradients from the default reference. [Timings](examples/timing.py) rotate the order on the first three seeds, two warmups then 18 observations per seed. Each seed contributes one median. End-to-end update timers cover zeroing, forward, loss, backward, clipping and the optimizer. They exclude data loading, discovery, compilation, validation and I/O. The timed frame is selected after two warmups. The nine-method and six-method experiments are separate runs. Training jobs shared the machine. Use the interleaved comparisons for speed.

~~~sh
python3 -B -m examples.train --storage fp32 raw16 rms16 fused partition
python3 -B -m examples.train --kind dense --seeds 35 --storage fp32
python3 -B -m examples.train --kind wiki --storage fp32 partition
python3 -B -m examples.frames
python3 -B -m examples.check
python3 -B -m examples.timing
python3 -B -m examples.timing --followup
python3 -B -m examples.report
~~~

See [row discovery](DEPENDENCIES.md), [lazy embeddings](LAZY.md) and [integer training](PRECISION.md) for their controls, code and commands. The training experiments require the specified checkpoint histories. The local archive contains three example models, the source, results and dependencies as wheels. Input corpora, upstream source, training starts, larger model files and compiled binaries stay outside it.

~~~sh
python3 -m pip wheel --no-deps -w dist .
python3 -B -m examples.bundle
~~~
