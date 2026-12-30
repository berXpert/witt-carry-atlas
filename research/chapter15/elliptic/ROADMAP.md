# Chapter 15.5 · Elliptic geometry and one-point Cartier recovery

[Chapter 15](../README.md) · [Pilot](../one-point/README.md) · [C15.4 proof](../cartier/proof.md) · [Claim register](../../CONJECTURES.md#chapter-15)

**Does the order at one marked point determine the placement of the first 2?**
Use the word and eligible range of [15.3](../README.md#153-cartier-separation).
Fix $k$, vary $1\le h<k$, and put $s=x-1$ at $T_1=(1,0)$ on
$y^2=x^3-x$ over $\mathbf F_3$. Write $A=A_w(1+s)$ and
$p=\operatorname{ord}_s(sA')$. Orders $c_a$ are in $x-a$.
The differential has order $2c_a$ on the curve.

## Result

**One point suffices at fixed $k$.** The [derivative recurrence](../derivative/README.md)
gives $p=3c_1+1$ for every $1\le h<k$. The [six disjoint ranges](recovery.md)
then determine $v=k-h$ uniquely. These research proofs answer C15.6 and
the stronger one-point question, even for $k\equiv2\pmod3$, where the
original multiplicities can differ. See the [internal review](review.md)
and [reproduction guide](../../../CHECKS.md#chapter-15-elliptic-geometry).

At $k=12$ the [origin calculation](origin.md) puts $h=4,7,10$ together
at $c_0=906201$. The observed $c_1$ values are respectively 1068405,
1073211 and 1045509. All three surviving pairs are $(0,2)$.
This is why the order matters even when the coefficients at that order agree.

| Evidence | Coverage |
|---|---|
| [Lean](../cartierlean/README.md) | Coefficient extraction, ordinary obstruction and the exact two-model residue criterion. The word recurrence and injectivity are outside Lean. |
| [Direct census](../census12/README.md) | Two implementations agree on 52,414,604 trits in 44 windows at one. At twelve all eleven orders differ. The closest gap is 800 at $h=1,4$. |
| [Formula checks](recovery.py) | 4,950 placements at $2\le k\le100$ including the excluded residue class. No new ghost computation above twelve. |

## Cycle one

The pilot at `635c59d1773d51b31f044a771d4f895663c82108` suggested three
separate tests. All assignments started from fetched main
`00cc959a1a4ec78aa3c07050770d78cf041bdea3` using the integrated
Chapter 15 equations. The pilot is preserved as a pre-census record.

| Owner | Question | Evidence required |
|---|---|---|
| Astra Researcher | Does $p\equiv1\pmod3$ hold for actual words? | Track the first surviving derivative term across the zero slot and any ties. |
| Astra Lean | What follows from that residue? | Verify extraction and the first surviving coefficient for the ordinary and supersingular models with explicit hypotheses. |
| Vela | Does $c_1$ separate all eleven placements at $k=12$? | Scan every earlier pair through the first survivor. Report signs, derivative orders and exact caps. |
| Review | Where does joint recovery need $c_1$? | Classify origin ties, then compare independently computed coefficient strings. |

## Resume here · Cycle two

Cycle two starts at fetched `d8274db691c6d17c6173d467377c583c0135b37d`.
[Forecast and bounds](../census13/audit.md) frozen at `c13d2bcb` before
the first level-thirteen computation. The [precision correction](review.md)
extends (7) without changing the recurrence or forecasts.

1. **Astra Researcher.** Prove or refute the [second exponent pattern](../census12/README.md#two-residue-classes).
   With $p_r$ the first occupied exponent of residue $r$, the measured
   $p_2-p_1$ is 4, 10 or 16. Track the sign ratio as well. The $h=1$
   transition at six rules out a rule depending only on $h$.
2. **Vela.** Recheck the restart formulas independently, particularly
   the old $Z^{27}$ contribution and the terminal sign. Before any $k=13$
   run, audit packing and memory limits. The proposed inclusive cap is
   12,754,584, above both current drivers. Freeze the twelve recurrence
   predictions before generating coefficients. A zero prefix is only a bound.
3. **Astra Lean.** Formalize the separation of the six ranges and the
   geometric decay within a range given the closed formula and ratio bounds.
   Keep the derivation from Witt ghosts as a separate formal milestone.
