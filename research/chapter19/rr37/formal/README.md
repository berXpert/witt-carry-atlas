# RR37 · Three tests for pointwise grid equivalence

Base `5f5272671e145471465749373d6f5ab81301afa7`.
[Lean source](../../../../lean/WittCarryAtlas/RR37.lean) · [RR36](../../rr36/formal/README.md)

## Fixing the grid

Let E evaluate a linear form on all grid observations. Theorem
`pointwise_iff` says that $E(Lu)=E(u)$ for every u exactly when
$Lu-u$ is in the linear grid ideal for every u. For reversible
[RR35 changes](../../rr35/formal/README.md) on selected charts,
`pointwise_equivalence` proves graded quotient equivalence together
with preservation of every grid reading of every homogeneous
expression, in both directions. This uses RR36 evaluation covariance
with the **identity** on the grid.

## Transport through a presentation

A module map can exist without a site bijection. The independent
`Presentation` model takes a coordinate basis in each free degree,
multiplication by linear forms, and the predicate listing the
homogeneous relation generators. The inductive family `Relation`
closes these under zero, differences and variable multiples. This
gives the relation submodule for the usual polynomial interpretation
over the ternary field. `Presented` is the degreewise quotient.

A `Transfer` consists of a substitution L and free maps T preserving
zero and differences, satisfying $T(ux)=L(u)T(x)$, and taking each
listed source relation into the target relation submodule.
`Transfer.preserves` proves this last property for **all** relations
by induction. `Transfer.descend` defines the induced quotient map,
and `Transfer.intertwine` proves compatibility with multiplication
in every degree. `Transfer.onto` gives surjectivity from surjectivity
on free representatives. For transfers in both directions,
`Transfer.inverse` descends an inverse identity on free vectors.
The construction applies regardless of how L acts on the grid.
For pointwise equivalence one must also check invertibility and
linearity of L, fixation of Z, and the linear grid test above.

## Necessary invariant

For a prescribed grid reading w and any two consecutive module
pieces, consider all variables u with $E(u)=w$. Count those for
which multiplication by u has exactly $3^r$ image elements.
`counts_iff` proves that an invertible pointwise substitution with
intertwining bijections preserves each such count. Indeed the
variable map matches the fibers and the map of the later module
pieces restricts to a bijection of the two multiplication images.
The theorem uses finite enumerations without repetition. For finite
ternary linear maps the image-size test is the rank-r test. This
criterion is necessary even for maps unrelated to selected sites.
It does not assert that matching counts imply equivalence.

The concrete grid equations, graded bases, substitution matrices,
relation reductions and orbit counts are external to these general
theorems. Where only one direction is checked, the finite-dimensional
step from surjectivity and equal dimensions to bijectivity is also
external. The axiom audit reports `propext` and `Quot.sound` for the
grid and presentation results, and `Classical.choice` for
`counts_iff` to transport finite enumerations through bijections.

## Replay from the repository root

```sh
(
set -e
cd lean
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
mkdir "$tmp/WittCarryAtlas"
export LEAN_PATH="$tmp"
for mod in RR21 RR32 RR35 RR36; do
  lean -o "$tmp/WittCarryAtlas/$mod.olean" "WittCarryAtlas/$mod.lean"
done
lean WittCarryAtlas/RR37.lean
)
```
