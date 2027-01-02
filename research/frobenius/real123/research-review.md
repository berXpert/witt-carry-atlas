# Degree-123 real branches • extraction audit

The two saved Newton outputs agree on the three coefficients after extraction. They need not agree on the positive continuation of the auxiliary root. This review used those outputs and the two extraction algorithms. It did not derive the signed seeds independently.

## Support and truncation

Write X=A/T, Z=V/T² and H=B/T^348. A normalized monomial T^(k/2) X^a Z^v can straddle zero when 0 < 3k ≤ 2a+4v. Counting after like terms combine gives the following results at both precisions.

| Power of H | 4000 terms | 4200 terms | Potential straddlers in each |
|---|---:|---:|---:|
| 1 | 1,265 | 1,653 | 2 |
| 3 | 2,742 | 3,600 | 2 |
| 9 | 5,390 | 7,102 | 0 |

The scalar constant is absent. At the ninth power the 2,834 negative terms have lowest degree −1044, and the positive terms have degree at least 1/6. The direct computation shifts the negative polynomial by T^1050. Its actual A,V half-indices run from 12 through 2099, so there is no negative indexing. The negative solution N has order −348. Including X²Z², the lowest possible half-index of a moment with N² is −1396. Both negative windows cover it. At the target half-index 54,576 the direct guard of 1,500 covers the two negative factors and Laurent shifts. The largest downward shift in a normalized ninth power of a lower basis monomial is 36 half-steps, within the 48-step descent guard.

The original Newton grids allow degree losses of 10 and 262. The final safe residual bounds are 7477/2 and 7877/2 for the retained late equations. Those bounds do not extend the input comparison beyond degree 123.

## Relabeling control

I applied coefficient Frobenius to B and P, then replaced R in the transformed P by R+T^116 before direct evaluation. For reproducibility, apply (a,b,c) ↦ (a+b+c,b+2c,c) modulo three, add T^116 P₁ + T^232 P₂ to P₀ and add 2T^116 P₂ to P₁, using the transformed components. Increase the direct guard from 1,500 to 3,000, the negative table size from 4,300 to 4,900 and the lower index to −40−740j for power j of N.

Both precisions returned the expected C_(j+1)³ in cyclic order, with triples (1,0,0), (1,2,2), (0,2,1). The absolute traces became (0,2,1). The unique passing index moved to zero under this relabeling as required.

In the original normalization exactly three incoming branches pass, one for each early d. Each has three choices for the new constant, hence nine outgoing continuations. This count concerns the real family only.
