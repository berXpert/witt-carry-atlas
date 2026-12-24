# Chapter 13 · Work to resume after 13.19

[Chapter index](../README.md) · [Claim register](../../CONJECTURES.md#chapter-1319--discrepancy-and-inversion) · [Chapter 14](../../signed/README.md)

**Prioritize generalization before returning to $u=2$.** The original 13.9 and 13.10 goals were generalization and Lean formalization. The published installments with those numbers instead pursued the common scalar. Keep their citations stable and track the remaining work here. 13.21 through 13.24 now have results. The original resumption notes retain the initial tests.

## Where the calculation stops

For $E_{34}$, signed proportionality and the value of the common scalar are separate questions. In the [least-period convention](../regulators/README.md) the arithmetic prefactor is 2. The [analytic comparison](../numerators/README.md) agrees through 54 trits. The [split descent](../character/README.md#tenth-level-calculation) verifies degree one through $3^{10}$. Neither rules out a first failure at a higher level. The [inversion criterion](../character/README.md#exact-order-of-the-inverse-class) is equivalent to the desired equality under the listed comparisons. It still needs an arithmetic proof.

## Remaining milestones

| Stage | Investigation | Deliverable and test for completion |
|---|---|---|
| 13.20 | Cartier geometry and strict separation | [Resume the separate pilot](cartier.md). Prove the strict inequality for every eligible word or exhibit a counterexample with both first unequal coefficient pairs. Record the independent review. |
| 13.21 | Rank-zero, one and two reference curves | [Seven controls](../rankcontrols/README.md) with opposite local signs, [two generators and the factor four](../controlproof/README.md). |
| 13.22 | Systematic quadratic-twist atlas | [88 certified point lattices](../twistatlas/README.md), four nontrivial 2-primary Sha groups and [six rank-three additions](../atlasextension/README.md) give 94 ten-trit vector comparisons. |
| 13.23 | Universal carry identities | [Power series and determinant proofs](../universalformal/README.md) · [Six additional twists and nine simultaneous delays](../universal/README.md). |
| 13.24 | General Lean formalization | [Sharp precision](../sharpformal/README.md), [unique reconstruction](../quotientformal/README.md) and [primitive interpolation from the symbol laws](../interpolationformal/README.md). The curve-specific analytic inputs remain external. |
| 13.25 | Hilbert-measure inversion across twists | Return to the fixed $E_{34}$ divisor with a constraint learned from the controls. Seek integral inversion, or an unbounded saving on the required multipliers. Test it against the rescaling obstruction below. |
| 13.26 | Synthesis and research manuscript | [Chapter 13–14 working draft](../../manuscript/README.md), [claim map and replay](../../manuscript/evidence.md) and [Lean inventory](formal.md#existing-standalone-results). Complete the proof appendices, bibliography and independent replay package. |

## How to resume

1. Run 13.20 independently of the arithmetic work. It concerns the Cartier operator over $\mathbf F_3$. The signed power series use a cyclotomic coordinate over $\mathbf Z_3$.
2. Use the [13.21 sign and period checks](../rankcontrols/README.md). For 13.22 use the [existing census](../../signed/atlas/atlas.csv) as fixed data. Keep $E_{34}$ as the historical reference and $E_{299}, E_{154}, E_{257}$ as tests with the same plus quadratic valuation. Include $E_{323}, E_{674}, E_{866}$ before assuming that one regulator component is a unit.
3. Retain the [13.23 prediction tests](../universal/README.md) when extending the sample. Record the level of every input. The [eight-entry test](../../signed/reflection/README.md) uses new information at conductor 81. It does not reconstruct it from the previous row. The [older perturbation](../precision/README.md#a-limitation-even-with-reflection-and-trace) defeats prediction from reflection and trace alone. See the [remaining Lean targets](formal.md).
4. At 13.25 write $F=\mathcal H-(\gamma^\beta-1)$ in the [13.19 notation](../character/README.md). Here $\mathcal H$ comes from the Hilbert symbols and $\beta$ from rational pole data. Cross-twist comparison requires constructing or transporting both inputs with a justified normalization. The Fricke symmetry of Chapter 14 acts on a different series. It does not give $\iota F\in(F)$. Any proposed constraint must distinguish the actual divisor from raising the torsion input alone to $1+3^t$. This control preserves distribution and any prescribed finite prefix for sufficiently large $t$.
5. For 13.26 include the [reproduction commands](../../../CHECKS.md), fixed bases, failed tests, and the exact scope of the [individual certificates](formal.md). An open scalar equality can be stated as an open problem in the manuscript.
