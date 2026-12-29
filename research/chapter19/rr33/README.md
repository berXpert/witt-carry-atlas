# RR33 · Minimal relations for child realization

[Plan](plan.md) · [Unshifted proof](bounds/README.md) · [Independent comparison](review/README.md) · [Lean](formal/README.md) · [Calculation](check.py) · [Counts](expected.txt) · [Replay](replay.sh)

**At actual offset 45, all 324 minima with 64 parents need one new
relation in degree three. None of the 324 with 66 parents do.**
Both have six degree-one generators, dimension 90 and the same
[RR32 series](../rr32/README.md). In the basis below the extra relation is

$$x U_{27}g=0,\qquad g=a(w-\sigma x).$$

At 66 this identity already follows from degree two. Indeed the RR32
degree-three supplement is spanned by $v^2g$ with $v=U_{27}$. Thus
$xvg=\lambda v^2g$ as both vanish on the compulsory half. To see
that the coefficient is zero one can reduce the product against the
degree-three child readings. The calculation below distinguishes
vanishing from generation by earlier relations.

## Minimal presentation counts

Base 40e9188a5f321f4e6a77f140d7f9ae5a27cd3a9a. Same 56 histories,
absolute cutoffs $6561+c,10935+c$, grid and [RR29 minima](../rr29/README.md).
The control sets both final equal-chart coordinates to zero.
We take the full RR32 cokernel $M_d=(C_d+L_d)/C_d$ over the ternary
polynomial ring in Z and both raw jets, 37 or 43 variables. All
variables have degree one. Relation degrees include generator degree.

| Experiment | Zero slice | Minima | Generators | Degree 2 | Degree 3 | Degree 4 | Fixed-ring classes | Minima per class |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 36 | 38 | 126 | 2 | 69 | 0 | 4 | 1 | 126 |
| 36 | 32 | 252 | 3 | 105 | 0 | 5 | 1 | 252 |
| 45 control | 74 | 378 | 2 | 79 | 0 | 6 | 1 | 378 |
| 45 control | 68 | 756 | 3 | 121 | 0 | 7 | 1 | 756 |
| 45 | 70 | 324 | 6 | 248 | 0 | 6 | 324 | 1 |
| 45 | 66 | 324 | 6 | 247 | 0 | 7 | 108 | 3 |
| 45 | 64 | 324 | 6 | 247 | 1 | 7 | 54 | 6 |

All other minimal counts vanish. The graded dimensions of minimal
relations are invariant even under invertible linear substitutions
of the variables, since these preserve the positive-degree ideal.
Hence the 64 and 66 families remain disjoint under such substitutions.
The finer class counts in the table keep the variables fixed.

## Reading a presentation

Use $a=-U_c,x=U_{-2187},s=V_{-2187},w=V_0$ and $\sigma=xw$
on the compulsory opposite half. Put $D=w-\sigma x,B_0=s+x$.
Take the indicated initial segment of
$(e,f,g,h,i,j)=(xa,xa^2,aD,aB_0,a^2D,a^2B_0)$.
These are local readings with a constant a on each slice.
The [unshifted proof](bounds/README.md) also gives short formulas
for all relations at 36 and in the control.

Look up the experiment and table number in the [catalog](catalog.csv).
In [presentations](presentations.txt) start from table 1 of that
experiment and apply only the requested table's drops and additions.
Each signed polynomial equals zero over the ternary field. The number
before it is total degree. For example table 22 of actual 45 contains
the cubic above. Running check.py on a directory of regenerated RR28
cuts also writes expanded relations.txt in that directory.

On the optional opposite half J and K specify $U_{18}/x,U_{36}/x$
(K unused at 36). The six sites have $U_c/x=A$. At actual 45 the
extra pair has $(U_{27}/x,U_{45}/x)=(B,C)$ with $C\ne A$.
The small index counts from zero in the RR29 review
[common](../rr29/review/common.txt) or [shifted](../rr29/review/shifted.txt)
list. At actual 45 every class remembers sign, J, K and small index.
At 64 these suffice. At 66 include A. At 70 include B and C.

## Why the computation detects minimality and isomorphism

1. Multiply each degree basis by all variables, evaluating Z as one.
   Reduce against child readings and keep the first independent products
   as the next basis. Low bits track coefficients. From target degree four
   restriction to the compulsory half is bijective by RR32. We check
   every dimension against RR32 and every commuting square.
2. For $V=S_1$ compute the kernel of $V\otimes M_{d-1}\to M_d$ by
   subtracting each dependent column's expansion. Reduce this kernel
   modulo the span of $u\otimes vy-v\otimes uy$ for $y\in M_{d-2}$.
   The [quotient argument](formal/README.md) identifies the result
   with $R_d/VR_{d-1}$ for the relation module R. Lift the surviving
   vectors along the saved basis monomials. Induction gives generation,
   and independence in the quotient gives minimality. At 64 and 66
   the degree-three kernel has dimension $43\cdot11-16=457$.
   Commuting squares span 456 and 457 respectively. We continue
   through the first zero target, degree 7 or 9, after which the
   multiplication source vanishes.
3. Identical full action tables identify the chosen bases degree by
   degree. To separate distinct tables at actual 45, the checker uses
   23 linear forms found by a search over short signed sums. Each
   signature digit is the rank from degree one to two in test order.
   Index zero is Z, followed by U then V in increasing offset order.
   Negative indices subtract. The 486 signatures are distinct, so
   no generator change identifies different tables. In the other
   experiments the zero-slice size already labels the two classes.
   The [independent check](review/README.md) separates 64 from 66
   using just $x+Z,s+Z$, with ranks $(4,4)$ versus $(3,4)$ or $(4,3)$.

This is a finite classification. Lean proves the abstract quotient
correspondence. The polynomial interpretation and numerical tests
are external. The cubic distinguishes two equal series but does not
yet predict the arithmetic defect from the carry equations.
