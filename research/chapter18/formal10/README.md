# Cycle 10 · The differential test in a changed parameter

[Lean module](../../../lean/WittCarryAtlas/Binomial/Differential18.lean) · [Audit](Audit.lean) · [Seven-input rule](../source9/differential.md) · [Parent law](../formal8/README.md)

Base `0fe2294786c639faedcc27391ef48c581d814ca4`. Lean 4.30.0.

## Two ways to test the same bit

Take a safe unit-ending ternary parent of orders $(36k,54k)$ and append
either nonzero digit. Use $g=s(A+B)$ and $E=sB-A^2$ for the child,
with $s$ the first coefficient of its second response $B$. The
parent discrepancy law gives $E+g^2=sA_{\rm parent}^3$ below $144k$.
Differentiation in characteristic three yields

$$
E'=gg'\pmod{t^{144k-1}},\qquad \operatorname{ord}g=54k.
$$

Thus for $54k+m+1\le144k$, the derivative of $E$ vanishes below
$54k+m$ exactly when the derivative of $g$ vanishes below $m$.
No sparse support is needed for this statement.

At $k=9$, $m=758$, the [differential bit](../source9/differential.md)
is zero exactly when any of the following holds.

- $E'$ vanishes through 1243.
- $g'$ vanishes through 757.
- $E$ agrees with a cube through 1244.
- $g$ agrees with a cube through 758.

The comparisons still hold after any common polynomial substitution
of order one, with the trigger and orientation recomputed on the
changed child. The theorem applies to genuine Witt responses under
the stated parent hypotheses.

## Why the bit is intrinsic

For every ternary polynomial $p$, the first index of a nonzero term
outside the multiples of three is $1+\operatorname{ord}p'$ when
$p'\ne0$. If $p'$ vanishes below $n$, contracting $p$ by a factor of
three gives an explicit cube root modulo $t^{n+1}$. The converse
follows by differentiation. These tests also cover zero polynomials.

For $\operatorname{ord} f=1$, composition preserves order and
$f'$ has order zero. The chain rule proves
$\operatorname{ord}(p\circ f)'=\operatorname{ord}p'$, including
infinity. The formal statements use polynomials over $\mathbb F_3$.

## What the decoder theorem assumes

The measured rule returns $s$ when the bit is one or when
$g_{648}=-g_{486}$ and $g_{702}=E_{1134}=E_{1188}=0$. Otherwise
it returns $-s$. Assume that through 702 the support of $g$ lies
in $\{486,648,702\}$ and through 1188 that of $E$ lies in
$\{1134,1188\}$. Lean proves this rule is invariant. If the rule
returns the true digit $b$ in the original parameter, the transformed
readings also recover $b$ and the original parent coefficient
$B_{{\rm parent},648}=b+s g_{648}$.

The digit hypothesis is explicit. The support census, correctness of
the fitted rule on the full population, safety classification and
optimal measurement costs are outside this formalization.

## Replay

From `lean/` run

```sh
lake build WittCarryAtlas.Binomial.Differential18
lake env lean ../research/chapter18/formal10/Audit.lean
```

In `WittCarryAtlas.Binomial.Differential18`, the general results are
`order_comp`, `derivative_order`, `nonmultiple`, `first_index` and
`cube_iff`. The word results are `child_diff`, `child_depth`, `shift`,
`at486` and `cubes486`. The rule results are `Early.invariant` and
`transfer`. The targeted build passed. All twelve declarations
reported exactly `[propext, Classical.choice, Quot.sound]`.
