# How much capacity does each Transformer block need?

**Reserving half of an even share per block recovered the previous compact model’s average deficit against dense nanochat.** The compact model used 7.27 million parameters. Its mean test perplexity fell from 104.880 to 100.241. The dense reference used 12.58 million and averaged 100.545. The small difference from dense split evenly across six seeds, with three wins each. These measurements support approximate parity in this short experiment. They do not establish that the smaller model learns better than dense nanochat.

## Matched Tiny Shakespeare continuations

Each compact run uses the same total number of coefficients as its previous paired compact model, about 42.2% fewer than dense. A 50% floor means every block receives at least half of one sixth of the replacement budget. The remaining coefficients can flow to any block. The first two blocks received 66.2–66.4% of that budget, down from 72.5–79.8%. Coordinates are fitted once before resuming training for all the new allocations.

| Model | Validation PPL | Test PPL | Test bits per byte |
|---|---:|---:|---:|
| Conventional dense | 97.995 | 100.545 | 2.97016 |
| Previous global ranks, one-time axes | 101.224 | 104.880 | 2.99642 |
| Previous global ranks, moving pairs | 101.132 | 105.139 | 2.99799 |
| Previous global ranks, full drift | 106.066 | 110.526 | 3.02942 |
| 50% block floor | 97.353 | 100.241 | 2.96837 |
| 90% block floor | 101.141 | 104.100 | 2.99185 |
| 50% with projection minima | 98.645 | 101.710 | 2.97744 |

| Seed | Dense | Previous one-time axes | 50% block floor | 90% block floor | 50% with projection minima |
|---|---:|---:|---:|---:|---:|
| 35 | 107.449 | 116.098 | 102.604 | 115.428 | 108.081 |
| 58 | 94.847 | 97.536 | 97.599 | 98.325 | 95.763 |
| 81 | 104.193 | 108.592 | 106.901 | 110.119 | 107.907 |
| 104 | 98.428 | 110.490 | 99.119 | 97.156 | 100.764 |
| 127 | 96.494 | 96.328 | 95.057 | 99.214 | 96.095 |
| 150 | 101.856 | 100.237 | 100.164 | 104.356 | 101.652 |

The 50% block floor gave lower test perplexity than the prior one-time axes on **five of six seeds**. The paired mean difference was −4.640 with a sample standard deviation of 6.111. Most of the gain came from seeds 35 and 104. Against dense the paired difference was only −0.304 with a sample standard deviation of 2.941. The baseline uses the same 120-step dense prefix, followed by a 240-step continuation. The 42.2% size reduction applies to the compact continuation and the final model. It cannot be interpreted as savings across all training steps. Fitting has its own cost.

## Why the starting loss missed the effect

The previous global solution had the smallest estimated loss on each calibration set. Adding the 50% floor increased the median ratio of the new to the original Fisher penalty to **3.24**. Both penalties were tiny. The measured mean test perplexities immediately after the fit were 208.579 for the prior global choice and 208.582 with the floor. These models started almost indistinguishably on the aggregate score, but their later perplexities separated. A rank choice constrains future updates as well as current approximation error. The experiment varies the rank map and refits its coordinates, so it does not isolate the contribution of any one projection.

**Near-equal budgets were less useful.** At 90% the first two blocks retained 39.9–40.0% of the projection coefficients. The initial test score rose to 208.690. The final mean of 104.100 improved slightly on the prior global allocator, but only two seeds improved and only one beat dense. The moderate floor beat the 90% floor in five seeds. This leaves a wide range of possible constraints unexplored.

**Adding separate projection minima was less effective.** Reserving rank 48 on all attention projections and 64 on all MLP projections alongside the 50% block floor beat the old one-time axes on five seeds. It beat the 50% block floor alone only on seed 58. The block policy can spend the same amount on different projections within a block. In these runs that flexibility was useful.

The median common activation fit and Fisher estimate took 8.11 seconds. The two-level solve including model construction took another 0.097 seconds at the 50% floor, followed by 3.14 seconds for one-time coordinate discovery. These measurements describe extra work at the shared optimization boundary. They are neither pure solver timings nor end-to-end speedups.

## What the allocator does

[Implementation](wittpath/budget.py) · [Model experiment](examples/budget.py) · [Result replay](examples/budget_report.py) · [Exhaustive tests](tests/test_budget.py)

Each candidate consists of a rank and a finite estimated loss. A projection with input width i, output width o and rank r consumes `r × (i + o) + o` coefficients. The final o includes the learned intercept. The plan first filters out forbidden ranks. For each block it finds the lowest sum of losses at **each attainable exact coefficient count**. It discards counts below that block’s floor. A second dynamic program combines those tables under the global budget. Backtracking chooses each layer’s rank. A ceiling uses the cheapest spend in a loss tie. Exact mode requires all coefficients to be assigned. Some floors can be impossible on a discrete grid.

The two stages are exact for this additive objective up to rounding. Holding the spend of a block fixed leaves the choices in other blocks unchanged. Replacing its choices with the best ones at that spend therefore cannot raise the objective. The routing between blocks optimizes over all remaining feasible combinations. The objective itself is a local approximation. It ignores interactions between projections and later optimizer steps.

`allocate_blocks` also accepts losses from other sources. A tiny example makes the effect of the minimum explicit.

~~~python
from wittpath.budget import allocate_blocks

scores = {"q": {1: 10, 2: 1, 3: 0}, "k": {1: 1, 2: .5, 3: 0}}
cost = {"q": 3, "k": 3}
groups = {"q": "early", "k": "late"}
free = allocate_blocks(scores, cost, groups, 12)
held = allocate_blocks(scores, cost, groups, 12, minimum={"late": 6}, exact=True)
assert free.ranks == {"q": 3, "k": 1}
assert held.ranks == {"q": 2, "k": 2}
~~~

For a model, `fit_blocks` collects regression paths and one set of Fisher penalties. `profile.plan` then reuses the observations for different constraints. `profile.compact(plan)` returns an independent model. The calibration helper expects one unsliced call per selected projection on each forward, disjoint module names, a deterministic eval-mode CPU float32 model, and a final categorical axis. It uses the private `_fisher` helper from the pinned `wittplan` 0.1.0. Keep the source model unchanged while the profile is in use. A fresh optimizer is required for the returned student.

~~~text
profile = fit_blocks(model.eval(), layer_to_block, training_inputs, probe,
                     select=lambda logits: logits[:, -64:], rank_step=16)
plan = profile.plan(budget, minimum=block_floors, minimum_rank=rank_floors)
student = profile.compact(plan)
~~~

The tables use sparse integer counts. Storage and work depend on the number of reachable sums, which can grow large for fine rank grids with unrelated widths. Each combination has worst-case work proportional to the product of the two table sizes. The CPU implementation targets offline allocation at a training boundary.

## Protocol

* Start from the earlier step-120 dense checkpoints at commit `821aee3ea96ce530dffd0fd2e5145eafc2f7f3ea` on `codex/vela-moving-basis`. The current worktree base is `7c91cbed57000bd261484ec819092edbd95a63ec`. These numerical tests use [upstream nanochat GPT](https://github.com/karpathy/nanochat/blob/92d63d4e8bb4df75c3b71618f31ddde2378b2bcd/nanochat/gpt.py) with a CPU training loop. They do not reproduce the full pretraining or chat pipeline.
* The dense model has 12,583,166 coefficients, six blocks of width 384, six attention heads, a 1,536-wide MLP and context 128. The 36 selected maps cover Q, K, V, attention output and both MLP projections. Their combined dense size is 10,616,832 coefficients. Replacement ceiling 5,308,416. We exactly match each seed’s earlier actual spend, either 5,298,432 or 5,304,576 including 20,736 biases. This gives 7,264,766 or 7,270,910 total model parameters. The original ceiling leaves unused space on the discrete grid.
* Rebuild the 1,024-entry byte-level BPE using only the training 90% of Tiny Shakespeare. Hold out the next 5% for validation and the last 5% for testing. Each batch has four 128-token windows, with 127 input tokens and the last 64 next tokens scored. Validation scores 24,448 tokens over 55,647 bytes. Test scores 24,832 over 55,600. Report arithmetic means of per-seed perplexities and bits per scored byte using the final checkpoint. A fixed corpus and reused seeds limit the conclusions.
* Seeds 35, 58, 81, 104, 127 and 150. Fit projection responses on 16 training batches and measure Fisher penalties with eight more training windows drawn from seed + 4,000. Use four categorical reverse products at seed + 5,000. Each projection permits ranks 16 to 384 in steps of 16. The global plan is recomputed using both the previous optimizer and the new two-stage solver without floors. Both must reproduce all 36 prior ranks for each seed before proceeding.
* For the two scheduled treatments let S be the previous actual projection spend. The block floor is `ceil(S × percentage / 600)` coefficients, with percentages 50 and 90. Each block may receive more than its lower bound. The projection follow-up keeps 50 and imposes an additional rank minimum per map. Reserve 25% of that map’s original dense coefficient count for its factors, rounding ranks down to multiples of 16. This gives rank 48 in attention and 64 in the MLP. The follow-up was added after seeing early block results. Its calibration is refitted from the dense start and compared against the first profile, including every rank penalty.
* Apply the previous one-time gradient basis to each allocation, using twelve training batches at seed + 12,000. Check logit displacement on training windows from +15,000. Rank changes can alter predictions. The coordinate change alone must preserve the compact model’s predictions to relative norm below 10⁻⁵. Start fresh AdamW at step 120, same as the previous dense and fixed arms. Replay the training stream at seed + 1,000, skip the first 120 draws and train another 240 updates. For zero-based step j the learning rate is `0.0015 × min((j+1)/30, 1) × (0.55+0.45 cos(πj/360))`. Clip gradient norm at 1 and use weight decay 0.01. All models receive 92,160 scored training targets along their trajectory. Fitting and coordinate estimation add computation.
* The runner checks original checkpoint hashes, tokenizer and corpus digests, continuation window hashes, exact coefficient counts and bitwise checkpoint reload logits on a training batch. The [historical extract](results/budget-controls.json) supplies original scores. The separate [layer penalty tables for seed 35](results/budget-profile-35.json) illustrate what the solver sees. All continuation jobs use a single PyTorch CPU thread per process on an Apple M1 Pro. Independent experiments shared the machine. The job durations in individual records are unsuitable for speed comparisons.

## Reproduction

In the initialized benchmark directory, replay the archived scores with standard Python. Use the optional resolver with the installed library to rerun all discrete optimizations. The unit tests also compare the solver with exhaustive search on small interleaved blocks, varying costs, biases, exact budgets and infeasible constraints.

~~~sh
python3 -B -m examples.budget_report
python3 -B -m examples.budget_report --resolve
python3 -B -m unittest discover -s tests -p test_budget.py -v
~~~

For new training runs, prepare the six previous `dist/large-prefix-{seed}.pt` files, `dist/shakespeare.txt` and the pinned upstream source. The optional archive command reads the earlier `moving-basis/results` directory. It is unnecessary with the included controls. The benchmark writes checkpoints under `dist/` and replaces its matching records under `results/`. The archived digests assume the original serialized checkpoints.

~~~sh
export PYTHONPATH=.:dist/upstream NANOCHAT_DTYPE=float32 TOKENIZERS_PARALLELISM=false
export VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1
python3 -B -m examples.budget_report --archive ../../../../witt-vela-moving-basis/research/chapter20/moving-basis/results
python3 -B -m examples.budget
python3 -B -m examples.budget --projection --floors 50
python3 -B -m examples.budget_report --resolve
~~~
