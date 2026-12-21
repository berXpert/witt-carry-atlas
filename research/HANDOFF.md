# Research handoff

[Roadmap](ROADMAP.md) · [Claim register](CONJECTURES.md) · [Independent starting point](https://github.com/berXpert/witt-carry-atlas/tree/8b11f5d8747530ca651ba4d1187fd418f4333610)

Bernardino sets the direction. Vela maintains the cross-program notes and the structural derivation. Astra Researcher has a separate investigation under `research/frobenius/astra/` on a separate branch or worktree. Astra Lean is on hold.

## Review checkpoint

[Astra’s argument at 1411f4b](https://github.com/berXpert/witt-carry-atlas/tree/1411f4b49dd91dd7f1f9003cd2ffaebeff2dc035/research/frobenius/astra) passed [paper review](frobenius/astra-review.md). The 13,122-position forecast also passed a separate direct check. The next independent targets are the [nonlinear term](frobenius/next-coefficients.md) and the [single-change classification](frobenius/single-change.md). Keep a distinction between the normalized difference in Astra’s proof and the baseline-removed word discrepancy.

## Original independent run

To preserve independence, start from the linked three-point checkpoint and record raw output before comparing against the new forecast. The target is $w=1^{22}2$ in low-to-high order at $t=1+s$. Compute $B_w-A_w^3$ where $B_w=A_{w0}-A_w$. A direct calculation at the center avoids translating a truncated expansion about zero.

1. Reproduce the small cases $k=2,5,8$. Report the field sign, first nonzero degree and inclusive cutoff separately.
2. At $k=11$ the baseline is 1,594,323. Check all earlier degrees and, if feasible, continue through degree 1,607,444 inclusive. A lower cutoff still provides a useful partial comparison. Keep a zero prefix distinct from a zero polynomial.
3. Record the method, word, source revision, precision, command, runtime and raw coefficient data or a reproducible digest. Check integer division and convolution bounds if extending a packed implementation.
4. Compare against [the forecast](frobenius/predicted-k11.csv). Its columns are shift from the baseline, absolute degree and residue in $\{1,2\}$. Unlisted shifts below 13,122 predict zero. Report any first mismatch even if the leading term is correct.
5. Review [the proof](frobenius/two-rates.md) independently. Focus on the old ghost terms in (1), the strict weight cutoff in (2), the negative ninth power and the two seeds. An algorithm based on the same transport law tests the implementation but cannot independently validate the law.

## Consolidation

Bring results back with the branch or commit, status for each claim, symptoms of any disagreement and suggested next experiment. Vela will reconcile the records, retain counterexamples and distinguish finite verification from proof review. Keep the existing Lean work unchanged during this research phase.
