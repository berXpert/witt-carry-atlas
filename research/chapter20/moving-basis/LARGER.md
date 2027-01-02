# Scaling nanochat to 12.58M parameters with byte-pair encoding

After moving from 1.82M to 12.58M parameters and from characters to subwords, **the dense baseline had the lowest mean held-out loss**. Compressing the projections saved about 42% of parameters. Changing their internal coordinates repeatedly during training raised test perplexity by 5.38% over keeping the initial learned axes.

[Training](examples/large.py) · [Timing and first-change replay](examples/large_speed.py) · [Verification](examples/large_report.py) · [Tokenizer and windows](wittmove/language.py) · [Raw measurements](results/)

## Matched continuations

The table reports arithmetic means over six initialization and minibatch seeds. All rows use the same train-only vocabulary, scoring windows, update budget and learning-rate schedule. Lower is better for both token perplexity and bits per scored source byte. Differences between the compressed rows isolate the effect of the online controller, including its optimizer-state transport. The dense comparison includes the effects of factorization, rank choice and extra fitted biases.

| Model | Trainable parameters | Validation PPL | Validation bits/byte | Test PPL | Test bits/byte |
|---|---:|---:|---:|---:|---:|
| Conventional dense | 12,583,166 | 97.995 | 2.9054 | 100.545 | 2.9702 |
| One-shot axes | 7,264,766–7,270,910 | 101.224 | 2.9256 | 104.880 | 2.9964 |
| Evolving axes | 7,264,766–7,270,910 | 106.066 | 2.9545 | 110.526 | 3.0294 |
| Pairwise rotations | 7,264,766–7,270,910 | 101.132 | 2.9250 | 105.139 | 2.9980 |

| Seed | Dense test PPL | Fixed axes | Evolving axes | Projections changed at steps 170, 220, 270, 320 |
|---:|---:|---:|---:|---|
| 35 | 107.45 | 116.10 | 125.99 | 36, 35, 30, 24 |
| 58 | 94.85 | 97.54 | 101.53 | 36, 34, 26, 20 |
| 81 | 104.19 | 108.59 | 115.42 | 36, 31, 30, 18 |
| 104 | 98.43 | 110.49 | 115.42 | 36, 34, 31, 22 |
| 127 | 96.49 | 96.33 | 98.23 | 36, 35, 31, 20 |
| 150 | 101.86 | 100.24 | 106.56 | 36, 33, 30, 26 |

One-shot axes beat dense on two of six seeds. Their mean test perplexity was 4.31% higher. The evolving model lost to the fixed version on all six seeds. Its mean test perplexity was 6.43% higher on the initial three runs and 4.28% higher on the three follow-ups.

The exact pairwise follow-up used the same starts, sliding the axes in fixed adjacent pairs every 25 steps, nine times in each continuation. The angle limit was 0.08 radians and the correlation threshold 0.08. Its test perplexities in seed order were 116.44, 97.67, 106.88, 111.95, 96.18 and 101.71. This gave slightly lower mean validation perplexity than one-time axes. Test perplexity increased by 0.25%, with a gain on two seeds. Storing cross moments cost about 10.1 MiB per model.

The early rank allocation was lopsided. The first two blocks used 72.5–79.8% of the replacement parameters. Each model kept 4–6 of the 36 projections at full rank. A useful next control is to reserve capacity per block and compare that with this global allocation at the same budget. Changing coordinates alone cannot restore missing rank.

At the common restart the teacher scored 208.5761 test PPL and the compact model scored 208.5793. After fitting, choosing the fixed axes altered the compact model's logits by less than 1.19e-6 in relative Frobenius norm on a fresh training batch. Almost preserving the starting predictions did not ensure that later updates kept the same quality.

The six-seed character benchmark in `learn-coords/FINDINGS.md` at commit `9462e89357bac074861a53244c4ba45698bc9405` scored 6.3422 for dense and 6.2765 for one-shot axes after transferring at step 300 of 1,200. Its 65-character alphabet, width 192, four blocks and 614,400 target characters differ from this setting. Here one prediction can cover multiple bytes. A token perplexity near 100 and a character perplexity near 6 use incompatible units. Even the byte-normalized figures depend on context, training budget and evaluation coverage. The new runs have only 92,160 target tokens and sampled windows can overlap. These runs test an early, undertrained regime. They cannot separate scale from tokenizer, batch or schedule changes.

## Why look at the first change?

The controller accepts a basis when it reduces a gradient statistic on alternating minibatches. At the first boundary it accepted 216 of 216 proposals. The following three acceptance rates were 93.5%, 82.4% and 60.2%. A high acceptance rate tells us how often that proxy improves. It gives no guarantee about the next loss.

We replayed the first 50 continuation steps on seeds 35, 58 and 81. Relative logit differences between the matched compact models were below 3.15e-7 immediately after the first basis change. **One further gradient step** gave relative gaps of 1.77–2.26%. After eight steps they were 7.38–7.84%. These probes use eight fresh training windows and the final 64 outputs of each window. Each gap divides the Frobenius norm of the difference by the norm of the fixed model’s logits.

Across all three seeds the first logit update in the evolving model was only 0.45–0.54 times the norm of the corresponding fixed update. The cosine between the two updates was 0.860–0.943. This localizes the divergence to subsequent optimization. These measurements leave open how much comes from changing AdamW’s coordinates and how much from approximating older optimizer moments.

The pairwise replay checked the first change at step 145 against the corresponding fixed model at that step. All three boundary errors were below 2.78 × 10⁻⁷. On the next update the size ratio was 0.9958–0.9995, with cosine above 0.99995. Eight steps later the logit gaps were 0.14–3.78%. The earlier intervention and smaller rotations differ from the full-basis controller, so this does not isolate the effect of exact second moments. Direction cosines use double precision to avoid float32 accumulation error.

## CPU cost

On the same three replays we rotated execution order for the models on one Apple M1 Pro thread per job, after the parallel training jobs completed. Each forward processes four 127-token prompts without gradients. We took 12 measurements after two warmups. Training includes all 50 updates from a fresh AdamW, including clipping, lazy state allocation and either one full or two pairwise opportunities to move. Times are medians of the three per-seed statistics, in milliseconds. Controller time is included in the mean step and shown separately.

| Model | Median forward | Median step | Mean step over 50 | Controller per step |
|---|---:|---:|---:|---:|
| Conventional dense | 25.41 | 90.40 | 90.61 | 0.00 |
| One-shot axes | 22.24 | 75.90 | 76.08 | 0.00 |
| Evolving axes | 22.29 | 75.89 | 100.13 | 24.35 |
| Pairwise rotations | 22.29 | 79.09 | 82.54 | 6.38 |

Averaging over the measured 50-step interval, the fixed student took 16.0% less time per update than dense. Full rotation checks added 31.6% to that mean and pairwise changes added 8.5%. All compact variants share the same forward computation before the first change. The repeat gives a sense of timing noise. The controller runs intermittently, so mean step time captures more of its cost than a typical step. These timings exclude generating inputs, fitting the student and scoring held-out splits. Across the six training runs the median projection fit plus rank search took 15.21 s, followed by 3.90 s for one-shot axis discovery. Absolute timings vary with host load.

**Peak training storage can grow.** At a boundary the controller held 181.2–181.4 MiB for eight recent gradients and the incoming second moment of every factor. Four float32 arrays for each parameter (weights, gradients and two Adam moments) would take about 111 MiB for a compact model and 192 MiB for dense. The extra history alone exceeds that saving. These are tensor counts and exclude activations, migration workspaces and allocator overhead. They do not measure process memory.

## Protocol and limits

* The base of this study was `7c91cbed57000bd261484ec819092edbd95a63ec`. We used [upstream nanochat](https://github.com/karpathy/nanochat/tree/92d63d4e8bb4df75c3b71618f31ddde2378b2bcd) at the linked revision with a custom CPU training loop. These are random initializations of its GPT architecture. No pretrained weights or chat tuning enter this comparison. The model has six width-384 blocks, six query and six KV heads, a 1,536-wide MLP, full causal attention and a 128-token context.
* Split Tiny Shakespeare at character boundaries 1,003,854 and 1,059,624 of 1,115,394. Train a 1,024-entry byte-level BPE on the first segment only, with all 256 bytes in the initial alphabet and no special tokens. Tokenize the other two independently. Exact UTF-8 round trips and summed token byte lengths are checked on all splits. The three lengths are 411,158, 24,516 and 24,905 tokens. The [prefix records](results/large-prefix-35.json) pin the source, tokenizer and stream hashes.
* Each 128-token window supplies 127 inputs. The final 64 outputs predict the final 64 tokens, with 64 to 127 preceding tokens. Evaluation strides by 64 so target spans never overlap. Omit the initial 64 context tokens and any incomplete last span. Count 24,448 validation targets over 55,647 bytes and 24,832 test targets over 55,600 bytes. For total negative log likelihood `L` in nats, compute `exp(L / tokens)` and `L / (bytes × ln 2)`. This measures predictive cost and excludes vocabulary, model and initial-context transmission.
* Use float32 CPU AdamW with default moments, 0.01 weight decay and gradient clipping at 1. Use four windows per update. For zero-based update `j`, multiply 0.0015 by `min((j+1)/30, 1) × (0.55+0.45 cos(π j/360))`. Train the first 120 steps once, then restart AdamW in every arm for 240 steps. The dense baseline keeps all original layers.
* For each seed, [fit](examples/large.py) Q, K, V, attention output and both MLP projections in every block. Use activation regression on 16 batches of four and the Fisher rank policy on eight additional windows with four reverse products. Candidate ranks are 16 through 384 by 16. The **global** ceiling of 5,308,416 includes the new biases. Some individual maps retain full rank. Form the previous `wittlearn` axes using twelve more gradient batches of four without trial updates. All compact runs load the same serialized student. Fitting and calibration are extra work beyond the shared optimizer-step count.
* The evolving arm observes clipped gradients on the last eight steps of each 50-step interval. It fits on alternating batches, requires a proxy reduction above 4% on the other batches and refits accepted changes on all eight. The default ridge is 0.01 and the conditioning limit is 1.35. When moving coordinates, it transports first moments, replays recent gradients for second moments and approximates the older contribution by its diagonal. Every change follows the update. Nothing changes rank at that point.
* For seed `s`, sample training windows with replacement from `s+1000`. Replay the first 120 draws before the four continuations and hash both inputs and targets. Use `s+4000` for fitting windows and the Fisher probe, `s+5000` for probe samples, `s+12000` for axes, `s+15000` to check the initial transformation and `s+18000` for the first-boundary replay probe. Training-only streams may overlap. No validation or test example is used in fitting or gate decisions. Seeds 104, 127 and 150 were added after an initial result on 35. All six appeared in the older character study and use a single corpus and split.

## Reproduction

The stored JSON and Python's standard library suffice for the paired score and timing checks. Run from `research/chapter20/moving-basis` with assertions enabled.

~~~sh
python3 -B -m examples.large_report --timing
python3 -B -m examples.large_report --seeds 104 127 150
~~~

The data replay, training and optional generation demo also need this study's research dependencies, the pinned upstream code in `dist/upstream`, and the [Tiny Shakespeare file](https://github.com/karpathy/char-rnn/blob/master/data/tinyshakespeare/input.txt) at `dist/shakespeare.txt`. The run used Python 3.12, PyTorch 2.14.1, NumPy 2.5.4 and tokenizers 0.23.3. The tokenizer is optional for the rest of the library.

~~~sh
python3 -m pip install tokenizers==0.23.3
export PYTHONPATH=.:dist/upstream NANOCHAT_DTYPE=float32 TOKENIZERS_PARALLELISM=false
export VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1
python3 -B -m unittest discover -s tests -p 'test_language.py' -v
python3 -B -m examples.large_report --verify-data
~~~

To rerun the models, these commands overwrite matching local checkpoints and result files. The first script defaults to the six seeds in the table and the second to the first three. For a quicker trial run `python3 -B -m examples.large --seeds 35` and verify it with `python3 -B -m examples.large_report --seeds 35`. When the checkpoints and tokenizer file are available the demo verifies their vocabulary fingerprint before greedy generation. The first invocation can retrain the vocabulary from the corpus.

~~~sh
python3 -B -m examples.large
python3 -B -m examples.large_speed
python3 -B -m examples.large_report --timing --verify-data
python3 -B -m examples.large_demo --save-tokenizer
python3 -B -m examples.large_demo --path dist/large-fixed-35.pt --steps 16
~~~

The initial seed-35 fixed and full adaptive runs responded to “What is thy name?” with repeated newlines under greedy decoding. Try `--temperature .8 --seed 42 --steps 32` to inspect a seeded sample. These checkpoints are useful for controlled learning tests. They are far from producing coherent dialogue.

The final checkpoint for each arm was reloaded and tested for bitwise-identical CPU logits on two training windows. It contains the model weights, ranks, architecture, upstream revision and tokenizer fingerprint. It omits optimizer state and controller history. The checkpoint supports inference or a new optimizer restart. Continued optimization with the same in-flight state would require saving those separately.
