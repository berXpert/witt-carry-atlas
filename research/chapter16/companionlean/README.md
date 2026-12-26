# Signed separation and the exchange test

Base `7b9946ce83b0b613c9a3db60620f82f1947c34b9`. This extends
the [ternary series model](../descentlean/README.md) to the
[companion calculation](../origin/README.md). Lean names the descending
response $D$, its equal-order sibling $P$, and the sibling after
appending zero $G$.

## Inputs and signed coefficient

[Signed.lean](../../../lean/WittCarryAtlas/Companion16/Signed.lean)
uses the previous `Stem` and `Window` hypotheses. Write $a,f$ for
the two stem responses of orders $m,2m$, with leading coefficients
$\alpha,\beta$. In particular $x=a+f$ and $x^3-j$ agrees with
$afx$ through degree $4m$. The new `Branches` assumptions are

$$
P-D=\beta j^2,\qquad G-P=-\beta(x^3)^2
\qquad\text{through degree }7m.
$$

The theorem `square_diff` expands the difference of squares by
the Cauchy product. Each of $(j-x^3)j$ and $x^3(j-x^3)$ contributes
at degree $7m$. The theorem `signed` combines them with the two
branch assumptions and proves

$$
G-D=\alpha t^{7m}+O(t^{7m+1}).
$$

The branch approximations and the window inputs remain assumptions.
Deriving them from the actual Witt identities is separate.

## What the two depths can do

[Depth.lean](../../../lean/WittCarryAtlas/Companion16/Depth.lean)
assumes both responses have finite orders $d,g$. If either is below
$7m$ they coincide. If either is above $7m$ the other equals $7m$.
In particular $g\ge9m$ forces $d=7m$.

When $d\ge7m$, set $r=\alpha [t^{7m}]D$. Multiplication by $\alpha$
is also division by $\alpha$ in the ternary field. The theorem
`Separation.test` proves the following equivalences.

| Residue | Descending order | Companion order |
|---|---|---|
| $0$ | Above $7m$ | $7m$ |
| $-1$ | $7m$ | Above $7m$ |
| $1$ | $7m$ | $7m$ |

The theorem `exchange` compares any two such stems at their respective
boundaries. The two strict-above flags swap exactly when $r+r'=-1$.
This covers the case with neither flag set. It does not assert that
a particular transformation pairs the stems or that the larger
orders agree.

## Abstract branch iteration

[Tree.lean](../../../lean/WittCarryAtlas/Companion16/Tree.lean) studies
the arithmetic transformations

$$
(r,d,g)\mapsto (2r,8r+d,14r)
\quad\text{or}\quad (2r,14r,8r+g).
$$

The theorem `tree_swap` exchanges the two depths along any finite
path by swapping the initial pair and complementing every branch
choice. The scale after $k$ steps is $2^k r$. Using signed integers
for deficits, the first branch preserves $8r-d$ exactly and resets
the second deficit to $2r$. The other branch preserves $8r-g$ and
resets the first to $2r$. The theorems `repeat_fast` and
`repeat_slow` iterate the preserved coordinate. For a positive
initial scale, strict bounds below eight times the scale on both
depths persist along every path.

This is an abstract recursion. Applying it to actual words requires
establishing the branch formulas along the chosen path.
