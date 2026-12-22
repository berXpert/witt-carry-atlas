# Questions for the next investigations

[Roadmap](ROADMAP.md) · [Claim register](CONJECTURES.md) · [Earlier Atlas questions](../OPEN-QUESTIONS.md)

## After the Frobenius review

The [direct check](frobenius/astra-review.md) reproduced the $k=11$ forecast. The [signed correction](frobenius/next-coefficients.md) identifies the first linear error, and Astra's degree-54 seed removes the need for the larger seed to prove the leading law.

1. The [third rate](frobenius/unit-elimination.md) explains the first obstruction to a Pascal shortcut. Can the full $15q$ comparison use a short digit formula without reconstructing the all-ones information? The [calibrated conjugacy](frobenius/conjugacy.md) relates the limiting profiles. Can one derive the adjacent seed from the original one using the word equations?
2. [Two changes](frobenius/astra/two-perturbations/README.md) give at most $6q$. For three zero output constants (ordered changes 200), does the [adjacent 20 return](frobenius/adjacent-sign.md) still apply at weight five? What determines the sign?
3. Do the odd-prefix and double-zero families agree beyond the leading term after the index shift and cubing?

## After extracting the signed operators

- The [forced substitution series](frobenius/conjugacy.md) accumulates at degree two. In a Hahn series field over $\mathbb F_9$, which of the three boundary choices $-1+\lambda\iota$ extend, and is a larger coefficient field needed?
- Can an independent calculation at $k=14$ check the [two forecast coefficients and streams](frobenius/conjugacy-forecast.txt)? Record the strict endpoints and the first disagreement if one occurs.

## Next comparisons

- **Geometry** — Classify words $1^a2\,1^b2$ for which $d_1=d_0$. Determine which departures are detectable from $a,b$ modulo three.
- **Frobenius** — How do the fixed-point orders of $C-A^3$ and $B-A^3$ differ on the same family? Record which coordinate is being compared.
- **Missing powers** — Can reachability impose additional conditions on the Taylor coefficients of $\bar A$ at $z=1$? Reflection alone allows arbitrary orders there.
- **Arithmetic** — How much of the limiting function suffices to recover each ternary digit of the index? Is there a finite-word operation realizing addition of the recovered parameters?
- **Topology** — For fixed $(d,e)$, which extra contacts distinguish the two unit continuations? Start with the signed pair of contact orders before looking for stronger invariants.

## After the operator comparison

- **Intrinsic coefficient test** — For repeated applications of the [45-digit suffix](arithmetic/projective-blocks.md), is there a normalization of genuine Witt coefficients whose fourth iterate has the signed law $1-F+F^2$? An encoding of the order ratio alone cannot establish this. The coefficient of $F^2$ separates this candidate from $1-F$ even though the periods coincide.
- **Short words** — How does the minimum number of forward A/B labels needed to match the silver map modulo $3^n$ grow? The [search](arithmetic/operator_bridge.py) minimizes the label count for its two fixed generators. Changing either generator or optimizing actual digit count is a separate problem.
- **Joint precision** — Which real limit points besides [the fixed point of A](arithmetic/projective-blocks.md#4-simultaneous-real-convergence-and-ternary-cycling) admit arbitrary ternary projective precision with admissible words?
