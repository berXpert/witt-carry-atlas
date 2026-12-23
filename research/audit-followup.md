# Audit 01 follow-up

Reviewed snapshot: [2b601637](https://github.com/berXpert/witt-carry-atlas/commit/2b601637aff5cd1a9058403ebe41d9eea2968848), 23 December 2026.

This is the corrective-action register, not the [original audit](audits/2026-12-23/README.md) or a new proof. The audit sampled selected hypotheses, formal signatures and numerical examples. It did not rebuild Lean at the merged revision. Do not upgrade the status of a research claim simply because its dependencies or a finite example passed.

## Documentation corrections

- Clarify the Witt readout, full versus interior word length, and the one-way scope of rational realization.
- State the exact identity assumptions and the matching residual sign in the 8/7 family. Absolute excess and relative excess are different questions.
- Mark the odd-prime reflection theorem (G1) as formalized, without extending that badge to G2–G5.
- Cross-link the 40-digit two-coefficient result and the 27 Hahn continuations at degree 15. The 46-digit forecast and degree-123 obstructions are open.

## Research work packages

| ID | Work package | Acceptance criterion | State |
|---|---|---|---|
| A01 | Inclusive raw pair update | Derive the arbitrary-index raw update with both boundary residuals, integer division and the older odd-row correction. Separate shared scalar identities from genuinely new lemmas. Then establish the strict/closed G5 transport budget. | [Raw update reduced to scalar and ghost lemmas](geometry/vela/inclusive-update.md); transport and formal assembly open |
| B01 | Generic additive Frobenius algebra | Give independently stated characteristic-three conjugacy and modular Pascal-index recovery lemmas. Keep limiting seed calibration, normalization, signed comparison and strict windows explicit. | [Composition proof and partial decoder](frobenius/vela/conjugacy-lemmas.md); Lean assembly open |
| B02 | Numerical degree-123 obstruction | Extract and archive seeds, verify denominator contacts and degree-15 regressions. Complete one representative trace at precision 4000 and independently repeat at 4200; both runs must verify the final residual and square-root unit before extracting the same coefficient and trace. Proceed to remaining representatives, then the separate nine real descendants. | Uncomputed; off-Mac compute |
| B03 | Genuine Witt-word signed steps | Formalize the centered ghost recurrences F7 and F15 and their cutoff/division/sign conditions independently of B01. | Conditional research; not Lean verified |
| V01 | Fresh proof verification | On a clean pinned off-Mac environment, run the commands in [Lean build and audit](../lean/README.md#build-and-audit). Record actual exit codes, generated signatures, theorem coverage, axioms and revision. | Not rerun in Audit 01 |
| D01 | Normalized cancellation | Separate the known exact 8/7 absolute-gap family from the open question of unbounded relative excess at fixed slope. Compare the [normalized-excess research](arithmetic/astra/normalized-excess/README.md) before proposing further work. | Open |

B02: start with the [existing trace checker and documented reduction](frobenius/hahn-trace-reduction.md). Use a disposable workspace; `--stop 256` is diagnostic only and does not establish the trace. Keep the old degree-15 residues as controls, and stop with an explicit blocker if the final residual or precision check fails. Do not assume a result for the nonreal branch decides the real branches.

The next audit should use a new frozen commit after substantive research progress, rather than repeating the same evidence now. Record the reviewer, result, scope, unresolved assumptions and replay instructions before merging research.
