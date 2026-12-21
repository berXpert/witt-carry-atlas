# Active research

[Claim register](CONJECTURES.md) · [Open questions](OPEN-QUESTIONS.md) · [Connections](CONNECTIONS.md) · [Handoff](HANDOFF.md) · [Atlas research map](../RESEARCH.md)

**Current focus** — Review the [two-rate derivation](frobenius/two-rates.md) and independently test the first 13,122 positions after the baseline at $k=11$. The [rescaled series](frobenius/profiles.md) suggest a new 3-adic family. Formalization is paused while the research is reviewed.

The [operator investigation](arithmetic/operator-bridge.md) connects programs B and D. Its [two-suffix theorem](arithmetic/projective-blocks.md) can be reviewed independently of the centered-word proof.

## Five programs

| Program | Priority | Current question | Next decision |
|---|---|---|---|
| [A. Geometry](geometry/README.md) | Highest | Which words have equal multiplicities at all rational points? | Classify the first departures from the family of ones ending in 2 |
| [B. Frobenius](frobenius/README.md) | Highest | Does the signed three-step comparison survive independent checks? | Compare the full window, including predicted zeros |
| [C. Missing powers](missing-powers/README.md) | High | What restricts orders over $z=1$? | Separate reachable polynomials from invariance alone |
| [D. Arithmetic](arithmetic/README.md) | High | Which operations act directly on words or limiting profiles? | Recover a parameter digit from each new separation degree |
| [E. Topology](topology/README.md) | Exploratory | Can a configuration of branches see more than the order pair? | Compare equal pairs with different successors |

## Proposed chapter 11

These are research topics. The separate [Lean plan](../LEAN-PLAN.md) records formal work.

| Topic | Scope | Current evidence |
|---|---|---|
| 11.1 | Odd-prime reflection | [Research proof](../geometry/three-points.md#why-there-are-two-different-measurements) |
| 11.2 | Ternary three-point multiplicity | [Derivation and direct checks](../geometry/three-points.md) |
| 11.3 | Powers of three at the branch point of the quotient | [Geometric consequence](geometry/README.md) |
| 11.4 | Offset cancellations and excess | [Proof with finite seeds](frobenius/two-rates.md), independent review pending |
| 11.5 | Frobenius comparisons and rescaled functions | [Conditional on 11.4](frobenius/profiles.md) |
| 11.6 | Linking and contact of several branches | [Research question](topology/README.md) |

Existing studies stay at their original paths to preserve working commands and citations. The program pages point to them. Use the [discovery log](../DISCOVERIES.md) for chronological findings and the [verification record](../lean/STATUS.md) for the exact formal statements.
