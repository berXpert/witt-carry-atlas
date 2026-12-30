# Returning to the first questions

[Atlas](README.md) · [Original questions](OPEN-QUESTIONS.md) · [Research map](RESEARCH.md) · [Replay](CHECKS.md#cycle-twenty-two)

This review follows the numbered milestones for the early work and
the research chapters thereafter. The sources have different levels
of verification. Links to Lean identify the proved inputs. New word
counts, search minima and the forward descent argument have separate
evidence. This is a review of open questions, not a re-audit of every proof.

## The first question to reopen

[Cycle 26](research/chapter16/census13/README.md) extends the high-stem check to length thirteen. [Lean](research/chapter16/windowslean/README.md) proves the forward descent and exchange on actual words under two cutoffs. An all-length converse remains open.

[Cycle 25](research/chapter16/roots/README.md) traces all 52,496 high stems through twelve to earlier ties. The [first reversal gap](research/chapter16/roots/reversal.md) survives on a branch where the immediate children regain symmetry.

If the two signed children of s have different orders, call the
one with the larger order delayed. The old problem asked which
words have descending orders, meaning $d>e$. Under explicit
precision conditions, **append zero and then repeat the faster sign
twice**. The result descends. Repeating the delayed sign gives equal
orders instead. For example, 1 delays the positive sign and 1022
descends. The [coefficient proof](research/chapter16/guard/descent.md)
uses the [new cube comparisons](research/chapter16/revisit/README.md).

The [updated census](research/chapter16/backward/README.md) matches
26,248 descents through length thirteen to their unique stems.
The [backward proof](research/chapter16/converse/README.md) is partial. Can a descending word arise in any
other way? Separately, prove the strict upper bound on its first
order needed to predict the next zero. Neither follows just from
the forward implication.

The [cycle 24 exchange](research/chapter16/balance/README.md) links the descent and the other branch followed by zero. On generated trees one deficit is preserved at each step. The remaining question is which stems can start these trees.

## Working map

| Chapter or milestone | What we can use today | Question worth pursuing |
|---|---|---|
| [1](lean/STATUS.md#milestone-01-results) | Order comparison explains a leading cancellation. | Which part survives deletion of coefficients? The [target-distance theorem](research/chapter16/protect/README.md) makes this precise. |
| [2](lean/STATUS.md#milestone-02-results) | The truncation argument isolates the contributing prefix. | Record the required input and output precision separately, as in the [adaptive census](research/chapter16/forecast/README.md). |
| [3](lean/STATUS.md#milestone-03-results) | Appending a signed digit gives the two tests involving B and the square of A. | Extract just the sign needed by a later transition, without reconstructing A. |
| [4](exploration/descending.md) | Sibling separation, zero prediction and now a conditional forward descent rule. | Classify all descent suffixes and prove $2d<3e$ there. |
| [5](exploration/opposed-indices.md) | All positive opposed indices occur. [Shortest centers](exploration/centers.md) are now known for both families through index eleven. | Family 1 at index twelve needs more than 52 digits. Seek a lower bound exploiting the residue path. |
| [6](lean/STATUS.md#milestone-063-results) | Two successive units in a trap restore signs and triple both orders. | Determine what forces exit on a zero gap. Keep raw orders distinct from clipped scales in the [growth study](exploration/growth.md). |
| [7](lean/STATUS.md#milestone-07-results) | Safe-prefix divisibility and a reduction to a first exceptional zero. | Prove the zero-rise bound, or exhibit a first exceptional path with the full prefix history. |
| [8](lean/STATUS.md#milestone-081-results) | Unrestricted divisibility through second order 72 and [the second-order spectrum](lean/STATUS.md#milestone-083-results). | Certify the proposed extension to 756. Use [8/7](lean/STATUS.md#milestone-082-results) as the minimum-scale control. |
| [9](lean/STATUS.md#milestone-09-results) | Binary and larger-prime leading laws differ. | Test target distances with prime-specific labels. A ternary signed tie is not a binary definition. |
| [10](lean/STATUS.md#milestone-103-results) | Rational realization supplies a witness. | What is the smallest scale? Existence alone gives no minimality. |
| [11](geometry/three-points.md) | The [reviewed Frobenius argument](research/frobenius/astra-review.md) establishes tripling of the excess for the stated one-step family. | Formalize the endpoint argument. Keep the two-step discrepancy separate. |
| [12](lean/STATUS.md#milestone-124-results) | The exact signed binomial identity is classified. | Which finite observations separate high but finite contact from exact equality? |
| [13](research/ROADMAP.md#chapter-13--elliptic-curves) | Explicit twist controls and signed transport. | Keep arithmetic rank hypotheses visible when transferring from finite controls. |
| [14](research/OPEN-QUESTIONS.md#after-the-single-curve-and-specialization-audits) | Internal specialization review and finite Hesse certificates. | C14.70 still requires an unbounded argument. The ternary census supplies none. |
| [15](research/chapter15/erasure/README.md) | Whole-word protection provides an upper bound for every property. | At what length is protecting cancellation strictly cheaper from scratch? Ordinary flag and word minima agree through five digits. One-erasure equality holds through four digits. |
| [16](research/chapter16/README.md) | [One reading](research/chapter16/guard/README.md) protects the eleven-digit flag given the earlier window. | Compare the cost of computing the flag itself with the cost of producing a transcript that determines it. |

## Checks on the original seven questions

The [length census](research/chapter16/guard/early.txt) uses all
797,160 nonempty ternary strings of lengths 1 through 12, counting
leading zeros at each length. A length bound cannot replace an
order bound at arbitrary length.

| Original question | Current evidence |
|---|---|
| Descending pairs | Every observed descent has the stated suffix. Every next zero available within the range gives orders $(e,d+2e)$. This check does not test the leading sign. |
| Exceptional zero | Maximum observed rise at an equal-order unit-ending stem is $125/96$, below $4/3$. |
| Three-digit gap | Minimum $9Q-2d$ is 6 at each length from 3 through 12. Every ending of three units has $d<e$. |
| Divisibility | No exception to six dividing e below the square threshold in this length range. |
| Missing powers | No positive power of three occurs as first order here. This does not exclude 2187 at arbitrary length. |
| Center lengths | Seven additional exact minima by [matching transfer rows](exploration/centers.md). |
| Rational scale | The [realization construction](ratios/rational/rational-witt.md) and a minimum theorem for 8/7 answer different questions. The general minimum remains open. |

The recommended next investigation pairs the old descent converse
with an independent test of the order bound. Keep the unrestricted
five-digit protection problem as a separate Chapter 15 comparison.
