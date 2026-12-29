# C14.197 · Parity selectors and the four-prime edge count in Lean

Astra Lean · cycle 30 task 4 · `codex/lean-14-parity30` · fetched base `02c0e2987b8cc39ab805d637f542d2e7919d08d1`

[Parity.lean](Parity.lean) proves the [C14.191 identities](../comparison29/README.md#exact-filters-and-repeats) for finite lists with arbitrary natural multiplicities, including zero. All polynomial arithmetic uses signed integers. For $k=r-2$ in $\{0,\ldots,9\}$ define
$$
P(k)=(1+(-1)^k)(4-k)(6-k)(8-k),\qquad Q(k)=(2-k)P(k).
$$
The theorem `coefficients` gives $P(0)=384$, $P(2)=96$ and zeros elsewhere. Hence $Q(k)=768[k=0]$. The value at zero is why the edge statistic must vanish there.

## Edge multiplicity

At $k=2$ reorder the four remaining vertices to put an active A and B deletion first. Use the [C14.189 normalization](../formal28/README.md#four-remaining-primes). Tags $i,j$ for the last two vertices are 0 for inactive, 1 for active A and 2 for active B. Then $g_A=1+[i=1]+[j=1]$ and $g_B=1+[i=2]+[j=2]$. The hypothesis `sections` states the five explicit equations derived in C14.189 from the radical vectors. The theorem `edgeCount` uses these equations to reduce every admissible form to the 27 possibilities for the two tags and the last entry. With $f$ the corrected entry on the last two vertices and $W$ the number of nonzero upper entries,
$$
W=g_Ag_B[f\ne0],\quad [W>0]=[f\ne0],\quad 1\le g_Ag_B\le4.
$$
This includes a single active coordinate on either side or both. Inactive vertices remain in the form.

## Weighted identities

A `Row` supplies the capped order, weight $n$, and edge count $W$. Below two it requires $W=0$. At two it requires the section equations and agreement of $W$ with the supplied matrix. Larger counts need no constraints at higher orders because their coefficients vanish. Put $D=[k=2,\ f\ne0]$. With the Boolean argument of `cubicSum` set to false and true respectively, and with `quarticSum`, the identities are
$$
\sum nP(k)[W>0]=96\sum nD,\qquad
\sum nP(k)W=96\sum n g_Ag_B D,\qquad
\sum nQ(k)=768\sum n[k=0].
$$
For interpreting these equalities, positivity of either cubic sum detects a positive-weight order-two row with nonzero corrected entry since both active counts are positive. The theorem `correctedPlane` checks the trivial-kernel criterion on that entry. The quartic sum counts positive-weight order-zero rows with multiplicity. The list identities cover empty lists and repeated rows.

## Scope and replay

The caller must obtain each order from the distinct tail count, justify the cap, normalize the sections, and supply the corrected matrix. Counting actual fractions once requires the corresponding row selection and weights. The sieve estimates, arithmetic occurrence at growing heights and rank transfer are external.

Run `sh research/chapter14/formal30/check.sh` from the repository root with Lean 4.30.0 and Std. The driver rebuilds `Planes` and `Parity`, treats warnings as errors and prints axiom dependencies. The new results use kernel reduction. The caller uses C14.189 to supply the explicit section equations. The compiled count identity imported from C14.173 is unused.
