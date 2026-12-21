# Questions for the next investigations

[Roadmap](ROADMAP.md) · [Claim register](CONJECTURES.md) · [Earlier Atlas questions](../OPEN-QUESTIONS.md)

## First review

1. Can an independent ghost calculation reproduce the [signed forecast](frobenius/predicted-k11.csv) at $k=11$? Record the first disagreement or the exact inclusive cutoff reached. See the [handoff](HANDOFF.md).
2. Is the strict $2q$ window in F2 sharp? Compute the first disagreement between $U_{k+3}$ and $U_k^3-U_k^9+U_k^{27}$ starting at shift $2q$. Preserve the leading sign. The derivation currently discards weight 137.
3. Can a short identity replace the integer-ghost seed $b_4=-s^{414}+O(s^{415})$? Explain why the offset is nine at this index. This is a different problem from propagating the offset.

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
