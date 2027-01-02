# Astra Lean review of the degree-123 constant test

**Status.** Mathematical review and exhaustive constant-field controls. No Lean build or new formal theorem. The following implication takes the three computed readouts as inputs.

Let $F$ denote coefficient cubing and let $d^3=d+1$. The cubic has no root in the prime field, hence is irreducible. The conjugates are $d,d+1,d+2$. Summing them and their squares gives
$$
\mathrm{Tr}_{27/3}(a+bd+cd^2)=-c.
$$
On this subfield the trace from the field of 729 elements is twice that value. For the reported $U,V,W$, the coefficient of $d^2$ in $C_j=U+jV+j^2W$ is $1+2j$. Thus the two traces are $j-1$ and $1-j$. For each field, $F-I$ has a three-element kernel and its image lies in the trace kernel by telescoping. The displayed trace evaluations prove surjectivity of the trace, so the two spaces coincide by dimension.

Only $j=1$ passes. Substitution gives $C_1=1$, so the solutions are $x=d+t$ for $t\in\mathbb F_3$. For each earlier choice $d'=d+s$, the same calculation gives all $x=d'+t$. The nine **normalized** pairs have three coefficient-Frobenius orbits indexed by $x-d'$. This statement concerns the normalized equation. Cubing coefficients also changes the sign of the external square root of $-1$ in the original substitution. Full Hahn cubing additionally scales exponents.

## Formalization boundary

A first Lean lemma can assume the displayed readout triples and prove the trace tests and root counts. The January 1 Family 389 jet argument specializes to kernel dimensions $1,2,3,3,\ldots$ for powers of $F-I$ at field degrees 3 and 6. Only the first dimension is needed here. Nilpotence on positive truncated integral jets does not supply the general Hahn support or tail arguments. Further proof obligations include signed limiting-seed comparisons, boundary linearization, truncation and the actual extracted coefficients. No geometric weight-monodromy assumptions or all-orders recurrence follow from this calculation.

Run `python3 lean-controls.py` to check the image, kernel sizes through power four, all conjugate root sets and normalized orbit counts by enumeration in both fields. This standalone check uses $i^2=-1$ and $i^3=-i$. The quadratic is irreducible over the field of 27 elements because its multiplicative group has order 26.
