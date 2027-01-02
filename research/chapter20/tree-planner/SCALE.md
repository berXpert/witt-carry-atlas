# Larger nanochat and compression during training

**Rebalancing two factors preserved the model's predictions at the moment of transfer and materially changed what it learned next.** At the half projection budget, the paired final test perplexity improved from 6.5591 to 6.3456. The dense model scored 6.3407. The smaller model used 48.7% fewer trainable scalars in the whole network. These are means from three small character-model runs. A [fresh-seed check](#does-the-improvement-hold-up-on-fresh-seeds) compressed at step 300 and found a 0.018% mean gap against matched dense training.

This study uses [the upstream GPT implementation](https://github.com/karpathy/nanochat/blob/92d63d4e8bb4df75c3b71618f31ddde2378b2bcd/nanochat/gpt.py) from the earlier pilot. We doubled depth and width, from two blocks of width 96 to four of width 192. The dense model grew from 239,982 parameters to 1,819,522. Its 24 target maps are Q, K, V, attention output, MLP expansion and MLP reduction in each block. The run covers a small decoder-only character model with standard PyTorch AdamW and training from scratch on one CPU thread per run. It does not test a released chat checkpoint, instruction following, the upstream training stack, Muon, BPE, distributed training, mixed precision or cache serving.

## API

[Training utilities](wittplan/training.py) · [Seven tests](tests/test_training.py) · [Intervention experiment](examples/scale.py) · [Matched CPU measurements](examples/scale_cpu.py) · [All saved records](results/)

~~~python
import torch
from torch import nn
from wittplan.training import fit_projections, rebalance_projections_

torch.manual_seed(35)
teacher = nn.Sequential(nn.Linear(32,64),nn.GELU(),nn.Linear(64,16)).eval()
calibration = [torch.randn(64,32) for _ in range(4)]
student, info = fit_projections(
    teacher, ["0","2"], calibration, torch.randn(32,32),
    budget=1600, method="fisher", rank_step=4, probes=4,
)
rebalance_projections_(student)
opt = torch.optim.AdamW(student.parameters(), lr=.001)
student.train()
print(info.ranks)
~~~

Supply a deterministic CPU float32 teacher in evaluation mode. Each named affine layer should be visited once in each forward. The `select` callback can restrict which logits the model should preserve. The budget counts trainable scalars for all **replaced** maps together, including new biases. Captured input/output moments feed the earlier activation-based regressions. The function does not use labels or inspect the original projection weight values to fit replacements. It copies the untouched model with the new projection modules substituted. This requires access to the model internals and enough memory for both networks, second moments and search scratch. It returns a distinct student and retains no optimizer state. Construct a new optimizer after any rebalancing.

## Choosing ranks

Every layer has a regression path whose first r components form a rank-r approximation. We evaluate ranks 8 through 192 in steps of 8 and use the same discrete allocation optimizer for each scoring rule. Each candidate order is fixed by the prior regression algorithm. The scoring rules change how much budget a layer receives. They do not rotate those directions.

* **Energy** uses the regularized reconstruction objective of each layer separately. No extra teacher passes.
* **KL** measures how much changing one projection affects the teacher's next-character probabilities on training-only probes. One reference plus 24 × 24 candidate evaluations costs 577 full forwards.
* **Fisher** estimates local sensitivity with a common set of reverse products. One additional forward and four reverse products score all 576 choices. We sample from the teacher distribution, using no ground-truth token labels.

For each logit position sample a class from probabilities p. Its score vector is the corresponding one-hot vector minus p. It has mean zero and covariance diag(p) − ppᵀ, the logit Hessian of KL at the teacher prediction. Backpropagate these scores together through the teacher, obtaining a gradient g at each target output. For residual e between an observed projection output and its replacement, the local quadratic proxy averages ½(gᵀe)² over draws. We sum squared contributions per projection-input row, ignoring cross terms between locations. This is a heuristic for causal attention, since perturbing one row can affect several output positions. We also ignore interactions between replaced layers and higher-order effects. The [tests](tests/test_training.py) check the sampled proxy directly against explicit residuals for a linear softmax model.

For a rank-r fit the residual uses the original output minus its mean, less the first r rank-one terms evaluated at the centered input. Its dot product with g is a scalar minus the cumulative sum of the products of input coefficients and projected gradients. This lets one reverse pass score every prefix without a separate model evaluation at each rank.

## Equalizing factors

For one rank component u vᵀ, let s be the square root of ‖u‖ / ‖v‖. Replace u by u/s and v by sv. This makes both Euclidean norms equal and preserves the component in exact arithmetic. Zero components are left alone. The intervention keeps the same biases, ranks and number of parameters. We use the existing fitted path and start a new optimizer at the conversion boundary. Applying it to a trained model without transporting existing optimizer state may change subsequent optimization unintentionally.

This control was motivated by seeing large imbalances after our first runs. The earlier covariance-whitened factorization can produce very different scales on the two sides. Although rescaling leaves the function unchanged, it changes the effect on that function of a fixed absolute AdamW update. We compare paired continuations with identical ranks, scheduled learning rates and minibatches.

## Training and measurement

The previous two-block study's [recorded controls](results/scale-history.json) used the same nanochat revision and data. The added GPT uses width 192, four attention heads, four KV heads, four blocks, an MLP width of 768, all-long causal attention, vocabulary 65 and context length 64. Each batch has 16 windows. We feed a 32-character prefix followed by 31 continuation characters and score the last 32 predictions. Each evaluation split has 55,712 targets. The training stream contains 614,400 targets over 1,200 updates.

Seeds 35, 58 and 81 initialize models. Following the previous study, the first 900 steps use AdamW with LR scale .003, weight decay .01, a 40-step linear warmup multiplied by cosine decay to 10% of scale, gradient clipping at one and sampler seed + 1,000. The final 300 steps reset AdamW with LR scale .001 and sampler seed + 8,000. The prefix is shared before branching. Each conversion fits on 256 training windows, then optionally chooses ranks on a separate training batch of 32, drawn with seed + 4,000. Fisher probe seeds use seed + 5,000. We check the function-preserving transformation on 16 further training windows using seed + 7,200. No test or validation examples participate in fitting, rank allocation or training updates.

At cuts 300 or 600, both arms reset AdamW at the cut as well as at 900. We continue the original 900-step LR schedule, skipping the identical first 300 or 600 batches. The [replay check](examples/scale_report.py) verifies matching window hashes across the branches and the same ranks in all balanced and unbalanced pairs. The [runner](examples/scale.py) reloads every final checkpoint and verifies exact logits. For comparison, the equal-update paired controls include three shared prefixes and 48 continuations in the exploratory sweep, plus three prefixes and nine continuations in the fresh-seed check. Equal update counts exclude acquisition and selection overhead.

Training used the available CPU with one thread per job and up to three concurrent seeds. Use only [separately timed](examples/scale_cpu.py) inference comparisons. Each seed's nine final checkpoints run on the same 63 positions with two warmups and nine rotating measurements, once in each order position at each batch size. The table shows the median of seed medians. Validation and test figures are arithmetic means of per-seed character perplexities. These exploratory comparisons are small, use one corpus and have no statistical parity guarantee.

## Scaled results

All rows below use the same dense prefix of 900 updates and a further 300 updates. The percentage is the allowed fraction of the 24 original projection weights. **Total parameters** include all unaffected components as well as the selected factors and biases. Immediate PPL scores the model before those last 300 updates. Lower is better.

| Allocation | Budget | Total parameters | Immediate test PPL | Final valid | Final test | CPU batch 1 | CPU batch 16 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Dense | 100% | 1,819,522 | 6.6064 | 5.8315 | 6.3407 | 1.453 | 11.012 |
| KL | 50% | 934,018 | 6.6115 | 6.2048 | 6.5574 | 1.464 | 10.845 |
| Energy | 50% | 934,018 | 6.6140 | 6.1758 | 6.5658 | 1.450 | 10.861 |
| Fisher | 50% | 934,018 | 6.6112 | 6.1964 | 6.5591 | 1.442 | 10.948 |
| Fisher | 25% | 491,650 | 6.7159 | 6.2482 | 6.5982 | 1.340 | 10.177 |
| Fisher | 12.5% | 270,466 | 8.0211 | 6.4375 | 6.6963 | 1.290 | 10.025 |
| Energy balanced | 50% | 934,018 | 6.6140 | 5.8572 | 6.3473 | — | — |
| Fisher balanced | 50% | 934,018 | 6.6112 | 5.8571 | **6.3456** | 1.449 | 10.981 |
| Fisher balanced | 25% | 491,650 | 6.7159 | 5.9641 | **6.4485** | 1.334 | 10.157 |
| Fisher balanced | 12.5% | 270,466 | 8.0211 | 6.3331 | **6.6351** | 1.292 | 10.050 |

CPU columns show milliseconds per forward. At half budget, repeated one-thread timings gave median rank search times of 12.873 s for KL, 0.414 s for Fisher and 0.0096 s for energy. Fisher was 31× faster than KL at choosing ranks, with an additional 1.26 s to collect and fit the projection paths. Path fitting for KL and energy took 1.24 s and 1.23 s respectively. At batch 16 the balanced half-budget model barely changed forward time. The quarter and eighth budgets reduced it by 7.8% and 8.7%.

At 50%, the Fisher-scored student and the KL student have similar mean perplexities before any rebalancing. Activation energy alone is nearly as effective here. The method that changes optimizer geometry has the larger effect. The new Fisher score gave access to sensitive projections without an exhaustive pass over candidates. In a follow-up, balancing the inexpensive energy fit gave 6.3473 versus 6.3456 for balanced Fisher at half budget. This tiny difference offers little evidence that the more expensive sensitivity search is needed on this task. We did not retime the additional energy control in the CPU rotation.

Across the nine step-900 balanced Fisher runs at the three projection budgets, the original ratios of up-factor to down-factor Frobenius norms over 216 projections ranged from 80.7 to 797.1 with median 237.2. The largest relative logit change on the separate reparameterization check was 4.31e−7. All paired allocations had identical ranks. Balancing improved test perplexity for eight of nine paired continuations. It fell slightly behind at the smallest budget for seed 35. For the half-budget pair, test PPL was 6.3301 / 6.2978 / 6.4089, compared with 6.3338 / 6.2949 / 6.3934 for dense. The mean gap of +0.077% is smaller than the observed seed variation.

At the quarter budget, the balanced network retained 491,650 trainable parameters, 73.0% fewer than dense. Its mean test PPL was 1.70% higher. At the eighth budget, 270,466 parameters saved 85.1% and the corresponding PPL difference was +4.64%. Runtime and storage are distinct. Dense training and calibration occur first, and the factorized forward performs two matrix multiplications per projection. Neither storage reduction nor timing here predicts production inference throughput.

### When to intervene

| Conversion step | Compact updates | Paired dense valid | Dense test | Fisher valid | Fisher test |
|---:|---:|---:|---:|---:|---:|
| 300 | 900 | 5.8217 | 6.3614 | 6.3762 | 6.7253 |
| 600 | 600 | 5.8500 | 6.3628 | **6.1270** | **6.4885** |
| 900 | 300 | 5.8315 | 6.3407 | 6.1964 | 6.5591 |

The 600-update transfer performed best in this first sweep of **unbalanced** half-budget factors. The extra optimizer reset at earlier cuts is controlled by paired dense runs. Its effect within the compact arms is not separately identified.

### Does the improvement hold up on fresh seeds?

We repeated the balanced half-budget Fisher transfer at the earlier cuts on the original three seeds. All rows use matching training windows, schedule and optimizer resets between the dense and compressed arms. Later transfers use more dense training. All arms have 1,200 updates.

| Transfer step | Dense valid | Balanced valid | Dense test | Balanced test | Unbalanced test |
|---:|---:|---:|---:|---:|---:|
| 300 | 5.8217 | 5.8148 | 6.3614 | 6.3268 | 6.7253 |
| 600 | 5.8500 | 5.8699 | 6.3628 | 6.3752 | 6.4885 |
| 900 | 5.8315 | 5.8571 | 6.3407 | 6.3456 | 6.5591 |

At 300 the student had lower test perplexity on each exploratory seed. To check this observation we fixed this schedule and ran the following **three additional initializations**. We reused the same corpus, architecture and splits, so this checks seed sensitivity only. The [pairing replay](examples/confirm.py) verifies the data streams, parameter counts, intervention type and step counts. The dense column with a reset at 300 is the matched comparison. All runs also restart at step 900.

| Seed | Standard dense | Dense with reset at 300 | Balanced transfer at 300 | Transfer − matched dense |
|---|---:|---:|---:|---:|
| 104 | 6.47315 | 6.41924 | 6.45937 | +0.04012 |
| 127 | 6.28681 | 6.27833 | 6.24457 | −0.03376 |
| 150 | 6.29368 | 6.27182 | 6.26877 | −0.00304 |
| Fresh mean | 6.35121 | **6.32313** | **6.32424** | +0.00111 |

The apparent 0.54% improvement on seeds 35, 58 and 81 did not replicate. On the fresh seeds the smaller model's mean test perplexity was **0.018% higher** than matched dense. It used 934,018 parameters for the last 900 updates, down from 1,819,522. Mean validation perplexities were 5.85853 and 5.86962 respectively for compact and matched dense. With only three additional seeds and mixed signs, the evidence supports a promising compression experiment. It cannot establish statistical equivalence or superiority. These measurements address model size and quality. There is no demonstrated end-to-end training speedup or peak training memory reduction. The separate inference and Metal tables use the step-900 conversions.

### Historical scale comparison

The old two-block width-96 model reached 6.7657 test PPL at 239,982 parameters and 3.816 ms per batch of 16. Its fitted version scored 6.8789 at 129,198 parameters and 4.011 ms. The expanded dense model scores 6.3407 with 7.58 times the parameters. The new 270,466-parameter student scores 6.6351 with about 13% more parameters than the old dense model. It comes from training a substantially larger network. These smaller-model times are historical, while the larger-model CPU timings were repeated in this study.


## Replay

Start in the package directory with the versioned wheels installed. The upstream source and corpus are local dependencies. The four included student checkpoints only need the upstream code at that revision, PyTorch, NumPy and the research wheels. Set `PYTHONPATH` to include the parent of the upstream `nanochat` package. In our worktree it is `dist/upstream`. The upstream sources and corpus are outside version control. Training uses `dist/shakespeare.txt`, the same Tiny Shakespeare with SHA-256 `86c4e6aa9db7c042ec79f339dcb96d42b0075e16b8fc2e86bf0ca57e2dc565ed`. The launch commands below run sequentially. The full replay overwrites local checkpoints and JSON records.

~~~sh
export PYTHONPATH=.:dist/upstream NANOCHAT_DTYPE=float32 VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1
python3 -B -m unittest discover -s tests -p test_training.py -v
python3 -B -m examples.scale_prefix
python3 -B -m examples.scale
python3 -B -m examples.scale_cpu
python3 -B -m examples.scale_report
python3 -B -m examples.scale_prefix --seeds 104 127 150
python3 -B -m examples.scale --seeds 104 127 150 --modes dense-300 balanced-300 dense
python3 -B -m examples.confirm
python3 -B -m examples.scale_demo --prompt "What is thy name?"
~~~

For the step-300 student pass `--path dist/scale-balanced-300-35.pt` to the demo. The other alternatives are `dist/scale-balancedquarter-35.pt` and `dist/scale-balancedeighth-35.pt`. The default is the half-budget step-900 student. Only the standard library is needed for `examples.scale_report` with the included measurements. Its optional `--history` flag refreshes the historical controls from the previous sibling checkout. Experiment base `7c91cbed57000bd261484ec819092edbd95a63ec`. The earlier nanochat pilot is from `4dca5e0d774edda3c67befdcecc6d464b5afe0c9`. Python 3.12.13, NumPy 2.5.4 and PyTorch 2.14.1 on Apple silicon.
