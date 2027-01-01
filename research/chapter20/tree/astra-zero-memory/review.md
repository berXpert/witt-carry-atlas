# Chapter 20 review and Lean handoff

[Results](README.md) · [Replays](CHECKS.md) · [F9](../../ROADMAP.md) · [Claim register](../../../CONJECTURES.md)

The assignment started at [ff62d4bd](https://github.com/berXpert/witt-carry-atlas/tree/ff62d4bdbfa3d3b6ce6df343b9a3d44d877d2afb). The branch is `codex/astra-zero-memory`. The claim about 35 is conditional on the [local residual and scalar estimates](arithmetic.md), the [coupled series](coupled.md) and the stated contact identities. The exact graph inequalities and the finite order comparisons are different kinds of evidence.

## What was reviewed on 1 January 2027

| Reviewer and checkpoint | Scope and outcome |
|---|---|
| Astra Researcher at [85688122](https://github.com/berXpert/witt-carry-atlas/commit/85688122513fbc493aa51ad3480cf071f6bdad2f) | Read the uniform argument and implementation, including both tail parities, normalization, multiplicities and the cylinder estimate. Checked the renewal argument, overlap conditioning, mean inequalities, tails and full-measure covering step. Found no blocking issue. Clarified which graph resets in four or five zeros and where floating point proposes integers before exact verification. |
| Astra Researcher at [48c727e1](https://github.com/berXpert/witt-carry-atlas/commit/48c727e10d8ee1b54281dd1860acdfca34c6e524) | Reviewed [the interval argument](bands.md), generator and finite tests assuming the local lemmas. Checked the order ranges, repeated-pair coefficient, unmarked exit at $27/11$, restricted contact guards and treatment of product errors. The 84 guarded tests involve 78 distinct strings. Added the margin $37/5<8$ in the contact calculation. |
| Astra Lean at 85688122 | Reviewed the formal status and the simulation obligations below. The present Lean results do not establish the new bounds. |
| Vela at 85688122 | Coordinated the shared documentation and advised separating C20.11, uniform and typical claims, and the finite replay. Reviewed evidence labels and the pre-PR receipt procedure. |

These were read-only reviews. The reviewers did not rerun the certificates or establish the local arithmetic lemmas independently. The [author's checks](CHECKS.md) provide the numerical replay. There is no assertion of an independent end-to-end arithmetic proof.

## Arithmetic and formal obligations

1. Define the local pass predicate using finite positive orders of the **same** Chapter 20 response $A$ at $0$ and $1$. Require $4D=5E_{\rm raw}$. In the usual library convention the two orders $d,e$ can instead refer to the two responses $A,B$ at zero. Reflection relates 0 and $-1$. The order at the fixed point 1 requires its own calculation.
2. Certify the low-first seed and opening `2201000`. For each arithmetic label, prove a synchronized invariant at both centers. Include the scalar cutoffs, endpoint coefficients, all-index carries and matching contact cases. Prove the evolution of the common multiplier at **every stop inside each block** and the stated invariant at its target. For overlapping blocks, a proof choice may be discarded only through the language construction.
3. Independently certify the trie, subset operations, language-preserving minimization, folded sign multiplicities and simultaneous mask transitions. A first useful conditional Lean theorem would derive the uniform count and extension bound from the integer context inequalities, terminal normalization and the periodic tail. The specialization uses $247/125$ and [the 45 seeds](deep_contexts.txt).
4. Prove the cylinder mass and Hausdorff dimension statements in the ternary metric. The typical-mask and fixed-projection claims also need the renewal and probability arguments. The shortest finite countercheck for any proposed rule should give the full low-first address and the two raw readings.

The existing [product-memory module](../../lean/README.md) covers two finite signature tables. The [address module](../lean/README.md) covers nesting, cycles and conditional substitution. No Lean file changes in this investigation.

## Reading the open boundary

The [eight incomplete masks](bands.md#3-what-the-graph-certifies) give the exact boundary of the length-16 certificate. A preliminary attempt to extend several two-zero and single-zero exits was set aside at the checkpoint. Some tests need a strict higher-order remainder after the degree-eight term and others need a sharper interior exit. These proposed edges and their numerical estimates are excluded from the certified graph.

The unrestricted growth ceiling and the entropy price of fixing the mask distribution are graph-specific. The price quoted in [the deep calculation](deeper.md#counts) compares two measures of the **same** deep graph. Subtracting bounds from different graphs would change the question. Dimension one, positive ternary Haar measure and survival of a whole cylinder remain distinct open claims.
