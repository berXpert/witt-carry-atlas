# 16.11 · Conserved offsets along alternating zero-sign blocks

Base `56840a0d11f89fe912ec392505dcf83515701afa`. Research proof using
the existing Atlas row bounds, with a finite seed certificate. The
[Lean consequence](../../../lean/WittCarryAtlas/Transfer/Gap.lean) assumes
the two recurrences. The polynomial transition below is not yet formalized.

## Result

At a tie let b be the sign with the smaller child order $2d$, where
$d=\operatorname{ord} A$. Denote the larger order by m. Append **0 then b**.
For the seeds below, indefinitely repeat this operation, recalculating b.
The fast sign flips at each step, so a path starting with 01 continues
with 02, 01, 02 and so on. Apply the opposite signs to the negated word.

$$
d'=2d,\qquad m'=m+4d,\qquad 4d'-m'=4d-m.
$$

Hence $d_k=2^k d_0$ and $m_k=4d_k-(4d_0-m_0)$. Two paths starting at
the same depth preserve the **signed** difference of delayed orders.
Their normalized difference tends to zero. Both ratios $m_k/d_k$ approach
four from below. For the first pair, the offsets are 75 and 71.

| Starting word | d | m | m on negative | Signed gap | First block |
|---|---:|---:|---:|---:|---|
| 1222111, 1222211 |54|141|145|4|01|
| 122111111, 122111211 |162|426|411|−15|01|
| 122112211 |162|411|407|−4|02|
| 122211111, 122221111 |162|411|415|4|02|
| 122211212, 122221212 |162|423|433|10|02|

This is a sufficient condition. For example, 10122 has $d=12,m=33$,
but 1012201 has delayed order 78 instead of 81. Its initial precision
bound below is 54, insufficient for the required order 57.
See [all short extensions](../families/README.md) for other choices.

## Notation and precision

Work in $\mathbb F_3[t]$, with $O(r)$ denoting order at least r.
Write $A=U(w)$, $B=U(w0)-A$, $C=\mathrm{auxC}(w)$, the second
coordinate of the difference row, and $R=C-A^3$. Put $E=B+bA^2$,
the delayed child response. We use the [difference identity](../../../lean/WittCarryAtlas/Ternary/Difference.lean),
[unit formulas](../../../lean/WittCarryAtlas/Ternary/UnitResponse.lean)
and [row comparisons](../../../lean/WittCarryAtlas/Ternary/RowAgreement.lean).

Let $G_j$ be wordGhost and $\phi$ substitute $t^3$ for t. Let $W_j$
be an exclusive precision below which $G_{j+2}-\phi G_j$ has coefficients
in $3\mathbb Z_{(3)}$. Use the following computable lower bounds as W,
from rowAgree.initial and rowAgree.shift. Set
$T_{0,1,2}=9,21,27$ respectively and $T_{j+3}=9T_j$.
Write $L_j(0)=3^{j+1}$ and $L_j(\pm1)=T_j$. Then

$$
W_j([])=\min(T_j,3^{j+1}),\quad
W_j(wx)=\min(W_{j+1}(w), L_j(x)d(w)).
$$

In particular $W_{j+2}\ge3W_j$ by induction since each cutoff grows
by at least three in two positions. The first three ghosts reduce to
$A,B,C$ below precisions $\infty,3d,\min(9d,3\operatorname{ord}B)$
respectively, by wordGhost_zero, ghost_one_B_of_van and ghost_two_C_of_van.
Congruences for rational rows here mean coefficientwise differences
in $3\mathbb Z_{(3)}$, even when the two terms separately have denominators.

## Inductive hypotheses

Assume $\operatorname{ord}B=2d$, $2d<m=\operatorname{ord}E<4d$ and

$$
W_1\ge8d,\qquad W_2\ge12d,\qquad R+A^5=O(2d+m+1).
$$

For a starting word it suffices to have $m<3d$ and $W_0>2d+m$
in addition to the two window bounds. Indeed $C=A^3$ through degree
$2d+m$ by row comparison. The [seed replay](check.py) verifies these
stronger initial conditions on both sides of every pair in the table.
Later m can exceed $3d$, so we must propagate the corrected term $R+A^5$.

## First step · the delayed child

Let $z=w0$, $X=A(z)=A+B$ and $Y=B(z)=A^3+R-ABX$.
Thus $X$ has order d and $Y$ has order $3d$. We have
$C(z)=B^3+O(8d)$ because $G_2(z)$ agrees with $G_3(w)$ below $9d$
(the zero digit cost begins there), and $G_3(w)$ agrees with $\phi G_1(w)$
below $8d$. Both reductions are valid at this precision.

For $w'=zb$, $A'=Y-bX^2$ has order $2d$. By A_repeat_sign,

$$
U(zbb)= C(z)-X^2(Y-X^3)-bY^2-X^7-bX^8+bX^2Y^2-X^4Y.
$$

Substituting X and Y through degree $4d+m<8d$ gives

$$
B^3+A^4B-bA^6-bA^5B+A^7-A^2R
= A^4E+E^3-bA^5E-A^2(R+A^5).
$$

Indeed the omitted terms without R have order at least $8d$, and any
remaining R terms have order at least $3d+\operatorname{ord}R>4d+m$,
using $\operatorname{ord}R\ge\min(5d,2d+m+1)$. Only $A^4E$ contributes
at $4d+m$ since $3m>4d+m$. The two child responses differ by a unit
times $(A')^2$, of order $4d$. Thus the other child has order $4d$,
$B'$ has order $4d$, and the new fast sign is $-b$.

## Second step · preserving the precision

The recurrences give $W'_1\ge\min(24,27,21)d$ and
$W'_2\ge\min(36,81,27)d$, sufficient for depth $2d$.
It remains to show $R'+(A')^5=O(8d+m+1)$.

Use the [scalar divided differences](../../../lean/WittCarryAtlas/Ternary/Scalar.lean)
$F_i(c,x)=((c+x)^{3^i}-c^{3^i})/3^i$, $D_j=F_{j+1}-F_j$ and
$\Delta_j(c,x)=D_{j+2}(c,x)-D_j(c,x^3)$.
Here c is the integer lift 0 or ±1. Apply wordGhost_append twice,
retaining the two scalar errors. The old error $G_4(w)-\phi G_2(w)$
vanishes below $12d$ by $W_2$. Thus, below $12d$,

$$
R'\equiv-\Delta_1(0,A)-\Delta_0(b,X).
$$

This uses the same substitution as lift_tripling. Integral lifts can
be chosen freely with the same reduction by carryF_congr. In particular
take the lift of X to be the sum of the lifts of A and B, and replace
the expanded lift by its cube inside D. The new ghost cutoff for C is
$\min(18d,12d)=12d$.

Below scalar degree 12, binomial expansion gives, modulo negligible
coefficients,

$$
\Delta_1(0,x)\equiv x^9/3,\qquad
\Delta_0(b,x)\equiv (520757/3)x^9-bx^{10}-x^{11}.
$$

Combine the fractional terms **before** reduction. Their common $A^9$
coefficient is $520758/3$, divisible by three. In $((A+B)^9-A^9)/3$
only the terms with one or two B factors can occur below $12d$.
Their coefficients 9/3 and 36/3 vanish on reduction. Consequently

$$
R'=bX^{10}+X^{11}+O(12d)=bA^{10}+bA^9E+O(12d).
$$

Finally $A'=-bA^2+O(\min(4d,d+m))$ by $B=-bA^2+E$.
Therefore $R'+(A')^5=O(\min(12d,9d+m))$, strictly beyond $8d+m$.
Since $2d'<m'<4d'$, all hypotheses recur. This completes the induction.

## Replay

Run `python3 research/chapter16/transfer/check.py` from the repository
root. [Results](results.txt) list word, depth, two delays, signed gap,
fast digit and three lower bounds on each side. The two length-nine
pairs ending in 101 are already first iterates of the length-seven pairs.
The scalar coefficient checks use exact rational arithmetic. The finite
certificates and the general induction play separate roles.

[Direct paths](paths.txt) tabulate both child orders with the word, d
and signed gap. Run `python3 research/chapter16/transfer/paths.py 4` for
four returns per path. The recorded file uses the two-return default.
The optional [symbolic replay](expand.py) checks the discarded monomials
for either sign in SymPy. For the ghost cutoffs one can also read them
directly from the difference row: for integral lifts of its first three
coordinates the normalized ghosts have the additional terms
$A^3/3$ at index one and $A^9/9+B^3/3$ at index two. Choose lifts with
the actual vanishing orders by the Atlas lift congruence. These additional
terms are outside the precisions used above. See
[wordGhost_append](../../../lean/WittCarryAtlas/Ternary/WordRows.lean)
and [the scalar cutoff sequence](../../../lean/WittCarryAtlas/Ternary/ScalarTripling.lean).

## The other sign resets the gap permanently within this block tree

There is a stronger conclusion. At each step allow either 01 or 02,
and append its digitwise negative to the opposite word. The path above
is the **only** one retaining a nonzero discrepancy after k blocks.

To prove this, let c now denote either appended sign, put $H=B+cA^2$,
and let $l=\operatorname{ord} H$, either m or $2d$. The first expansion
above applies with c,H,l in place of b,E,m. In the second case at degree
$6d$ the terms $A^4 H$ and $H^3$ have the same nonzero leading coefficient
in the ternary field, so their sum is nonzero. All other terms have
higher order. Thus the delayed sign is always c and the next fast sign
is always $-c$. The new delayed order is $m+4d$ for the original fast
choice, and exactly $6d$ for the other choice.

For clarity the corrected auxiliary bound survives **both** choices.
The same scalar calculation gives $R'=cA^{10}+cA^9H+O(12d)$.
Expand one more term of the fifth power, using $l\ge 2d$:

$$
A'=-cA^2+cAH+O(4d),\qquad
(A')^5=-cA^{10}+5cA^9H+O(12d).
$$

The coefficients 1 and 5 sum to zero modulo three. Hence
$R'+(A')^5=O(12d)$, sufficient since both new delays are strictly
below $8d$. The window conditions are unchanged. This closes induction
for every branch, including those starting at a reset.

At a reset the new offset is $4(2d)-6d=2d$ on both sides.
Subsequent matched choices preserve equality or reset both sides again.
Among the $2^k$ suffixes made of k zero-sign blocks, exactly one has no
reset. Its discrepancy is the initial one. For each $0\le j<k$, exactly
$2^j$ suffixes have their last reset at step j (counting from zero), with
final offset $2^{j+1}d_0$. The earlier j choices are free, the reset
choice is forced, and every later choice is forced. This statement only
concerns this restricted block tree. It says nothing about an arbitrary
continuation such as two consecutive nonzero digits.

[Tree replay](tree.py) independently measures every branch through two
returns on all nine starting pairs. The [counts](tree.txt) give initial
length, number of returns, paired paths and paths still asymmetric.

The Lean declarations `reset_law` and `unique_survivor` verify the abstract
offset calculation with a Boolean choice per block. True means preserve.
False means reset. As with `conserved`, their applicability to actual
words relies on the polynomial argument above.
