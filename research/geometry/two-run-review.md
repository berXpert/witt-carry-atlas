# Geometry and Frobenius: an independent review

Research baseline: `93a3865a77d1c40340d07d96de930c139b0b3cd1`. No new Lean result. The two tracks share a question about which coefficient survives cancellation, not an identification of their local variables or their orders.

## A. Geometry: mod-three run lengths do not decide equality

Write \(w=1^a2\,1^b2\) and \(d_c=\operatorname{ord}_s A_w(c+s)\), with \(A_w\) and the signed digits as in the [three-point definitions](../../geometry/three-points.md). Astra computed each center directly with truncated integer ghost equations. Vela independently reproduced the 28 cases with \(a,b\ge0\) and \(a+b\le6\), inclusive through degree 200, checking exact division at every lift. The run's largest first order was 162.

| Runs \((a,b)\) | Word | First term at 0 | First term at 1 |
|---|---|---:|---:|
| \((2,1)\) | 11212 | \(-s^{18}\) | \(-s^{24}\) |
| \((2,4)\) | 11211112 | \(-s^{108}\) | \(-s^{108}\) |
| \((2,2)\) | 112112 | \(-s^{45}\) | \(-s^{36}\) |

The first two words have identical residues \((2,1)\) modulo three and different equality outcomes. The complete list of matches in this bounded triangle is \((0,2),(0,4),(2,0),(2,4),(4,2),(6,0)\). Both runs are even in those six, but the third witness shows that this condition is not sufficient. Is evenness necessary? The finite triangle does not settle that.

Replay with `node research/geometry/two-run-review.mjs`. The checker computes in a truncated polynomial ring with coefficient residues modulo \(3^{j+1}\) at ghost level \(j\), then divides the checked numerator by \(3^j\). To multiply, it packs residues into slots wide enough for the full unreduced convolution coefficient; no slot can carry into the next. It computes directly at the two centers rather than translating a polynomial truncated at zero.

## B. Frobenius: three trace checks at degree 123

This is a reduction of the open computation in the [Hahn study](../frobenius/hahn.md), conditional on its earlier coefficient and lifting calculations. It applies to the 18 continuations there of the six branches already reaching the degree-15 boundary over \(\mathbb F_9\). It does not include branches that arise only after extending the coefficient field at an earlier boundary.

For each of those six branches the degree-15 constant solves \(x^3-x=\pm1\). The cubic is irreducible over \(\mathbb F_9\), so its three roots are permuted transitively by ninth powering in \(\mathbb F_{729}\). Cubing exchanges the conjugate pairs of earlier coefficients \(c,d\). All lifts strictly between the boundaries are unique and equivariant under coefficient Frobenius because their leading maps are single Frobenius powers times a nonzero coefficient. Thus the 18 branches form three orbits of six. Choose \(c=-1+\iota\) and \(d=-\iota,1-\iota,-1-\iota\), with any degree-15 root for each pair.

At 123 the leading map is \(a^{1/27}-a^{1/81}\). Raising the equation to the 81st power reduces it to \(a^3-a=R\) for the transformed residue \(R\). Its image over \(\mathbb F_{729}\) is the absolute trace kernel: inclusion follows by telescoping, and equality follows since the map has kernel \(\mathbb F_3\), hence image size \(243\), and the absolute trace is surjective. Trace is unchanged under coefficient Frobenius, so one representative of each orbit suffices. A nonzero trace makes \(X^3-X-R\) irreducible over \(\mathbb F_{729}\), requiring a cubic extension for that branch at this step. This does not imply indefinite lifting over either field.

**Open:** compute the three transformed residues or just their traces. No claim that any orbit passes degree 123.
