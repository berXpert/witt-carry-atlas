# RR26 · When does restriction preserve a compatibility quotient?

Base `dc7583bde3d581fefaecb57b141a7fd8fa5a38fe`.
The [Lean module](../../../../lean/WittCarryAtlas/RR26.lean) uses the
[RR21 ternary coefficient spaces and quotients](../../rr21/formal/README.md).

In one homogeneous degree let V be the coefficient space, I the grid
equations, J the equations on the full residual set R and K those on
a subset F. The inclusion $F\subseteq R$ gives $J\subseteq K$.
In namespace `WittCarryAtlas.RR26`, `restrictQ` uses that inclusion to
send a class to the class of the same representative under
$$
V/(I+J)\longrightarrow V/(I+K).
$$

* `surjective` lifts an arbitrary class by the same representative.
* `criterion` proves that the map is injective exactly when
  $K\subseteq I+J$. Indeed every equation on F must already be zero
  in the original quotient. Conversely this containment ensures
  equality of classes after restriction implies equality before it.
* `lost` takes an equation on F representing a nonzero original
  class and concludes the map fails to be injective.
* `hits` shows that F must meet the residual support of any
  representative of a nonzero class. The evaluation hypothesis
  requires vanishing on F to imply membership in K.
* `disjoint_bound` takes a family of such representatives with
  pairwise disjoint supports and constructs an injection from its
  index set into F by selecting one hit for each representative.

In finite dimension, equality of the two quotient dimensions is
equivalent to injectivity by surjectivity. Applying this interpretation
in each degree gives a test for preserving the full defect polynomial.
The dimension interpretation, the actual coefficient spaces and
evaluation hypotheses, any particular support certificates, and the
numerical minimum remain external to these general theorems.

## Replay

Run from the repository root with the pinned Lean toolchain.

```sh
set -e
cd lean
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
mkdir -p "$tmp/WittCarryAtlas"
lean -o "$tmp/WittCarryAtlas/RR21.olean" WittCarryAtlas/RR21.lean
LEAN_PATH="$tmp" lean WittCarryAtlas/RR26.lean
```
