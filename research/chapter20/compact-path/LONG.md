# A longer nanochat comparison on WikiText-2

[Data preparation](examples/long_text.py) · [Common prefix](examples/long_prefix.py) · [Continuations](examples/long_run.py) · [Numerical audit](examples/long_report.py) · [Tests](tests/test_long.py)

**In three paired WikiText-2 runs, the smaller model scored lower test perplexity each time and took less training time.** Compared with dense nanochat, reserving at least half of an even block share reduced mean test perplexity from 166.017 to 159.684 (3.815%). The mean paired difference was −6.334, with a sample standard deviation of 1.247. The seed count is small, and each model trained for only part of one pass through the data.

The compressed model preserved early predictions closely, with relative logit differences of 0.0000095–0.000020 at conversion. Its subsequent trajectory diverged. Mean absolute differences in training loss on matched batches grew from 0.0169 to 0.0369 nats per token between the first and last 120-step sections of the continuation. This is evidence for effective learning at this budget, with no guarantee of identical future updates.

A follow-up control gave the same coefficient budget to the earlier global allocator. It reached 159.554 mean test perplexity, 0.130 lower than the block floor, and finished below dense on all three seeds. The block floor won two direct seed comparisons and had slightly lower mean validation perplexity. This experiment therefore supports compact training, while leaving the choice of allocation unresolved. In the earlier Shakespeare study the floor had a much clearer lead over the global plan.

## Results

| Model | Parameters | Validation PPL | Test PPL | Test bits per byte |
|---|---:|---:|---:|---:|
| Dense nanochat | 21,496,134 | 169.094 | 166.017 | 2.85747 |
| Global ranks | 12,045,638–12,053,830 | 162.799 | 159.554 | 2.83498 |
| Half-share floor | 12,045,638–12,053,830 | 162.644 | 159.684 | 2.83582 |

| Seed | Dense nanochat test PPL | Global ranks test PPL | Half-share floor test PPL |
|---|---:|---:|---:|
| 35 | 154.294 | 148.805 | 148.323 |
| 58 | 182.622 | 177.482 | 174.900 |
| 81 | 161.136 | 152.375 | 155.828 |

On the smaller validation panel, the early ranking changed as optimization progressed. The following are arithmetic means across three seeds. These values use fewer positions than the first table.

| Update | Dense nanochat panel PPL | Global ranks panel PPL | Half-share floor panel PPL |
|---|---:|---:|---:|
| 240 | 252.553 | 252.552 | 252.553 |
| 360 | 219.732 | 221.446 | 220.384 |
| 480 | 189.694 | 188.013 | 189.168 |
| 600 | 174.185 | 170.427 | 169.531 |
| 720 | 165.214 | 159.239 | 158.833 |

## Compute and timing

| Seed | Prefix s | Dense continuation s | Floor continuation s | Floor fit and axes s | Dense total s | Floor total s |
|---|---:|---:|---:|---:|---:|---:|
| 35 | 45.57 | 227.05 | 158.18 | 28.40 | 272.62 | 232.15 |
| 58 | 49.27 | 225.68 | 156.98 | 25.57 | 274.95 | 231.82 |
| 81 | 51.07 | 229.00 | 160.63 | 28.84 | 280.08 | 240.55 |

The median across seeds of each continuation's mean step time was 473.02 ms for dense and 329.54 ms for the compact floor. The median paired time saving per step was 30.33%. Including the common prefix and measured setup gives a median paired time saving of 14.84%. The additional global runs ran separately, under different host loads, so the timing comparison uses only dense and floor.

The compact models use 43.93–43.96% fewer trainable parameters overall and 50.17–50.22% fewer forward multiply–adds in the selected projections after the switch. The timed setup includes a second rank optimization and the training-only probes that dense training skips. Combined with the 240 common steps, the 480 compact steps save about a third of the selected projection work in the 720-step optimizer schedule before setup. The paired continuation speedups ranged from 1.426× to 1.438×. Batch selection, evaluation and checkpoint I/O are excluded.

## Can the final layer skip work without changing the next update?

[This separate test](examples/long_suffix.py) takes the six trained dense and floor checkpoints and starts fresh AdamW optimizers at 0.00015. For eight more updates each, it compares the standard full forward against computing the final attention output projection, final MLP and vocabulary head only on the 64 positions scored. All attention dependencies are retained. Each variant trains on the same four-window batches from seed + 20,000. These extra steps do not affect the 720-step results or the timings.

| Model | Reduction in backward pass | First discrepancy | Relative logit difference on a new batch after step 8 |
|---|---|---|---:|
| Dense | Full or shortened | None observed | 0 |
| Floor | Full | None observed | 0 |
| Floor | Full length for bias only | Update 1 in all seeds | 1.34–1.45 × 10⁻⁷ |
| Floor | Shortened | Update 1 in all seeds | 1.32–1.45 × 10⁻⁷ |

The full reduction (`stable=True`) restores zero rows for the omitted positions when accumulating weight and bias gradients. Maximum absolute differences were zero at every checked step across supervised logits, loss, clipped gradients, parameters, both AdamW moments and step counters. Shortening all reductions on the compact models produced identical initial logits but nonzero gradient differences. The bias-only variant uses a separate bias addition and already differed in its initial logits. These are finite float32 CPU observations. They do not establish exact equality on other hardware or over longer runs.

For each batch the shortened forward avoids 4 × 63 times the relevant matrix weight count, or 726,663,168 multiply–adds on dense models and 289,013,760–293,142,528 on compact models. Full gradient reductions still do work at the original length. The count excludes padding, kernel launch and other overhead and does not predict latency.

## How the benchmark changed

This test builds on the six-seed Tiny Shakespeare experiment from `wittpath` at `aa396c731b9ae3a7704b0b1c98fc0150144cd70d`. A one-time learned basis with a block floor had reached 100.241 mean test perplexity versus dense nanochat's 100.545. The earlier unconstrained rank allocation reached 104.880. Those results used an independently trained vocabulary. **Perplexity numbers from different rows of the setup comparison are in different token units.** The new test changes text, width and training duration together, so no single change explains the outcome.

| Setup | Dense parameters | Tokenized training corpus | Common prefix | Total updates | Scored training targets |
|---|---:|---:|---:|---:|---:|
| Previous Tiny Shakespeare | 12,583,166 | 411,158 | 120 | 360 | 92,160 |
| WikiText-2 raw | 21,496,134 | 4,240,472 | 240 | 720 | 184,320 |

All three WikiText-2 runs use the same train-only tokenizer. Even the longer schedule scores only 4.35% as many targets as there are training tokens, with overlap from sampling with replacement. This is an early learning test. The results leave open what happens at convergence, on larger vocabularies, on long contexts, or on chat tasks.

## Protocol and exact cutoffs

* Use [Salesforce WikiText, wikitext-2-raw-v1 at b08601e0](https://huggingface.co/datasets/Salesforce/wikitext/tree/b08601e04326c79dfdd32d625aee71d232d685c3/wikitext-2-raw-v1). The Parquet SHA-256 values and encoded stream hashes are recorded in [the input manifest](results/long-data.json). Keep the official train, validation and test splits separate. Fit a 1,024-entry ByteLevel BPE with all 256 byte symbols on the 36,718 training rows only, then encode each row as supplied without inserting extra separators. Verify every row round-trips and check total byte lengths. Windows may cross row and article boundaries within a split. No text or tokenizer from this corpus is bundled.
* Use 128-token windows. The initial 127 tokens are inputs and the final 64 tokens are scored as next-token targets. Validation has 444,047 tokens and test has 503,085. Evaluate a deterministic panel of 512 windows in each split. If there are `n = floor(tokens / 64) − 1` possible windows on a stride-64 grid, choose starts `64 × floor(i × (n − 1) / 511)` for i from 0 through 511. This scores 32,768 distinct targets covering 84,564 validation and 84,532 test bytes. At intermediate steps take every fourth validation window in the panel. Perplexity is exp(total negative log likelihood in nats / target count). Bits per byte divide that same total by the scored byte count and ln(2).
* Use the upstream [nanochat GPT architecture](https://github.com/karpathy/nanochat/blob/92d63d4e8bb4df75c3b71618f31ddde2378b2bcd/nanochat/gpt.py) with six width-512 blocks, 2,048-wide feedforwards, eight query heads and eight KV heads, full causal attention, 128-token context and no vocabulary padding. All baselines share the custom CPU training loop. Upstream pretraining data, optimizer stack and instruction tuning are outside the comparison.
* Seeds 35, 58 and 81 initialize independent models. Each draws four uniform training windows per step with replacement at seed + 1,000. AdamW with default moment settings and 0.01 weight decay uses `0.0015 × min((j+1)/30, 1) × (0.55+0.45 cos(π j/720))` for zero-based step j. Clip global gradient norm to 1. Reuse the same first 240 dense steps in each arm and restart all AdamW states there. Skip the first 240 draws on replay. The next 480 batches are shared between the dense model and block floor in the same process. Their execution order alternates every step. Evaluate the final checkpoint, with no selection by validation or test scores.
* Replace query, key, value, attention output, feedforward expansion and feedforward contraction in every block. Collect activation regression paths on 16 training batches of four, then a separate probe of eight windows in the stream at seed + 4,000. Use four Fisher probes at seed + 5,000. Consider ranks 16 through 512 at increments of 16. The 36 dense matrices contain 18,874,368 weights. First optimize the earlier global allocation with a 9,437,184-coefficient ceiling for the factors and their intercepts. Let S denote its actual spend of 9,432,064 (seeds 35, 58) or 9,423,872 (seed 81), including 27,648 biases. Then optimize at exactly S, reserving at least `ceil(S/12)` coefficients per block. This is half an even share. Apply one-time gradient axes on twelve additional training batches of four at seed + 12,000. Check the axis change on four windows at seed + 15,000. Verify final checkpoint reloads on two windows at seed + 7,200. Relative logit checks are finite probes.
* As a follow-up control, reuse each prefix and the same 480 continuation batches with the global plan alone. Check those ranks against the earlier global allocator, and verify that the coefficient counts match the floor plans. Apply the same one-time coordinate discovery and training schedule. The first two blocks took 70.0–77.0% of the unconstrained budget versus 63.0–65.9% with the floor.
* Multiply–add counts include the two factor products replacing each of the 36 matrices, per token and without biases. Other operations, including attention, vocabulary projection, gradient clipping and optimizer state updates, remain separate. Timings use a single PyTorch 2.14.1 CPU thread per job on a shared Apple M1 Pro. Timed steps include forward, backward, clipping and AdamW. The added fitting measurements include activation regression, probing, rank allocation, compact assembly and basis discovery. Total estimates sum prefix, continuation and any fitting. They omit data preparation, evaluation, serialization and diagnostic checks. There is no isolated hardware throughput claim.

## Replay

The standard-library audit checks ranks, per-block and global coefficient sums, schedule lengths, matching prefix and training-window digests, loss arithmetic and aggregate results. Leave Python assertions enabled. `--verify-data` additionally verifies the local vocabulary and token streams, reproduces the sampled training windows and recounts scored bytes from the prepared tensors. The tests cover nonoverlapping target positions, terminal windows, train isolation and projection counting.

~~~sh
python3 -B -m examples.long_report --suffix
python3 -B -m unittest discover -s tests -p test_long.py -v
~~~

To regenerate, first follow the source setup for the research wheels and the pinned nanochat files. Only Parquet preparation requires pyarrow. The optional download flag fetches the three fixed files into `dist/long` and checks their hashes. Omit it if `train.parquet`, `validation.parquet` and `test.parquet` are already there. The scripts write local checkpoints and overwrite corresponding result records.

~~~sh
python3 -m pip install pyarrow==27.0.0 tokenizers==0.23.3
export PYTHONPATH=.:dist/upstream NANOCHAT_DTYPE=float32 TOKENIZERS_PARALLELISM=false
export VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
python3 -B -m examples.long_text --download
python3 -B -m examples.long_prefix
python3 -B -m examples.long_run
python3 -B -m examples.long_run --global-only
python3 -B -m examples.long_suffix
python3 -B -m examples.long_report --verify-data --suffix
~~~

The defaults run the same three seeds sequentially. The recorded jobs overlapped across seeds. Use `--seeds 35` on each training and report command for one trial. The tokenizer setup stays unchanged.
