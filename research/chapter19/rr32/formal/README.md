# RR32 · The cokernel of child realization

Base `737af688d052bedaedd039b5a7ef1c442bf5616b`.
The [Lean module](../../../../lean/WittCarryAtlas/RR32.lean)
uses [RR21 ternary spaces](../../rr21/README.md) in one fixed degree.
Take V to be all ternary readings on the selected sites. Let K denote
joint grid readings, L the readings that can be matched on the three
slices separately, and C the readings of child polynomials. Then
$K\subseteq C\cap L$. The [RR31 obstruction](../../rr31/formal/README.md)
is $L/K$ after restricting tuples to observed sites. The child classes
lost on all three slices form $(C\cap L)/K$. This includes classes
using the new coordinate.

## Exactness and realization

The maps preserve representatives in the following sequence.

$$
0\longrightarrow (C\cap L)/K
\xrightarrow{\mathrm{realize}} L/K
\xrightarrow{\mathrm{project}} L/(C\cap L)
\longrightarrow 0 .
$$

* `Classes D I` takes readings in D modulo differences belonging to I.
  This works even when I is not contained in D, in which case the
  effective denominator is $D\cap I$. The proof needs only
  $K\subseteq C$ explicitly.
* `realize_injective`, `kernel` and `project_onto` prove exactness.
  By `fiber`, two obstruction classes project to the same cokernel
  class exactly when the difference of representatives belongs to C.
* `onto_iff` gives the realization test $L\subseteq C$.
* `ambient_injective` embeds the cokernel into $V/C$.
  By `ambient_range` its image consists precisely of classes with
  representatives in $L+C$. Thus the cokernel identifies with
  $(L+C)/C$.

The finite-dimensional rank formula
$\dim\operatorname{coker}=\dim(L+C)-\dim C$ follows from this
identification. The numerical ranks and instantiation of the three
spaces with the chosen polynomials and observations are external
to Lean.

## Replay

From the repository root with the pinned toolchain run

```sh
(
  set -e
  cd lean
  tmp=$(mktemp -d)
  trap 'rm -rf "$tmp"' EXIT
  mkdir "$tmp/WittCarryAtlas"
  export LEAN_PATH="$tmp"
  lean -o "$tmp/WittCarryAtlas/RR21.olean" WittCarryAtlas/RR21.lean
  lean WittCarryAtlas/RR32.lean
)
```
