# RR21 · Predicting the compatibility defect from Witt carries

[Protocol](plan.md) · [Carry equations](carry/README.md) ·
[Prediction](forecast.txt) · [Independent audit](review/README.md) ·
[Lean](formal/README.md) · [Replay](replay.sh)

Base `04b68cb1bff8db31a2722dd879b0a0328184b9a5`. Protocol `4a69cf3`,
frozen prediction `19c01d3`, transition calculation `208ffb0`.
Use the 56 RR5 silent histories and a common invertible ternary change
of parameter. Cut c retains coefficients through $6561+c$ and $10935+c$.
Keep the grid G at depth 32808 and the other observations R separate.

**The arithmetic equations predict the cost of gluing local readings
at both cuts.** Write $D_c(t)=\sum_{d\ge0}\delta_{c,d}t^d$ for the
dimensions of the compatibility spaces themselves, not their increments.
With c=27 for calibration and c=24 for the held-out projection,
$$
\begin{aligned}
D_{27}&=1+5t+9t^2+8t^3+4t^4+t^5,\\
D_{24}&=1+4t+4t^2+t^3.
\end{aligned}
$$

| Cut 24 degree | Grid | Residual | Cost | Joint dimension |
|---:|---:|---:|---:|---:|
| 0 | 1 | 1 | 1 | 1 |
| 1 | 10 | 9 | 4 | 15 |
| 2 | 53 | 22 | 4 | 71 |
| 3 | 193 | 30 | 1 | 222 |
| 4 | 536 | 32 | 0 | 568 |
| 5 | 1,201 | 32 | 0 | 1,233 |
| 6 | 2,251 | 32 | 0 | 2,283 |

For higher degrees add 32 to the cumulative coefficients of
$(1+t)^2(1+t+t^2)^7$. At 27 the corresponding [RR9](../rr9/README.md)
rule adds 132 from degree six onward and uses eight ternary factors.

## Computing the right side first

Let S be the homogeneous coordinate ring of the ambient projective
space over the ternary field with homogenizer Z. Use the homogeneous
vanishing ideals of the sites $[1:p]$. For $X=G\sqcup R$ the
[compatibility complex](../ASSESSMENT.md) gives
$$
\chi_d=H_X(d)=H_G(d)+H_R(d)-\dim [S/(I_G+I_R)]_d .
$$
Here H counts independent readings of degree at most d. The last term
is the defect. The exact sequence explains why to subtract it. The
following computation determines its size without constructing the
evaluation matrix on X or listing the transformed sites.

1. [Raw integer ghosts and the substitution pivots](carry/README.md)
   give a grid with signs $x,\Delta=U_0-V_6$ and $m=c/3-1$ free
   ternary coordinates. Reducing the independent exponents gives
   the grid product above. The other histories give four charts.
2. In [the predictor](predict.py) pull every coordinate back to a
   tuple of four polynomials. In chart order the parameters are
   $(x,s,D,U_{27})$, $(x,w,U_{27},b)$ with $D=xb$,
   $(x,w,U_{18},U_{27})$, and $(x,e,V_{18},V_{27})$.
   Use $w=V_0$, $D=V_{27}-sxU_{27}$ on mixed histories.
   Delete the last jet entries at 24. The sign variables square to
   one, ternary variables satisfy $v^3=v$, and $b^2=b$. Independent
   interpolation in each variable proves that zero reduced coefficients
   are equivalent to vanishing on the entire chart. Thus the kernel
   in each homogeneous degree, with Z sent to one, is exactly $(I_R)_d$.
3. Substitute the dependent grid coordinates using its linear equations.
   Divide the remainder by $x^2-Z^2,\Delta^2-Z^2$ and the free
   coordinate equations $z^3-zZ^2$. These homogeneous relations generate
   $I_G$ by the same interpolation argument. Only the linear equations
   and the delta quadratic can survive on R. Multiply their chart
   restrictions by residual monomials through degrees $d-1,d-2$
   respectively. Their span K is the image of $(I_G)_d$ modulo $I_R$.
4. Reduce residual monomials against K, keeping independent remainders.
   These are a basis of the ideal-sum quotient. The algorithm first
   builds a residual basis in sorted factor order. A dependent prefix
   can be replaced by earlier monomials, still earlier after multiplying
   and sorting, so pruning its extensions is exact. Multiplication by Z
   retains previous K vectors. Stabilization of the residual span for
   one step implies closure under every coordinate. Once K also fills
   that span, all later costs vanish.

These operations use small coefficient eliminations. The two runs
test 7,383 and 2,070 candidates respectively. No fitted residual
rank, projected point list or pooled dimension enters the prediction.

## Why a ternary product misses two terms

The following refinement was derived **after** freezing the forecasts.
The [basis lists](forecast.txt) at 24 are precisely
$$
\{1,Z\}\cdot\{1,U_0,U_9,U_{18},U_{18}^2\}.
$$
At 27 multiply this list by $\{1,U_{27},U_{27}^2\}$ and remove
$U_0U_{27}^2$ and its Z multiple. Consequently
$$
\boxed{D_{27}=(1+t+t^2)D_{24}-t^3(1+t).}
$$
This compares chosen monomial bases. It does not require a tensor
product decomposition of the coordinate rings.

Here is an explicit carry relation explaining the missing cubic.
Write $u=U_{27}$, $T=V_{27}+V_9-u$. On the four residual charts
$$
U_0u^2=w\big(2u^2-T(T-x)+U_9u\big)+x(U_9+V_9)U_0 .
$$
On the zero-w mixed chart both sides vanish. On the equal nonzero
chart $T=xb$, so $T(T-x)=0$. On the opposite nonzero chart $T=u$
and $U_9=-x$. On the special chart $u=-x$ and $U_9+V_9=x$.
The factors w and x on R lift to the grid equations $V_0$ and
$V_3+x$. Thus the cubic lies in the ideal sum. The [transition check](transition.py)
verifies the identity symbolically and compares both complete bases.

## Independent test and limits

The [audit](review/README.md) projected the saved RR8 census after
the freeze. Direct evaluation on 8,748 grid and 32 residual sites
matched every predicted dimension through six. A second check verified
the actual quotient basis in every tested degree. This is a new cutoff
of the same histories, with shared raw inputs.

Of 244,944 trials, requiring a reading to descend to the 8,780 sites
costs 236,164 dimensions. Four sites merge depths 32832 and 32856
and each admits both leading trits. Even when the gluing cost vanishes,
these targets cannot descend. The word Euler characteristic of RR1
and the compatibility characteristic here measure different things.

[Lean](formal/README.md) proves exactness of the abstract quotient
sequence. The chart derivation and computations remain finite research
results. This settles the prediction problem for two related cuts.
Extending it to new carry strata or a uniform family is open.

Run `bash research/chapter19/rr21/replay.sh` from the repository root.
