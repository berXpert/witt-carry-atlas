# Preserving a learning trajectory across changes of representation

[API and examples](README.md) · [Numerical audit](examples/report.py) · [Protocols and versions](REPLAY.md)

**For this CPU nanochat model, fuse the large AdamW updates and keep the small exceptional tensors on ordinary PyTorch.** That policy retained all 240 recorded continuation losses and final weights on each of six Shakespeare runs. It took 70.31 ms per update, 7.1% less than our previous compact execution in the same timing session. A native single-pass kernel independently reproduced those six trajectories at comparable speed.

Chapter 20 asks which distinctions survive future operations. Here an optimizer's future depends on its parameters, two moment tensors, step counts, gradient clipping and the arithmetic used to combine them. We tested these distinctions directly. These are finite CPU experiments on an upstream GPT architecture with a custom training schedule. They do not establish general equivalence across kernels, data or model sizes.

## 1. Two implementations that recover the reference

The following matched comparison uses the same 20 update inputs on each of three seeds. Entries are medians across seeds of within-seed medians after two warmups. The six-seed perplexities come from full 240-step Shakespeare continuations after a common 120 steps. Lower perplexity is better. The earlier dense and compact quality controls are [archived](results/previous.json).

| Method | Test PPL | Total ms/update | Optimizer ms/update | Final compact weight matches |
|---|---:|---:|---:|---:|
| Conventional dense nanochat | 100.545 | 92.09 | 14.70 | — |
| Dense with partitioned AdamW | — | 84.37 | 6.85 | — |
| Previous compact with stable suffix | 100.241 | 75.66 | 9.71 | Reference |
| Compact with unrestricted PyTorch fusion | 101.014 | 70.18 | 4.21 | 5/6 |
| **Compact with partitioned PyTorch AdamW** | **100.241** | **70.31** | **4.34** | **6/6** |
| Compact with native single-pass AdamW | 100.241 | 70.00 | 4.34 | 6/6 |

The dense partitioned timing control matched the conventional dense parameter digest after 20 updates on all three seeds. It was not run for six full dense continuations. The compact partitioned path saved 23.7% of update time versus the conventional dense control and 16.7% versus dense with the same optimizer. The small differences between the three fastest timings are below what we can confidently distinguish in these trials. Most of the total gain comes from previous compact training work. The six-seed compact perplexity advantage over dense was 0.304, with just three wins out of six. Compact training follows its own trajectory.

**The surprising failure was on six scalar coefficients.** With identical gradients supplied to each optimizer, PyTorch's fused update first changed the second moment for `resid_lambdas` on update 2 on all three seeds. The absolute discrepancies were at most 5.69 × 10⁻¹⁴. On [seed 81](results/check-81.json) a parameter in `x0_lambdas` differed by 1.49 × 10⁻⁸ at update 18. In the independent training run, loss first differed at update 19 and test perplexity moved from 106.901 to 111.541. These observations identify an early divergence. They do not isolate the contribution of one coefficient to the entire final difference. Two seeds still matched final weights despite early moment discrepancies.

* [Partitioned AdamW](wittdyn/partition.py) probes 15 tensor sizes over 12 deterministic synthetic updates, comparing every parameter and state tensor. On this build, sizes 6, 12 and 15 failed. We conservatively allow only multiples of 16 when all eight aligned probes pass. The other group runs plain single-tensor AdamW. A failed aligned probe disables fusion. The cutoff is empirical. The same data helped motivate the choice, so the larger replay is particularly relevant.
* [StreamAdamW](wittdyn/stream.py) tries four orderings of separate or fused multiply-add in the moment recurrences against a warm PyTorch reference. At sizes 64, 384, 2,048 and 32,768, program 1 matched. It uses fused interpolation for the first moment and separate operations for the second. The [kernel](wittdyn/stream.cpp) streams each aligned tensor once, with no full-size denominator temporary. Unaligned FP32 tensors use PyTorch operations. The native path refuses calibration if none of the choices match. It assumes contiguous CPU FP32, one parameter group, default betas, epsilon and dense gradients. It requires a C++17 compiler.
* In the [equal-gradient check](examples/check.py) both methods matched weights, moments and counters throughout all three 20-step trials. The native implementation also matched the earlier full dense seed-35 final digest and scores. The full six-seed comparisons verify scalar loss traces and final weights, without claiming that every intermediate state was inspected in every run.

In the original nine-way timing session, dense, prior compact without suffix and prior compact with suffix took 92.84, 78.37 and 76.92 ms. PyTorch foreach took 77.22, full fusion 70.78 and native FP32 71.51. Across sessions use paired controls. The preceding assignment reported 90.28, 75.90 and 74.25 ms on those first three paths. Prior quality results for the global rank plan, pair rotations and evolving basis were 104.880, 105.139 and 110.526 respectively.

## 2. Automatically discovering equivalent factor coordinates

For a projection UD, a positive scale s per latent coordinate permits U′ = U diag(s) and D′ = diag(1/s) D. The product is unchanged in exact arithmetic. The corresponding gradients with respect to the new coordinates divide the U gradient by s and multiply the D gradient by s. Applying AdamW directly in those coordinates changes the effective learning rates, moment units and clipping norm.

We used the canonical optimizer's second moments to select s independently for each coordinate. Let A be the column sum of the U second moments and B the row sum for D. The squared gradient history expressed in the new coordinates has the objective

~~~text
J(s) = A / s² + B s²
~~~

The continuous minimizer for positive A and B is (A/B) raised to one quarter. The [library](wittdyn/frame.py) enumerates powers of two with exponents −6 through 6, tests reversibility on the stored weights and prefers the identity at a tie. Parameters and optimizer state stay canonical. Differentiating through the scale change maps gradients back **before** global clipping. Powers of two avoid ordinary significand rounding in rescaling within range. They cannot prevent underflow, overflow or a different kernel from changing results.

At continuation updates 16, 64, 128 and 192 we recalculated the representation using only past moments. Across three seeds we rescaled 314–535 channels per event, averaging 8.40% of coordinates. The selected scales were ½, 1 and 2. The mean reduction of the moment objective was only 0.58%. This objective measures conditioning in the chosen units, with no guaranteed gain in perplexity.

| Seed | Reference test PPL | Changing execution coordinates | Permanently rescale at update 16 |
|---|---:|---:|---:|
| 35 | 102.604 | 102.604 | 103.091 |
| 58 | 97.599 | 97.599 | 97.620 |
| 81 | 106.901 | 106.901 | 106.536 |

All 720 changing-coordinate losses matched the earlier runs. The [seed-35 audit](results/frame-35.json) also compared all 240 steps against ordinary AdamW without rescaling. Logits, loss, raw and clipped gradients, parameters, both moments and counters matched at every step. The permanent control applied the same initial change, copied optimizer state without adjusting its coordinates and kept training. All three endpoints changed. Similar perplexity can hide genuinely different learning paths.

In the nine-way timing session, applying the execution frame took 73.86 ms per update versus 71.51 ms for the native optimizer alone. A separate frame selection after two warmups cost a median 7.96 ms. This method gives a freedom to choose coordinates while preserving training. It has yet to demonstrate a speed benefit from the change of coordinates itself.

## 3. Compressing optimizer state and scaling up

Storing FP16 first and second moments directly was a severe failure. All six runs changed loss by the third update. Five finished with test perplexities between 1,024 and 1,035 on a 1,024-entry vocabulary. One reached 19,895. Small second moments can underflow while the numerator remains nonzero. This can cause large parameter jumps.

The alternative `rms16` representation stores 8,192 times the first moment and 8,192 times the square root of the second moment. Decode to FP32 for each update and encode again after applying the full update. Norm clipping at 1 bounds each incoming gradient. The scale increases the useful range for small values. Quantization still accumulates and the representation still has two state values per parameter.

| Shakespeare method | Mean moment MB | Mean validation PPL | Mean test PPL |
|---|---:|---:|---:|
| Dense FP32 control | 100.67 | 97.995 | 100.545 |
| Compact FP32 | 58.16 | 97.353 | 100.241 |
| Compact scaled root FP16 state | 29.08 | 97.943 | 101.277 |

Only the two moment arrays are counted in decimal MB. FP16 root storage halved these arrays but changed the final weights every time. Mean paired test cost was 1.037 points with sample SD 1.432. It took 72.15 ms per step in the nine-way comparison, close to the native FP32 time. Use it only when memory warrants a quality tradeoff. The raw option is included exclusively as a failure control.

**WikiText-2** provides a larger, separate trajectory check with 21.50M dense and about 12.05M compact parameters. The original mean test perplexities were 166.017 dense and 159.684 compact. The [three new native runs](results/train-wiki-fp32-35.json) and [three partitioned runs](results/train-wiki-partition-35.json) each reproduced all 1,440 continuation losses, all three final parameter digests and validation and test scores. We did not extrapolate the Shakespeare speedups to this task. The later WikiText-2 optimizer experiments repeat the same compact allocation and data across methods.

## 4. Token dependencies and integer training

* [Automatic dependency discovery](DEPENDENCIES.md) propagates required rows backward from the loss through attention windows and residual operations. In deliberately local models the structural plan ran 2.58–3.22× faster. It changed some parameters in every 12-step trial. Under full attention, final-token requests can need the entire context. A separate calibration found that keeping two rows where one sufficed mathematically restored exact equality for 72 follow-up updates in six trials. These short checks do not establish full training equality.
* [Delayed embedding updates](LAZY.md) preserved all three full compact Shakespeare replays but gave no consistent nanochat speedup. Momentum still moved many unobserved rows. An extremely sparse synthetic table gave a 2.52× optimizer speedup.
* [Integer training](PRECISION.md) switched the factor weights to four bits in the forward for the last 60 of 240 updates, keeping activation codes at eight bits and master parameters, surrogate gradients and AdamW in FP32. Packed test perplexity was 100.274 at 10.69 MB of deployment coefficients. Direct packing without retraining gave 100.752. The previous activation-calibrated four-bit result was 104.942. The lower-precision updates cost 25–37% more than compact FP32 on this CPU. The deployed size excludes working memory. None of these schedules preserved the exact optimizer path.

**Scope.** The successful transformations preserve a particular compact reference with a particular optimizer and scoring convention. The optimizer changes reduce passes over state or alter state precision. The coordinate change does not remove independent dimensions from dense AdamW. A useful next experiment would test whether the calibrated dispatch transfers to different tensor sizes and hardware, with full state checks before accepting a faster candidate.
