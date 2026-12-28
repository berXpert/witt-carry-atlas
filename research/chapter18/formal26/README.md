# Cycle 26 · first possible change and cancellation

Base `845d5a44c4693904056ab528fea970b91a3f38d5` on
`codex/lean-18-lift26`. [Lift26.lean](../../../lean/WittCarryAtlas/Binomial/Lift26.lean)
extends the [quadratic calculation](../formal25/README.md) to every
positive h. The proof uses ternary polynomials. No word hypotheses,
support pattern or upper bound on h are required.

## Which terms reach the first slot?

Write f = X + c X^(h+1) + O(X^(h+2)). The coefficient c can be zero.
Theorem `elementary` specializes this to the exact two-term parameter.
For each positive exponent i in the support of p, write i = kᵢ mᵢ
where kᵢ is the largest power of three dividing i. Define

    L = min (i + h kᵢ)
    W = sum of mᵢ p[i] over all i attaining L.

Constants contribute nothing. Theorem `minimum` guarantees an attaining
index when there is positive support. The other results accept any
certified lower bound L, with W zero when no exponent reaches it.

Theorem `monomial` first computes the coefficient of f^i − X^i at
i + h kᵢ. Induction on mᵢ gives mᵢ c before applying Frobenius.
Raising to kᵢ multiplies degrees and fixes coefficients. Summing gives
the following statements about p(f) − p.

* `invariant` proves vanishing strictly below L.
* `law` gives coefficient W c at L.
* `cancellation` proves vanishing through L inclusive exactly if W = 0
  or c = 0. When neither vanishes, `first` proves exact order L.
* `unique_weight` excludes W = 0 for a unique positive minimizer.

For p = X³ + X⁵ and h = 1 both terms reach degree six. Theorem `tied`
checks contributions c and −c and vanishing through six inclusive.
A zero weight gives no prediction for the first later nonzero term.

## One parameter shared by two observations

For two polynomials with certified lower bounds and weights A,B,
suppose A ≠ 0. Theorem `joint` says the two specified coefficient
changes a,b at those bounds are possible under one elementary
substitution exactly when B a = A b. The choice is c = a/A.
Thus the two tests can restrict the same parameter even if their
degrees differ. This criterion addresses only those coefficients.
It supplies no existence result for matching the remaining equations,
realizing the jets by words or classifying the parameter orbit.

## Replay from the repository root

```sh
cd lean
lake build WittCarryAtlas.Binomial.Lift26
lake env lean ../research/chapter18/formal26/Audit.lean
```

The targeted build passed. All 16 audited declarations used only
propext, Classical.choice and Quot.sound.
