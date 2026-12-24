# Cyclotomic carries and signed vanishing at three

**Witt Carry Atlas · Chapters 13–14 · Working manuscript, first draft**

[Chapter 13](chapter-13.md) · [Chapter 14](chapter-14.md) · [Claim map and replay](evidence.md) · [Numerical tables](tables.md)

## Abstract

For a supersingular elliptic curve at three, a finite cyclotomic row can give the wrong leading coefficient if one reads its polynomial representative directly. We describe the correction by exact division, determine the least uniform input precision, and reconstruct a pair of integral series from a trace relation. These algebraic results have standalone Lean proofs. Identifying the reconstructed series with signed $3$-adic $L$-functions requires arithmetic input.

We compare signed coefficients with rational-point regulators on 94 quadratic twists of $y^2=x^3-x$. Both coordinates agree with the stated arithmetic prediction modulo $3^{10}$ on every row. We then ask how much information survives reduction modulo three. Three rank-two twists have the same quadratic valuations and different first unit degrees. Two non-CM twists have the same signed degrees and constant rank two throughout the cyclotomic tower, yet their cubic Tate–Shafarevich groups have different $3$-torsion dimensions. Finally we distinguish a finite example of degree $19692$ in both signs from a family with arbitrarily long initial vanishing at fixed rank. The exact BSD scalar and unboundedness of **finite** signed degrees at rank two remain open in this draft.

## Reading order

| Section | Question | Main exhibit |
|---|---|---|
| [13A–B](chapter-13.md#13a-a-coefficient-that-changes) | Which coefficient survives a change of representative? | The correction $5\mapsto2\bmod9$ on $E_{34}$ and a sharpness witness |
| [13C](chapter-13.md#13c-from-trace-to-two-series) | When do the signed rows describe a unique pair? | Trace, exact division and coefficientwise limits |
| [13D–E](chapter-13.md#13d-an-arithmetic-prediction) | How much of a leading vector is determined? | The 94-row comparison and the unresolved unit on $E_{34}$ |
| [14A–B](chapter-14.md#14a-equal-valuations-different-delays) | When do equal valuations mask different cancellations? | The three focus curves and the centered quartic |
| [14C](chapter-14.md#14c-common-zeros-and-rank) | How do rank gains appear in the two signs? | The 74 CM towers and a finite Selmer threshold |
| [14D](chapter-14.md#14d-two-curves-with-the-same-signed-degrees) | What can vary even with both degrees and rank fixed? | The cubic layer of the Hesse pair |
| [14E](chapter-14.md#14e-how-long-can-both-signs-vanish) | Which unboundedness assertion follows? | A finite witness, an infinite family and the missing nonvanishing step |

Letters mark manuscript sections. Decimal numbers in the [research roadmap](../ROADMAP.md) track the order of discovery. Identifiers such as C14.49 refer to the [claim register](../CONJECTURES.md).

## Scope of this draft

The evidence is frozen at [ac7180f](https://github.com/berXpert/witt-carry-atlas/tree/ac7180f19f032c77b6f7b92916e32b6fa40b685b). The two chapters contain the main statements, selected derivations and worked examples. Full proofs and original computations remain linked to their research directories. The [appendix plan](evidence.md#appendices-to-complete) assigns the longer arguments and the remaining review work. No claim of priority or proof of BSD is intended.
