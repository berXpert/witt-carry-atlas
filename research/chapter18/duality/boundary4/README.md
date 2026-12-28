# D4 · When no cube multiplier can replace the old one

Base `b14612eed364c772da6818fade787834ab8d18c2`,
`codex/astra-18-dual4`. [Window proof and forecasts](prediction.md)
committed as `8368633` before replay. All precisions exclude the endpoint.

For the [D3 controls](../boundary3/README.md) take w = `21111212211`
or `021111212211`. Use X = A(w21), V = B(w21), T = A(w212).
Write $X_0$ for the part of X supported on multiples of three, including
zero. Over the ternary field these are exactly the cube monomials.
Let $4374\le N\le5022$ and synchronize the X cut at $K=N-1458$.

**Classification.** For each word, all cube multipliers M satisfying
$[\Delta T]_N=M[\Delta X]_K$ on the D3 correction image are

$$
 M\equiv -X_0+2t^{2187}\pmod{t^{N-2674}}
 \qquad (N\le4868).
$$

All later cube coefficients are arbitrary. For $N\ge4869$ in this
window there is no solution. The two words have a common multiplier
exactly for $N\le4867$. Each statement uses the word parameter and
the given omissions. In particular **every D3 cut** admits $-X_0$,
including the cuts where $-p^3$ fails.

## Response formulas and omissions

Use [the pre-replay window proof](prediction.md#proof-of-the-comparison-window-before-replay).
It extends the comparison on actual words to X below 3564, V and T
below 5022. It uses the auxiliary terms at rows 11 and 12, the
seventh power in Z and two additional terms in V. The longer cuts
use the full input jets, with the earlier responses retained.

Let p = A(w), q = B(w), $Y=q+p^2$, Z = B(w2). Omit from q a
polynomial D supported on $\{1458,1461,\ldots,1941\}$. Keep p and
all earlier rows fixed in those formulas and take corrected minus
omitted differences. Only the corrected evaluation is identified
with arithmetic word data.

The [sparse support](../../support/README.md) and the sign $q_{972}=1$
give $q-p^2=O(t^{1134})$. Thus
$\Delta Z=p^2(q-p^2)D+p^2D^2$ vanishes below 3564. Consequently

$$
 \Delta X=YD+D^2,\qquad \Delta V=D^3+Y^3D,\qquad
 \Delta T=\Delta V-X\Delta X-(\Delta X)^2
$$

at the respective cuts. Indeed the fourth power terms involving
$D^3Y$ or $D^4$ start at or above 5346, as do the changes in
$Y^5$ and $Y^2Z^2$. Squaring X gains the needed 1458. These
identities include raw cube contributions. For example the change
in V for $D=t^{1461}$ starts at (4377,2), whereas the single
$t^{1458}$ omission gives no V change below 5022 in either control
by direct evaluation. All V changes here are cubes.

Write $[\ ]$ for projection modulo cubes. D3 gives the first
noncube terms of Y and X as (1216,2) and (2431,1). Thus
$XD^2$ has no noncube below $2431+2916=5347$.
In $(\Delta X)^2$ the term $Y^2D^2$ has no noncube below
$972+1216+2916=5104$, and $YD^3,D^4$ start even later. Hence

$$
 [\Delta X]_K=[YD]_K,\qquad [\Delta T]_N=[-XYD]_N.
$$

This proves linearity on classes throughout the enlarged range.

## Solving all the multiplier equations

Let P discard cube slots. Define $a=P(t^{1458}Y)$ and
$b=P(-t^{1458}XY)$, beginning at (2674,2) and (4132,1).
For a nonzero cube multiplier the first output degree on a is
$2674+\operatorname{ord}M$ if retained, since the leading
product is a noncube. Matching b forces order 1458. This also
makes multiplication well-defined across the precision change
on arbitrary quotient representatives. Each further basis column
of the correction image is the corresponding shift of (a,b) by
a multiple of three, so the first column suffices.

In residue class one modulo three, successively read the equations
$b_{2674+j}=(Ma)_{2674+j}$ for j = 0,3,6,… with $2674+j<N$.
The new unknown $M_j$ has coefficient 2 and all other terms are
known. This proves uniqueness below $N-2674$. A later coefficient
cannot affect any earlier slot. Residue class two supplies the
remaining consistency conditions.

Begin with $M=-X_0$. The residual is
$e=b+X_0a=-P(t^{1458}(X-X_0)Y)$.
It starts at $1458+2431+972=4861$ with coefficient 1. Only
$t^{2187}$ can supply the next correction, with coefficient 2.
Here are the local rows for checking the repair. Columns omit
multiples of three. Each second row gives the correction to Ma.

| Prefix and row | 4861 | 4862 | 4864 | 4865 | 4867 | 4868 |
|---|---:|---:|---:|---:|---:|---:|
| None, e | 1 | 2 | 0 | 2 | 2 | 0 |
| None, $2t^{2187}a$ | 1 | 2 | 0 | 2 | 2 | 2 |
| One zero, e | 1 | 1 | 0 | 0 | 2 | 1 |
| One zero, $2t^{2187}a$ | 1 | 1 | 0 | 0 | 2 | 2 |

The forecast that 4862 would obstruct at least one control failed.
The residual there is $X_{2432}+Y_{1217}$, zero in both cases.
The repaired residual first occurs at 4868 with coefficients 1 and
2 respectively. This is a residue-two equation. Matching through
4867 has already forced all multiplier slots through 2193, and
2196 can act only from 4870. This proves the individual cutoff.
For the common cutoff the two repaired multipliers first differ
at 2193, by 1 in the order unprefixed minus prefixed. That coefficient
is forced from degree $2674+2193=4867$.

## Why triangular recovery still works

A basis direction at j begins in the two classes at j+1216 and
j+2674 respectively. At synchronized cuts the same directions
are visible, with distinct first positions. Recover their coefficients
in increasing order from X, subtracting all earlier contributions
and dividing by 2. Substitution into the T rows gives linear recovery
at every cut, of rank $\min(162,\lceil(N-4132)/3\rceil)$.
Thus the obstruction concerns representation by one cube multiplier.
On the dual side, polar multiplication by M modulo regular forms
implements the pullback when such an M exists. After the obstruction,
transposing the triangular procedure still recovers every reading
on the correction image.

## Replay and scope

Run from the repository root using standard Python.

```sh
python3 research/chapter18/duality/boundary4/check.py | diff -u research/chapter18/duality/boundary4/expected.txt -
```

[Code](check.py) · [Output](expected.txt). The replay runs the earlier
scalar certificate, checks every corrected slot against integer ghosts,
and reconstructs four monomial omissions and a mixed omission per
word. It tests the projected shift relation on all 162 columns and
the residual cutoff on all 649 precisions. The word coefficients in
the table are finite evidence. The window and classification arguments
are paper proofs using the cited results. No later noncube change of V,
other word families, or new Lean verification is asserted.
