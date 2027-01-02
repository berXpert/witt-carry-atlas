# Chapter 21 · What can a computation forget?

**[Which coordinates survive a second operation?](../chapter20/tree/forced-futures/address.md)** Chapter 20 computes a modular product by residue classes and checks a 24-dimensional quotient by finite-field elimination. Its operation counts apply to the structured kernel. Training experiments have separate baselines.

[Chapter 20](../chapter20/README.md) · [Proofs and examples](THEOREMS.md) · [Library guide](LIBRARY.md) · [Checks and reviews](CHECKS.md) · [Roadmap](ROADMAP.md)

**35 and 58 look alike until we change the question.** At four ternary digits the two numbers have the same scaling future through ten further digits. In the ordinary product experiment, the partner 17 and the appended digit 1 separate them. Switch now to multiplication *modulo 81*. Each passes with 40 partners, but they share only 20. In the same table 35 and 8 share 24. If I store just the number of successes, I cannot recover how often two factors succeed together.

This chapter asks which distinctions a calculation can safely discard. There are three ways to try the idea.

1. **Compute a product.** Keep the joint counts needed by the next multiplication. [Query an entry of a product with $2^{128}$ rows](LIBRARY.md) without enumerating them.
2. **Learn a representation.** Find a basis or a hierarchy from examples, then ask a new question in it. Test a fresh matrix, a fresh vector or a different product order.
3. **Continue training.** Two models can agree on every current prediction and disagree on the next update. [Two opposite gradients](THEOREMS.md#c213--two-opposite-gradients-recover-both-adamw-moments) expose precisely what the two moments of AdamW remember under an unrestricted gradient interface.

These applications grow out of Chapter 20's choice of questions. Arithmetic alone gives no reason for a neural network to have ternary structure.

## From one score to a matrix

Let $M[a,b]$ indicate a successful modular pairing with digit 1. Then $(MM^T)[a,c]$ is the overlap above. The literal [encoding of entries](../chapter20/transforms/README.md) still needed eight scalar compositions for a two-by-two product. Moving the representation to the addresses let the same study fill 6,561 overlap positions from 85 dot products. The [joint-count rule](THEOREMS.md) explains which middle-index information can survive a product even when its two factors use different keys.

The next step is to discover a common basis. In the [width-four study](../chapter20/common-basis/UNIT.md), two noncommuting inputs exposed nine scalar blocks and 36 planes. The two matrices, together with the unit order, predicted the other 52 unit multipliers with maximum relative Frobenius error $4.41\times10^{-14}$. Projecting multiplier 3 into the same blocks gave error 0.5305. Multiplication by 3 merges addresses. This failure tells us where to stop using the learned representation.

## A million outputs, with a check on the storage claim

In the [rank-one tree](../chapter20/rank-tree/FINDINGS.md), $n=2^{20}$, each diagonal leaf is $8\times8$ and each sibling pair has an independent rank-one map in each direction. Leaves cost $8n$ scalars. For two siblings of size $r$, the two outer products cost $4r$, hence $2n$ per level. With 17 levels the total is

$$
n(8+2\cdot17)=44{,}040{,}192\text{ coefficients}.
$$

At four bytes per coefficient this is **168 MiB versus 4 TiB**, a factor of **24,966.1**. The operator was generated in that form. The full output took 28.58 ms per warm matrix-vector product (median of nine, one CPU thread). All entries were finite. Independently assembled FP64 rows at 32 positions agreed to within $3.88\times10^{-7}$ in absolute error. Input, output, scratch space and framework overhead are excluded from the storage comparison. Dense timing was measured at width 4,096 (2.049 vs 0.216 ms implicit), with no dense run at width $2^{20}$.

There is a cost to discovering and composing such structures. [Two packed applications](../chapter20/tree-algebra/FINDINGS.md) took 53.80 ms against 65.39 for their compiled product. In a different [eight-step diffusion example](../chapter20/tree-planner/FINDINGS.md), shared directions brought the application down from 39.61 to 15.46 ms, with about 4.45 seconds of setup. It takes roughly 185 uses to repay that setup. None of these examples bounds the exponent of arbitrary dense matrix multiplication.

## The next update as a test of memory

Take a factorization $UD$. Doubling one column of $U$ and halving the matching row of $D$ leaves the product unchanged. Directly training the new factors changes the gradient units. In a [one-step scalar example](THEOREMS.md), the two products go from 1 to $9/16$ and $11/36$. Keeping the optimizer in fixed coordinates and mapping the derivatives back before clipping restores exact equivalence in real arithmetic.

The converse question is more revealing. At fixed weights, age and hyperparameters, can we discard information from AdamW's moments? **If we can ask for the next weights under both signs of one full-support gradient, the answers determine both moments.** The [inverse](THEOREMS.md) uses subtraction to reveal the common denominator and addition to recover momentum. When only positive inputs are permitted, the same proof page shows that three distinct scalar probes suffice and two fixed positive probes can fail. These statements concern exact arithmetic. It leaves room for lossless coding, specially constrained gradients and approximate training. It gives no general memory lower bound in bytes.

### C21.4 · Matched CPU measurements

We compared the [upstream nanochat GPT](../chapter20/optim-dynamics/REPLAY.md) in a custom one-thread CPU benchmark on an Apple M1 Pro. Tiny Shakespeare used six seeds, 120 shared dense steps and 240 continuation steps per seed. The dense model has 12.58M parameters and the compact model averages 7.27M. The compact plan reserves at least half an even share of the rank budget for each block. It shortens work on unscored rows while retaining the reduction order where needed.

| Method | Mean test perplexity ↓ | ms/update ↓ | Final compact digests matched |
|---|---:|---:|---:|
| Conventional dense | 100.545 | 92.09 | Separate reference |
| Dense with partitioned AdamW | — | 84.37 | Timing control |
| Previous compact with stable suffix | 100.241 | 75.66 | Reference |
| Compact with partitioned AdamW | 100.241 | 70.31 | 6/6 |
| Compact with native single-pass AdamW | 100.241 | 70.00 | 6/6 |
| Compact with unrestricted fusion | 101.014 | 70.18 | 5/6 |

The [paired timings](../chapter20/optim-dynamics/FINDINGS.md) summarize three seeds, each with two warmups and 18 measured updates, taking medians within and then across seeds. The dense partitioned control matched dense after 20 steps. It has no full quality run here. Partitioning cut compact update time by **7.1%** from the previous compact path, **16.7%** relative to identically optimized dense and **23.7%** relative to conventional dense. Those are continuation timings. The 0.31 ms spread between the fastest methods is too small to rank them confidently.

The compact model won only three of six quality comparisons against dense. [Earlier global allocation](../chapter20/compact-path/FINDINGS.md) reached 104.880. Pair rotations reached 105.139 and an evolving basis 110.526. On [WikiText-2](../chapter20/compact-path/LONG.md), the larger 21.50M dense model reached 166.017. The roughly 12.05M compact model reached 159.684, close to 159.554 with global allocation. Each of three seeds used 240 shared steps and 480 continuation steps. The preferred allocation changed across corpora.

Both partitioned and native AdamW separately matched all **2,880 recorded compact continuation losses** and nine final parameter digests across both corpora. These observations compare implementations of the compact path. The dense path has its own trajectory. The data have been reused for development, and the timing ratios apply only to the smaller benchmark.

### C21.5 · A failure that final weights can hide

In three 20-step checks using identical gradients, unrestricted fusion changed second moments on step two. Two runs still matched the final weights in training. On [seed 81](../chapter20/optim-dynamics/results/check-81.json) the first parameter discrepancy in the controlled check was at step 18. In training, loss diverged at step 19 and final test perplexity moved from 106.901 to 111.541. The first discrepancy locates a failure of equality. Its contribution to the entire quality change is unknown.

The [partitioned implementation](../chapter20/optim-dynamics/wittdyn/partition.py) probes aligned sizes against a reference and leaves exceptional tensors on ordinary AdamW. The [native implementation](../chapter20/optim-dynamics/wittdyn/stream.py) tests arithmetic orderings. Treat a successful calibration as local to the tested build, shapes and device.

### What else survived?

* **Execution coordinates.** Rescaling at steps 16, 64, 128 and 192 changed 314–535 axes per event. All 720 continuation losses matched over three seeds. [Seed 35](../chapter20/optim-dynamics/results/frame-35.json) also matched logits, raw and clipped gradients, parameters, moments and counters throughout. The squared-gradient proxy fell just 0.58% on average and rescaling added work.
* **Fewer rows.** [Dependency discovery](../chapter20/optim-dynamics/DEPENDENCIES.md) found cases where two output rows recovered equality over 72 further updates while the mathematically minimal one failed. The 2.58–3.22× speedups used restricted attention and changed some parameters. [Delayed embedding updates](../chapter20/optim-dynamics/LAZY.md) often had to replay momentum.
* **Fewer bits.** [Scaled FP16 moment storage](../chapter20/optim-dynamics/FINDINGS.md) halved the two compact arrays from 58.16 to 29.08 MB and raised mean perplexity to 101.277. [Four-bit factors](../chapter20/optim-dynamics/PRECISION.md) in the last 60 updates gave 100.274 at 10.69 MB of deployment coefficients, compared with 100.752 for direct packing and 104.942 for earlier calibration. Five of six seeds worsened versus compact FP32. Integer steps took 25–37% longer. Master weights, surrogate gradients and AdamW stayed FP32.

The [next experiments](ROADMAP.md) start with the cheapest way to disprove a proposed saving. For optimizer memory, measure which coordinates can still be distinguished after a single update.
