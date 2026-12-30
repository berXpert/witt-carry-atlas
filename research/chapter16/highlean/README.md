# Which branch passes degree 14r?

[Cycle 26](../windowslean/README.md) derives the word-level exchange and
depth recursion from explicit numeric conditions. The earlier abstract
series argument follows.

Base `5caaa32333417d2be7aa7201d071ede90aa3507f`. This formalizes
the arithmetic of [the high-branch exchange](../exchange7/README.md)
in the [ternary series model](../descentlean/README.md) using Lean
4.30 and Std. The paper calls the descending response F. Lean uses D
because F denotes the ternary field in these modules.

## The correction

Start with $a,f$ of orders $r,2r$ and put $\beta=[t^{2r}]f$.
For either nonzero sign $b$, let $x=a+f$ and $S=j-bx^2$.
[Correction.lean](../../../lean/WittCarryAtlas/High16/Correction.lean)
uses the parent window to derive the leading term $-bt^{2r}$ of S.

The hypothesis `Scalar` records the integral information needed in
each degree $i\le 10r$. It supplies integers $A_i,X_i$ congruent
modulo nine and the residue formula

$$
R_i\equiv [t^i](b x^{10})-(A_i+520757 X_i)/3\pmod 3.
$$

In the application the integers are the two lifted ninth-power
coefficients. The theorem `ninth` proves that the numerator is
divisible by nine, so the divided term vanishes modulo three.
The theorem `cancel` proves that R has leading coefficient b at
degree $10r$ and that $R+S^5$ vanishes through that degree.

## Repetition and exchange

[Transfer.lean](../../../lean/WittCarryAtlas/High16/Transfer.lean)
takes $E=H-bS^2$. Assuming the parent repeat expansion through
$6r$, the earlier descent theorem gives E coefficient $-\beta-b$
there and vanishing below. This proves that $S,H$ have orders
$2r,4r$ and the new delayed sign is b.

The second repeat expansion is assumed through $14r$,

$$
D=S^4 E+E^3+b S^5 E-S^2(R+S^5).
$$

The theorem `transfer` eliminates every term except $S^4E$ through
that cutoff without assuming a finite order for E. With the new
window and the [companion branch hypotheses](../companionlean/README.md),
`signed_heads` proves

$$
D=(-\beta-b)t^{14r}+O(t^{14r+1}),\qquad
G=(-\beta+b)t^{14r}+O(t^{14r+1}).
$$

For finite response orders, `exchange` shows the descending response
exceeds $14r$ exactly for $b=-\beta$ and the companion exceeds it
exactly for $b=\beta$. In either case the other order is exactly
$14r$. No equality of the larger orders is asserted.

Deriving the two windows, scalar input, branch comparisons and repeat
expansions from Witt polynomials remains outside this proof.
