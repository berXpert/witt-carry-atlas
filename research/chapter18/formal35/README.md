# Cycle 35 · Swapped blocks and the powers basis

Base `e6419552126ddee2522d81a361bdd2993674d310` on `codex/lean-18-basis35`.
[The Lean module](../../../lean/WittCarryAtlas/Binomial/Basis35.lean)
checks the algebra of the independent choices in
[cycle 34](../cost34/coverage.md) in the same quotient
$J_m=\mathbf F_3[x]/(x^{m+1})$ as Shear34, for every $m\ge0$.

Write $a=1-\ell x$, $b=1+\ell x$, $R=b/a$.
For $\ell\ne0$, `pair_formulas` identifies the two elementary shears
with the indicated pairs of T steps when $X_0=\ell$ and $Y_0=0$.
The following block calculation uses their explicit linear formulas.

* `copy_formula` and `height_formula` compute one copy and two copies.
  The trit $-1$ swaps both copies. A single positive shear separates
  adjacent heights, with none after the last.
* `swapped` compares any list of trits against a list of zeros of equal
  length. It preserves the second output and adds
  $x A Y (R-R^{-1})\sum_i c_i R^i$ to the first, by `value_sum`.
  Here $Y$ is the second input and $A$ the first diagonal product.
  `unit_diag` shows $A$ is a unit. `variation` also allows translating
  the first input by $z$, adding another $Az$ to the first output.
  `factor` gives $ab\,x(R-R^{-1})=\ell x^2$ exactly.
* For $\ell\ne0$, `generates` recovers $\ell x$ from the nilpotent
  $v=R-1$ using $\ell x=v\ell x-v$. Thus $R$ generates the quotient.
  `powers`, `powers_gen` and `powers_dim` give a power basis of size
  $m+1$. In particular `value_bijective` shows that every element of
  $J_m$ has a unique trit vector of length $m+1$ in this basis.
  For $r$ positive heights take $m=r-1$ in this last result.

The formalization stops before transporting this bijection across
different truncation levels and multiplying by the order-three factor
to prescribe individual slots. It does not certify the low-slot table,
compile whole blocks to pair lists, or prove the final coverage bound.

## Replay

Run from the repository root with the pinned Lean dependencies installed.

```sh
cd lean
lake build WittCarryAtlas.Binomial.Basis35
lake env lean ../research/chapter18/formal35/Audit.lean
```

The targeted build passed. The [audit](Audit.lean) printed only
`propext`, `Classical.choice` and `Quot.sound` for all 33 public declarations.
