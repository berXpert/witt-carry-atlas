# RR36 · Simultaneous transport on a grid and a selected support

Base `a8d81707f22e288910940fcd01d8039140fcbb12`.
[Lean source](../../../../lean/WittCarryAtlas/RR36.lean) ·
[RR35 transport](../../rr35/formal/README.md)

## Formal statement

Take the reversible RR35 changes between two selected charts.
These fix Z and use one linear substitution L for the pullback of
all variables, with inverse R. Let G be a separate set of grid sites
with evaluation E of linear forms. Suppose a surjection $f:G\to G$
satisfies $E(Lu)(g)=E(u)(f(g))$ for every linear form u and grid
site g. The map on grid sites need not be the selected-site map.

Theorem `WittCarryAtlas.RR36.grid_equivalence` gives both conclusions
for the same substitution.

* L and R each preserve and reflect vanishing of every homogeneous
  expression on the grid, in every degree.
* The selected reading quotients are isomorphic in every degree.
  Their variable actions intertwine under L, with $LZ=Z$.

The type `Form V n` uses zero in each degree, one in degree zero,
subtraction at equal degrees and multiplication by a linear form.
Theorem `Form.evaluate` extends covariance from variables to these
expressions by induction. Surjectivity makes vanishing after
pullback equivalent to vanishing before pullback. Replacing an
expression first by R and then by L returns the original expression
by `Form.cancel`, giving the inverse test as well. The module part
follows from `RR35.Change.equivalence`.

In the intended finite-dimensional ternary interpretation, every
homogeneous polynomial has such an expression. Build each monomial
from one, then use differences and negation for its coefficients
and sums. Grid vanishing is evaluated at all sites with Z set to one.
The passage from polynomial syntax to the homogeneous vanishing
ideal, the concrete substitutions, the RR32 generation hypothesis
and the orbit counts remain external to the Lean proof.

## Replay from the repository root

```sh
(
set -e
cd lean
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
mkdir "$tmp/WittCarryAtlas"
export LEAN_PATH="$tmp"
for mod in RR21 RR32 RR35; do lean -o "$tmp/WittCarryAtlas/$mod.olean" "WittCarryAtlas/$mod.lean"; done
lean -o "$tmp/WittCarryAtlas/RR36.olean" WittCarryAtlas/RR36.lean
printf '%s\n' 'import WittCarryAtlas.RR36' '#print axioms WittCarryAtlas.RR36.grid_equivalence' >"$tmp/audit.lean"
lean "$tmp/audit.lean"
)
```

The axiom audit for `grid_equivalence` reports only `propext` and
`Quot.sound`.
