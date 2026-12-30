# Chapter 15.5 · Elliptic geometry and one-point Cartier recovery

[Chapter 15](../README.md) · [Pilot](../one-point/README.md) · [C15.4 proof](../cartier/proof.md) · [Claim register](../../CONJECTURES.md#chapter-15)

**Does the order at one marked point determine the placement of the first 2?**
Use the word and eligible range of [15.3](../README.md#153-cartier-separation).
Fix $k$, vary $1\le h<k$, and put $s=x-1$ at $T_1=(1,0)$ on
$y^2=x^3-x$ over $\mathbf F_3$. Write $A=A_w(1+s)$ and
$p=\operatorname{ord}_s(sA')$. Orders $c_a$ are in $x-a$.
The differential has order $2c_a$ on the curve.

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

The derivative law gives an order formula. Proving recovery also needs
distinct orders at a fixed $k$. One collision at one refutes the stronger
claim. Only a simultaneous collision at zero refutes C15.6.
