# RR30 · Scope and tests

Base `813ca3a230755ceab122114280c7c08ae98f09ab`. Use all 2,484
minimum supports of [RR29](../rr29/README.md). Work inside the
homogeneous parent compatibility algebra over the ternary field,
with the homogenizer counted as a degree-one variable. The requested
kernels are those from the parent to a projected slice. Also distinguish
the induced kernels from the slice to the opposite chart.

Compute the degree-one multiples of each preceding kernel piece.
Compare with the entire next piece and give explicit polynomials
accounting for the difference. Test whether the sign-dependent line
suffices, and whether common higher generators are needed. Check the
two parent algebras and both signs separately. Use RR29 to cover all
minima, research calculations for concrete generation, and Lean for
the abstract criterion. No new cutoff is sampled.
