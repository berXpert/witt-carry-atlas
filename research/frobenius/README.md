# B. Frobenius and the two growth rates

[Roadmap](../ROADMAP.md) · [Derivation](two-rates.md) · [Rescaled functions](profiles.md) · [Independent review](../HANDOFF.md)

**Leading term independently confirmed at research level.** On $w_k=1^{2k}2$ with $k=3j+2$ the proposed degree is $9\cdot3^k+3^{j+2}$. Three generations multiply the baseline by 27 but the excess by three.

## A test of the sign

After removing the baseline write the centered discrepancy as $U_k$. At $k=5$ the coefficients at shifts 27 and 81 are both one. At shift 243 of $U_8$ the cube supplies $+1$ from shift 81, the negative ninth power supplies $-1$ from shift 27 and the 27th power has no contribution. The measured sum is zero. Taking all three signs positive would predict 2. Checking shifts strictly below 243 would miss this distinction.

| Record | What it tests |
|---|---|
| [Integer ghosts and sparse expansion](two_rates.py) | Two seeds and the polynomial calculation through weight 136 |
| [Results](two-rates-results.txt) | Direct comparison of helper and word windows |
| [Predicted coefficients](predicted-k11.csv) | 419 nonzero predictions at $k=11$, with zero predicted at every other shift below 13,122 |

Use the [reproduction instructions](two-rates.md#5-finite-checks-and-a-falsifiable-prediction). See the [review of Astra’s proof](astra-review.md). A separate direct calculation checked all 13,122 forecast positions.

## Beyond the first term

- [Next coefficients](next-coefficients.md) gives the second and third terms, the switching fourth term, and a nonlinear correction that explains the first disagreement with the additive operator.
- [Pascal coefficients and the next nonlinear terms](nonlinear.md) gives the exact first error of that correction, the ternary digits of the step index and a comparison below $15q$. See the [direct checks](nonlinear-results.txt).
- [Eliminating the unit as input](unit-elimination.md) derives a third rate of growth, the first failure of the elementary digit substitution, and a full comparison with index-generated weights. The full computation still reconstructs equivalent information. See the [predictor](unit_free.py) and [results](unit-free-results.txt).
- [Single changes](single-change.md) classifies replacing one of the initial ones by 0 or 2. All 112 cases through $k=7$ agreed.
- [Astra's pair classification](astra/two-perturbations/README.md) gives the sharp order range for two substitutions. The [adjacent 20 comparison](adjacent-sign.md) derives the positive ninth power, alternating Pascal coefficients and a digit calculation of the exceptional return.
- [The two Frobenius actions over $\mathbb F_9$](conjugacy.md) recovers both signed operators from one adjacent-word correction. It gives a calibrated conjugacy of the limits, exact finite discrepancies and a connection to an Artin–Schreier equation. See the [direct checks](conjugacy-results.txt) and the [forecast for both families](conjugacy-forecast.txt).
- [Generic conjugacy and partial decoder](vela/conjugacy-lemmas.md) separates the characteristic-three operator algebra and Lucas digit recovery from the signed Witt-word recurrences; Lean assembly remains open.
- [Astra's three-zero classification](astra/three-zeros/README.md) sharpens the pilot ceiling to $466/81$ and obtains both signs at the weight-five return. See the [proof](astra/three-zeros/proof.md) and [checks](astra/three-zeros/checks.txt).
- [Hahn substitution](hahn.md) gives a common change of variable over the algebraic closure. The exact $\mathbb F_9$ obstruction is at degree 15. See the [integer checker](hahn.py) and [log](hahn-results.txt). The [real branch](hahn-real-branch.md) brings the number of continuations through degree 15 over $\mathbb F_{729}$ to 27; the [real degree-123 tests](real123/README.md) select $j=1$ and yield nine continuations. The [nonreal tests](hahn-trace-reduction.md) remain open.
- [Reproduction](next-coefficients.md#reproduction) covers the forecast and the enlarged 32,805-position comparison.

The new results are research proofs awaiting review. No centered results here have been verified in Lean.
