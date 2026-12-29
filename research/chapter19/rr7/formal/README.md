# RR7 · Cancellation and triangular lifting in Lean

Base `e02749d102b709394038424bce61d38ccfeb5df5`.
[Lean module](../../../../lean/WittCarryAtlas/RR7.lean) ·
[RR6 parameter calculation](../../rr6/review/README.md)

Namespace `WittCarryAtlas.RR7` works over the ternary field. It separates
two algebraic steps from the support and census arguments.

## Finite motion

On the even mixed branch write
$(a,b,q,c)=(A_{6588},B_{10962},B_{10986},B_{10992})$.
RR6 gives the translations
$$
(a,b,c)\mapsto(a+xt,b+st,c+qt),\qquad t=2\beta+\alpha^2,
$$
with q fixed. Theorem `parameter` realizes each t by choosing
$\alpha=0$, $\beta=2t$. Theorems `joint_motion` and `b_motion`
give invariance of $D=b-sxa$ and $K=c-sqb$. In fact each describes
its entire two-coordinate orbit for fixed labels. Theorems
`joint_orbit` and `b_orbit` give both directions of these tests.

Theorem `odd` compares the two orientation formulas. Theorem `even`
compares the two branch tests and the recovered trits given
$q\ne0$ and $D=-sqK$. That compatibility relation requires the
arithmetic input and does not follow from translation invariance.

## Normalized A reading

Theorem `normalize` eliminates a pivot of value r by taking the edit
coefficient $xr$ when the pivot multiplier is $2x$. For the normalized
reading Y at 6786 and raw reading Z at 7064, `deep_split` verifies
$$
-s(Y+(1-Y^2)Z)=
\begin{cases}
-xs & Y=x,\\
xs & Y=-x,\\
-sZ & Y=0.
\end{cases}
$$
Theorem `deep_unit` gives a nonzero result for nonzero s and Z.
The identification of these cases with the word heads uses the
[arithmetic review](../review/check.py).

## Infinite triangular lift

For the A calculation write offsets from 6561. A relative unit
edit at order k gives three candidate offsets $27k-27$, $153+9k$
and $503+k$. Theorem `pivot_order` orders them for $k\ge2$.
At $k=10$ the first two tie at 243. Theorem `pivot_cancel` gives
cancellation for contributions $2xc$ and $2(-x)c$. For $k\ge44$,
`tail_bounds` checks that all seven competing valuation bounds are
strictly greater than $503+k$.

Index the successive edits starting at order 44 by $n=0,1,\ldots$
and the corresponding output coefficients starting at offset 547
by the same n. With lower edits fixed, suppose the resulting map F
obeys the following law for any edit sequences p and q agreeing at
all indices below n.
$$
 F(p)_n=F(q)_n+u(p_n-q_n).
$$
Theorem `tail_lift` proves existence and uniqueness of an infinite
edit sequence producing **any** prescribed output tail when
$u=2A_{7064}$ and $A_{7064}\ne0$. The proof constructs finite
corrections, takes each stabilized edit, and uses the displayed law
to verify every output. Uniqueness concerns the tail with the
earlier edits held fixed.

The formal results assume the stated motion laws. The identification
of F with series substitution, support bounds, equality through
offset 546, and the arithmetic witnesses remain external.

Replay from the repository root with the pinned toolchain and Std.

```sh
(cd lean && lean WittCarryAtlas/RR7.lean)
```
