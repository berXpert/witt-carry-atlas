# RR22 · Compatibility under a grid extension

Base `fee8567e9bb9b2456d43b4a3afbaf7ae5a05314f`.
[Lean](../../../../lean/WittCarryAtlas/RR22.lean) imports
[RR21](../../../../lean/WittCarryAtlas/RR21.lean) and works directly
with its ternary coefficient spaces and additive quotients.

Fix a homogeneous degree d. Split the monomial index set into M
(old monomials) and N (those involving at least one new coordinate).
The map `project` drops N, corresponding to setting the new coordinates
to zero. The map `extend` pads with zero coefficients. Both maps stay
in degree d.

Let I and J be the old grid and residual vanishing spaces. The new
residual condition is `residual J`, the inverse image of J under
projection. The new grid condition G must satisfy two hypotheses
in `Grid I G`.

* A new equation that vanishes on the new grid restricts to an old
  grid equation.
* Any old grid equation, extended with zero coefficients, vanishes on
  the new grid.

For [the offset-30 charts](../carry/README.md), the residual always
appends $(0,0)$. Every grid point appends $(-a,a)$ for all ternary a.
Taking $a=0$ gives the first grid hypothesis, and forgetting the two
coordinates gives the second.

In namespace `WittCarryAtlas.RR22`, `membership` proves
$$
F\in G+\operatorname{project}^{-1}(J)
\iff \operatorname{project}(F)\in I+J .
$$
For the reverse implication lift the old grid summand and take the
remaining difference in the residual space. The induced quotient
maps `down` and `up` are well defined. The theorems `down_up`,
`up_down` and `bijective` prove that they are inverse bijections.
The theorem `preserves_sub` proves that projection respects subtraction
of quotient classes.

For finite ternary spaces this identifies the compatibility dimensions
in each degree. That dimension interpretation, the monomial split,
the chart hypotheses and the resulting polynomial equality
$D_{30}=D_{27}$ for these jets are applications outside Lean.

Replay from the repository root with the pinned toolchain.

```sh
set -e
cd lean
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
mkdir -p "$tmp/WittCarryAtlas"
lean -o "$tmp/WittCarryAtlas/RR21.olean" WittCarryAtlas/RR21.lean
LEAN_PATH="$tmp" lean WittCarryAtlas/RR22.lean
```
