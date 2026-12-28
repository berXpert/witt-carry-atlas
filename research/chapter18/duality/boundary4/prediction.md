# D4 · Pre-replay forecast and wider window

Base `b14612eed364c772da6818fade787834ab8d18c2`,
`codex/astra-18-dual4`. Use the two D3 controls and the same formal
cube omissions D. All cuts are exclusive.

## Predictions

* Every D3 synchronized cut admits a multiplier, uniquely
  $-X_{\rm cube}$ below N−2674, with all later cube slots free.
  It works even beyond 4618.
* At 4861 this multiplier fails on the 1458 column. Adding
  $2t^{2187}$ repairs it there. Predict the next residue lane
  first obstructs at 4862 on at least one control. Test both
  to N = 5022, allowing higher repairs if needed. The precise
  test at 4862 is $X_{2432}+Y_{1217}$ modulo 3.
* Even on failure the triangular recovery persists. V should
  have only cube differences through this enlarged range.

## Proof of the comparison window before replay

Use [scale13's precision argument](../../scale13/precision.md)
with row labels increased by two. Write $A_i$ for the first response
through i units, $p=A_{11}$, $q=B_{11}$, $U=A_{10}$, $Y=q+p^2$,
$Z=B_{12}$. Use the [normalized ghost calculation](../../scale13/README.md#the-surviving-scalar-cost)
at 11 and 12. The lower orders of the three preceding inputs
are (324,162,108) and (486,324,162). Thus below 3564 and 5022 the
respective maximal powers are (10,21,32) and (10,15,30).
Earlier bounds start at 81·54 and 189·36, respectively 81·108
and 189·54, then increase on each parity. The divided ninth powers
are beyond both cuts. By the existing [scalar certificate](../../scale13/verify.py)
the only costs at positions 0,1,2 for last digit b are
$-R^9/3-bR^{10}$, $-S^{21}$ if retained, and $-W^{27}$
for the three preceding inputs R,S,W.

The [delay15 windows](../../delay15/README.md#uniform-auxiliary-window)
and unit identity give $q=U^3+U^4+A_7^{27}+O(1620)$ and
$Z=p^3-p^4+O(2430)$. Choose integral lifts of the form $R^3+L$
for q or Z with these remainders. Subtracting the divided cube
removes $R^9/3+R^6L$ up to the cuts since the remaining terms
start at least at $11\operatorname{ord}_{\min} R$ (3564 or
5346). This cancels the tenth power as well. Consequently

    C11 = p³ + A8^27 + A9^21 − U^6 A7^27    below 3564
    C12 = Y³ + A9^27                        below 5022.

By the [unit identity](../../../../lean/WittCarryAtlas/Ternary/UnitResponse.lean)
the corrected formulas are

    Z = C11 − p⁴ + p⁵ − p⁷ − p²q² − p⁴q
    X = Z − Y²                                 below 3564
    V = C12 + Y⁴ + Y⁵ + Y²Z²
    T = V + X²                                 below 5022.

Here p⁸ starts at 3888 and Y⁴Z at 5346. Squaring X gains 1458.
Use full jets below 5022 for reconstruction. Hold p and all earlier
responses fixed on omitting D from q, keeping the formulas above.
No arithmetic realization of that omission is presumed.
