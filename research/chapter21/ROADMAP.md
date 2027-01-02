# Chapter 21 roadmap · Which states can share storage?

[Chapter](README.md) · [Proofs](THEOREMS.md) · [Checks](CHECKS.md) · [Atlas priorities](../ROADMAP.md)

## 1. Identify the optimizer states that training actually reaches

**C21.7 · Conjecture.** In scalar real AdamW with $\beta_1=\beta_2=1/2$, $\eta=1$, $\lambda=0$, $\varepsilon=1/2$, start from $x_0=m_0=v_0=0$. Allow four arbitrary gradients in $[-1,1]$. There are two such histories with identical $x_4$ and distinct $(m_4,v_4)$ whose step-five parameters agree under each of the fixed probes $1/4$ and $1/2$ applied separately.

The unrestricted collision in C21.6 lets us choose moments freely. This conjecture also fixes the starting point, clock and attained weight. Try eliminating the two first moments with the secant construction, then intersect with the attainable set. A certified interior witness with interval bounds or an exact construction settles existence. Exclusion needs an argument on the whole closed cube, including zero second moments. Failed random searches leave it open. Use opposite gradients as the separation control.

**Library experiment.** Begin with exact groups sharing a second moment, as in C21.3. Track equality of squared post-clip gradients and split a group *before* the first unequal update, copying its previous state. Charge for assignments, split history, temporary buffers and synchronization. Compare against full FP32, the [scaled FP16 experiment](../chapter20/optim-dynamics/FINDINGS.md) and [delayed rows](../chapter20/optim-dynamics/LAZY.md). First measure on synthetic signed copies, then embeddings and projections separately. Stop claiming exact savings when metadata and state together exceed the baseline or a single canonical tensor differs. A measured zero is informative given the [earlier copy census](../chapter20/compact-path/ORBITS.md).

**Lean handoff.** Start with the scalar AdamW denominator and bias factors as explicit positive constants. Subtract responses to prove equality of denominators, square to recover the second moment and add to recover the first. Lift pointwise to finite arrays. Factor the observation through a decoder to prove injectivity. Prove the scale substitution, derivative pullback and clipping equality separately, then induct on a deterministic training transition. The positive-only result additionally requires the convexity argument. No new formal milestone is claimed.

## 2. Choose a faster implementation under an equality test

**C21.8 · Empirical prediction.** On the [recorded M1 Pro build](../chapter20/optim-dynamics/REPLAY.md), a frozen partition rule will match the compact reference at every one of 240 continuation steps for each fresh Tiny Shakespeare seed 211, 223 and 227, while cutting median update time by at least 5% against the previous stable suffix. This is a prospective test.

Freeze the rule before training. Compare loss, raw and clipped gradients, weights, both moments and counters at every update. Any mismatch refutes the equality prediction. Run timing separately, interleaving methods on identical inputs with two warmups and 18 measurements per seed. Use the median of within-seed medians as before. Include dense, dense partitioned, stable suffix, compact partitioned, native and unrestricted fusion. Record end-to-end time including calibration. Report the first failure by tensor, step and shape.

Then repeat the test on a second CPU build and a GPU, keeping backend-specific fallback results separate. For joint basis and kernel selection, add basis conversion, repeated use and memory traffic to the cost. Test the generic product that [slowed down](../chapter20/tree-algebra/FINDINGS.md) alongside the [diffusion case](../chapter20/tree-planner/FINDINGS.md). A useful planner must sometimes choose to do nothing.

## 3. Decide when each layer can change precision

Use earlier seeds only to tune a rule based on recent update size and validation error. Freeze it before the same three new seeds and use a separate WikiText-2 check. Compare compact FP32, direct W4, a fixed last 60 updates in W4 and a per-layer switch. Keep the tokenizer, data order, target count, optimizer and rank budget paired. Include the old activation calibration as a failure control.

The proposed acceptance target is mean test perplexity within 0.5 of compact FP32, deployment coefficients at most 10.69 MB on the small model and fewer elapsed training seconds than fixed last-60 W4. Report every paired difference, worst seed, peak memory, calibration and packing time. Record the first divergent gradient even for a good endpoint. These are approximate deployment criteria. Keep exact trajectory tests separate.
