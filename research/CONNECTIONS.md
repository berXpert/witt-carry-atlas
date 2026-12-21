# Connections between programs

[Roadmap](ROADMAP.md) · [Claim register](CONJECTURES.md)

| From | To | What passes between them | Limit of the connection |
|---|---|---|---|
| Reflection | Missing powers | $z=(t-1)^2$ halves fixed-point multiplicities. | The original question is over $z=1$, away from ramification. |
| Scalar estimates | Geometry | The [scalar tripling table](../exploration/tripling.md) determines how far centered ghost equations can be compared. | The centered recurrence requires a separate lift argument. |
| Geometry | Frobenius | The fixed-point symmetry gives even exponents. The signed transport explains their scaling on one family. | $B-A^3$ and $C-A^3$ are distinct. |
| Frobenius | Arithmetic | Rescaling turns transport into $S=1-F+F^2$ with $F(P)=P^3$. Its iterates distinguish 3-adic parameters. | [Earlier common-series profiles](../ratios/common-series/adic.md) use a separate construction. |
| Carry orders | Topology | $d(wb)=o_0(B_w-bA_w^2)$ gives local contact and a linking number after coefficient lifts. | No reciprocity law for primes follows. |

## Two ways to see the same first correction

The [three-point study](../geometry/three-points.md) finds the first coefficient at degree $8q$ in the centered discrepancy. When it vanishes, the [two-rate proof](frobenius/two-rates.md) finds the actual survivor. The [profile study](frobenius/profiles.md) then uses the next coefficients to recover information about the generation. Each step needs more than the previous order alone.

## Do the silver step and the two-rate operator have the same dynamics?

The [operator study](arithmetic/operator-bridge.md) gives two precise meanings. Encoding $r$ by $(1+F)^r$ makes the $+2$ in the silver step act by $S=(1+F)^2$. Separately, four iterations of the silver matrix and four repetitions of a specific legal suffix each advance an index by one on a ternary projective residue class. On the limiting profiles this step is $S$.

The [forward-suffix proof](arithmetic/projective-blocks.md) does not depend on the profile calculation. The real fixed point of the 45-digit suffix is about $1.755987$, different from $1+\sqrt2$. Its repeated action on reduced ternary residues nevertheless gives full cycles at every precision.
