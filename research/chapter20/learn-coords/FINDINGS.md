# Can a network learn better in different coordinates?

**A small change of basis inside each low-rank factor pair consistently improved our earlier equal-norm initialization when we switched early in training.** A rank-r projection has r internal directions. At a restart we observe how its two factors respond to twelve training batches, solve a small matrix problem, and rotate the internal directions. The network keeps its starting predictions to float32 precision. Subsequent updates follow a different path.

The strongest practical shortcut came from the search itself. Every one of the 24 trials selected the same *rule*, called `axes`. The resulting bases differ between layers, seeds and checkpoints. Each is learned from that model's gradients. In this experiment we could use the rule directly, skipping temporary training and its associated expense.

[Derivation and API](COORDINATES.md) · [Plain dense network](HOMOGENEOUS.md) · [Shared subspaces](INVARIANT.md) · [Training from scratch](SCRATCH.md) · [Reproduction](REPLAY.md) · [Raw measurements](results/)

## Matched learning results

Test perplexity per character, lower is better. The full model has 1,819,522 parameters. The half- and quarter-budget networks have 934,018 and 491,650, counting all unaffected parameters. Budget fractions apply to the 24 target matrices. The dense prefix and activation fitting for a given seed, cut and budget are shared. Equal-norm and learned models have identical rank allocations and different coordinates. Every row has 1,200 actual model updates. Search also does work on temporary copies, quantified below.

| Transfer step | Seeds | Model budget | Conventional dense | Earlier balancing | Learned axes | Wins vs balancing |
|---:|---|---|---:|---:|---:|---:|
| 900 | Six previous | Half | 6.3460 | 6.3581 | 6.3372 | 5/6 |
| 900 | Three new | Half | 6.2758 | 6.2965 | 6.2646 | 3/3 |
| 900 | Six previous | Quarter | 6.3460 | 6.4477 | 6.4338 | 5/6 |
| 300 | Six previous | Half | 6.3422 | 6.3255 | 6.2765 | 6/6 |
| 300 | Three new | Half | 6.2577 | 6.2662 | 6.2479 | 3/3 |

Pooling the nine paired step-300 runs gives **6.26694** test perplexity versus **6.30574** with earlier balancing and **6.31407** for conventional dense. The learned version beat the former in nine runs and the latter in eight. On seed 196, dense scored 6.31477 and learned 6.36916. Mean validation perplexities were 5.81189 learned, 5.84186 balanced and 5.84854 dense. The corresponding step-900 test means across nine were 6.31302, 6.33758 and 6.32258. The early transfer used a compact model for 900 of 1,200 updates. It still depended on dense training at the start.

The previous seeds were 35, 58, 81, 104, 127 and 150. We introduced 173, 196 and 219 for a follow-up after seeing the first results. The step-300 follow-up on these new seeds came after looking at their step-900 outcomes. These are repeated experiments on a **single corpus and split**. They give evidence about sensitivity to initialization and minibatches. They cannot establish generalization to other datasets or model scales.

[Earlier comparisons](results/previous.json) use pinned results from the previous research package. The width-192 dense reruns on 35, 58 and 81 recovered its mean test perplexity of 6.34071. Newly fitted students and matched continuations reproduced the original two step-900 balanced controls on those seeds. Before balancing, the earlier half-budget regression had reached only 6.5591. Its equal-norm version reached 6.3456. The learned coordinates reached 6.3320 on those same three seeds. The intervention with the larger effect remains the original balancing step. The additional gains are smaller.

### What the selector measures

The [experiment](examples/coordinates.py) generates an initial half- or quarter-budget student using [the previous activation regression and Fisher rank policy](examples/prepare.py). The rank allocator observes 256 training windows, then uses a separate batch of 32 with four reverse products. We keep all biases unchanged between coordinate candidates. The [search](wittlearn/coordinates.py) takes twelve additional batches of 16 windows and forms two rank-by-rank matrices per layer. It compares six transformations of the balanced student.

For each candidate the experiment runs ten temporary AdamW updates, batch eight, on identical windows and scores eight new training batches of 16. It uses constant trial learning rates 0.0005 at step 900 and 0.002 at step 300. It discards all trial updates. With the original six candidates this costs 60 disposable updates and 48 evaluation batches per decision. Evaluation and validation splits play no part in coordinate selection. Independent training streams sample with replacement and can overlap.

After the [regression demo](examples/demo.py) exposed a case where leaving the factors untouched was preferable, the library added the unchanged model as its default seventh candidate. We [audited](examples/unchanged.py) the additional option separately using matching batch hashes. All 24 choices were unchanged. The maximum logit difference across the recorded coordinate changes was 4.65 × 10⁻⁷ or less in relative norm on a fresh batch before restarting. A separate [replay](examples/report.py) checks the decisions, rank allocations and data streams. Full trajectories were reused only if the coordinate choices and all initial tensors agreed exactly.

### Identical sensitivity, different learning

The following six-seed results use the step-900 half-budget fit. Sensitivity is the mean regularized squared gradient norm relative to equal-norm balancing. Trial loss is cross entropy in nats on the training-only scoring fold. Final perplexities use independent continuations or an exactly identical reused trajectory. Only the first two numeric columns are known to the selector at decision time.

| Coordinates | Relative sensitivity | Trial loss | Valid PPL | Test PPL |
|---|---:|---:|---:|---:|
| Equal norms | 1.0000 | 1.73046 | 5.8790 | 6.3581 |
| Equal factor RMS | 0.8418 | 1.72910 | 5.8889 | 6.3681 |
| Diagonal gradient scales | 0.7483 | 1.72724 | 5.8812 | 6.3632 |
| Full gradient metric | 0.6410 | 1.72192 | 5.8680 | 6.3493 |
| Full metric + learned rotation | 0.6410 | 1.71851 | 5.8562 | **6.3372** |
| Random rotation after balancing | 1.0000 | 1.74910 | 5.9074 | 6.3797 |

The two full-metric representations have the same sensitivity by construction. The learned rotation improved final test perplexity relative to the symmetric metric on all six seeds. A random rotation of the previously balanced model preserved its sensitivity but usually hurt. This supports measuring the directions of the updates as well as their size. The random control had the lowest final test perplexity for seed 58, and the learned orientation had the lowest for the other five. The short trial is an imperfect predictor.

## Is search worth paying for?

On the three new seeds the earlier balanced method with 360 continuation updates beat the full search with only 300 retained updates. That observation motivated a further control, [applying the gradient rule directly](examples/extra.py). Its only additional training examples are the twelve calibration batches. Each row shares the same step-900 teacher, rank selection, model width, 934,018 trainable parameters and starting function. We stretched the decay schedule across each continuation length. This post-hoc comparison has no fresh seed block left.

| Half-budget method | Calibration gradient batches | Retained updates | Validation | Test |
|---|---:|---:|---:|---:|
| Previous balancing | 0 | 300 | 5.8936 | 6.2965 |
| Full search, plus temporary trials | 12 | 300 | 5.8691 | 6.2646 |
| Previous balancing, longer training | 0 | 360 | 5.8565 | 6.2542 |
| Direct learned axes | 12 | 348 | 5.8407 | **6.2286** |
| Direct learned axes | 12 | 360 | 5.8295 | 6.2226 |

With 360 full-size gradient batches apiece, the direct version reduced mean test perplexity by **0.41%** compared with longer balanced training. It won on all three seeds. The first twelve batches for the direct version collect factor gradients without updating any parameters. This equalizes batch counts, with different example streams and per-batch costs. At 360 actual training updates each, using identical training examples, the direct version also won on all three. Attribution to a universal learning advantage would require other data, models and optimizers.

A separate [timing check](results/cost.json) on the original three seeds measured 0.435 s for the direct rule, 2.316 s for six-way search and 2.618 s for the seven-way default. Times include copying and calibration but exclude fitting the initial projection, supplied batch generation and subsequent training. This is **6.0× less setup time** for the direct rule than the default. The search provides a safeguard when working outside the family we tested.

## Does this work in a conventional dense Transformer?

[The dense study](HOMOGENEOUS.md) exploits the squared ReLU activation. Multiplying a hidden unit's incoming weights by a positive t and dividing its outgoing weights by t² preserves its function. We chose a scale per unit by estimating how a normalized step on one training batch affects a different batch. On the original six seeds, mean test perplexity went from 6.34596 to **6.34030**. Randomly permuting the same scales within each layer gave 6.34582. Predictions at conversion differed by at most 2.57 × 10⁻⁷ in relative norm. The 0.089% gain is small. A rule minimizing squared gradient norm alone usually hurt. A promising first update was insufficient evidence of a useful training trajectory.

## Can several attention matrices share coordinates?

[The subspace study](INVARIANT.md) recovered a planted common reducing basis and compared it with the earlier nested library. For the twelve actual Q, K and V projections the same restriction produced **72.54%** relative weight error. At a third of QKV state, test perplexity immediately after conversion rose from 6.6064 to 8.4392. This is a useful rejection case for the strict fitter.

Sharing only the **input projection within each layer** gave 6.6287 at the same budget. The output for each of Q, K and V can have its own direction. On held-out activations this dropped relative error from 9.18% for independent calibrated low-rank maps to 5.15%. After 300 training updates the gap was much smaller. The shared version scored 6.3568 versus 6.3575 for independent calibration, 6.3598 for the previous allocator and 6.3407 for dense. Total parameters fell 16.2%. The 1.9× speed gain in the isolated bank at batch 16 requires a packed call. The upstream GPT experiment still invokes each map separately.

## Can we start directly in compressed coordinates?

[The initialization study](SCRATCH.md) constructs the 24 factorized layers without ever allocating their dense weights. It chooses ranks from dimensions and the parameter budget alone. Identical shared parameters and initially zero residual outputs give the same initial logits as the width-192 dense model, even though the subsequent models differ. The factors carry additional biases, unlike the original dense maps. The comparison includes an orthogonal version and a Gaussian version with matched expected factor scales.

| Initial representation | Parameters | Original three test | Three new test | All six valid | All six test |
|---|---:|---:|---:|---:|---:|
| Conventional dense | 1,819,522 | 6.3407 | 6.2758 | 5.8530 | 6.3083 |
| Half, orthogonal | 934,018 | 6.3323 | 6.3551 | 5.9463 | 6.3437 |
| Half, Gaussian | 934,018 | 6.2375 | 6.2891 | 5.8933 | 6.2633 |
| Quarter, orthogonal | 491,650 | 6.3363 | 6.3981 | 5.9932 | 6.3672 |

The table uses 35, 58, 81 and 173, 196, 219. Changing from orthogonal to Gaussian factors improved mean half-budget performance on both seed blocks. The Gaussian model's apparent advantage over dense on the first three did not repeat. The quarter-budget model had a **0.93% higher mean test perplexity** over all six and a **1.95% gap on the new seeds**. It saved 73.0% of parameters, gradients and Adam state throughout training. Total process memory changed little.

Smaller conventional models provide another comparison. On the first three seeds, dense width 96 used 467,458 parameters and scored 6.6288. The slightly larger quarter-budget factorization retained width 192 and scored 6.3363. Dense width 136 used 923,298 parameters and scored 6.4136. The half-budget models had 934,018. Narrowing the entire model also narrows its residual stream, an important difference from reducing projection rank. The narrow dense model was faster at the smaller budget.

## Runtime

We [retimed the checkpoints together](results/extended.json) on one Apple M1 Pro CPU thread after the separate training jobs ended. Times in milliseconds are for batch 16 and 63 input positions. Training includes forward, backward, clipping and AdamW. The two warmups and 36 timed measurements per variant rotate execution order. Values are medians across seed medians for 35, 58 and 81. They can differ from the earlier, concurrent [initialization timings](SCRATCH.md). These are step timings, excluding rank fitting, calibration, model construction and validation.

| Model | CPU forward | CPU training step |
|---|---:|---:|
| Dense width 192 | 11.10 | 37.07 |
| Previous balanced half | 10.95 | 36.21 |
| Learned half, early transfer | 10.96 | 36.28 |
| Previous balanced quarter | 10.08 | 32.99 |
| Learned quarter, late transfer | 10.11 | 32.89 |
| Direct half | 11.02 | 36.44 |
| Direct quarter | 10.18 | 33.25 |
| Dense width 136 | 9.53 | 31.20 |
| Dense width 96 | 7.27 | 23.45 |

Changing the coordinates retains the same model shape and adds no forward kernels. The half-budget student lowered steady training-step time by only 2.1% relative to full dense. This small change can be offset by setup or timing noise. The direct quarter model took 10.3% less per step. It still took 41.8% more time per step than dense width 96. The model with the best quality at a given parameter count need not be fastest.

For [GPU inference](examples/inference.py) we reused the previous library's full-prompt Metal engine for both dense and compact models. Times in milliseconds cover batches of 64 prompts, each of length 63. We took 13 synchronized measurements after three warmups and report medians of three seed medians. Ordinary MPS and optimized prefill each used the identical checkpoint as the CPU reference.

| Model | CPU | PyTorch MPS | Optimized Metal |
|---|---:|---:|---:|
| Dense | 43.88 | 21.39 | 9.96 |
| Learned half, early transfer | 45.15 | 20.42 | 10.81 |
| Learned quarter, late transfer | 41.41 | 21.39 | 8.75 |
| Direct half, Gaussian | 44.98 | 21.82 | 10.23 |
| Direct quarter | 41.87 | 20.28 | 9.25 |

The half-budget learned model was slower on this optimized path. The learned quarter model took 12.2% less time than optimized dense, with worse language modeling quality. One CPU thread won the batch-one median for all five families. All 15 checkpoints agreed with CPU top predictions for all tested batches (1, 16 and 64). Maximum absolute optimized-logit discrepancy was under 1.51 × 10⁻⁵.

The experiments use a four-block, 192-wide decoder from the [upstream nanochat implementation](https://github.com/karpathy/nanochat/blob/92d63d4e8bb4df75c3b71618f31ddde2378b2bcd/nanochat/gpt.py), trained from initialization on Tiny Shakespeare characters. We use CPU float32 AdamW and the same prefix and next-character prediction setup as the previous study. The tests cover a small language model on this machine. They leave released chat checkpoints, instruction following, other optimizers, multi-GPU scaling and cached token generation open. All differences are empirical. See the [protocol and replay commands](REPLAY.md).
