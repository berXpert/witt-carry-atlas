# Research handoff

[Roadmap](ROADMAP.md) · [Claim register](CONJECTURES.md) · [Independent starting point](https://github.com/berXpert/witt-carry-atlas/tree/8b11f5d8747530ca651ba4d1187fd418f4333610)

Bernardino sets the direction. Vela maintains the cross-program notes and the structural derivation. Astra Researcher has a separate investigation under `research/frobenius/astra/` on a separate branch or worktree. Astra Lean is on hold.

## Latest two-researcher round

[Geometry parity](geometry/two-run-parity.md) narrows any odd-run equality to `a ≡ 5, b ≡ 3 (mod 6)`; the two smallest eligible shells are checked and unequal. [Hahn trace reduction](frobenius/hahn-trace-reduction.md) reduces the degree-123 boundary to a single coefficient per orbit representative in the existing coefficient field. Neither result settles the underlying conjecture. Lean remains paused.

**Next assignments, in parallel**

1. **Geometry:** In the remaining residue class, derive the first uncanceled origin term after $5q$, or find an explicit exception. Use the two checked shells as controls. If a full expansion of the first unchecked shell is unwieldy, use a targeted coefficient computation and report which orders are actually certified.
2. **Frobenius:** Implement the half-grid cubic extension arithmetic and compute the three degree-123 trace values at two precisions. Then check the early real branch separately before making any statement about all lifts over the smaller field.

**Synthesis:** both investigations now distinguish a *candidate boundary* from the first coefficient that actually survives. Geometry first uses run weights and then tests cancellation at the origin; Frobenius first uses the line collision and then tests the trace. This is a shared proof strategy, not an identification of the coefficients, variables, or invariants. Keep Missing Powers and Arithmetic queued and Topology exploratory.

[Previous two-run review](geometry/two-run-review.md): the mod-three-only equality rule fails, with an exact counterexample independently reproduced across the 28-pair control triangle.

## Integrated research and next assignments

| Research head | Result | Remaining review |
|---|---|---|
| [ad32472](https://github.com/berXpert/witt-carry-atlas/commit/ad32472fd326c06d5babdc5076bd0d6246e4d949) | [17/9 entrances](../exploration/frobenius-entrances.md) and alternating ties | Keep the [08.7 status](../exploration/ratio-seventeen.md) separate from individual entry tests |
| [1e30f3f](https://github.com/berXpert/witt-carry-atlas/commit/1e30f3fec37cb6e0eee23faf93a1ebc1a77008a1) | [Three zeros](frobenius/astra/three-zeros/README.md) | Check the strict half-weight cutoff and weight-20 cancellation independently |
| [76e506c](https://github.com/berXpert/witt-carry-atlas/commit/76e506c5ffc8a328e5fa266214b9c21d3e5f6892) | [Signed conjugacy](frobenius/conjugacy.md) | Independent $k=14$ comparison remains open |
| codex/vela-hahn | [Direct Hahn substitution](frobenius/hahn.md) | Independently check both early feedback terms and the normalized degree-15 residue before extending to 123 |

The integration run matched Astra's 1,348 archived rows and 12,590 certificate comparisons, regenerated the 369-row table, and reproduced the conjugacy logs with cached centered inputs. It reused the archived direct rows. The Hahn check used fresh centered words at $k=8,11$. Both symbolic identities passed for the 17/9 study and the default entrance check reproduced all 2,068 tie rows byte for byte. Its optional large ladders were outside this rerun. The study retains its historical hypotheses. No new Lean work entered this integration.

Start the next assignment from the updated main in a fresh [worktree](../AGENTS.md). Preserve the integrated branch heads for traceability. The previous handoff below records the earlier independent experiment.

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
