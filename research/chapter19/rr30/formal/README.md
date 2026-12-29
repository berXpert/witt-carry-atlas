# RR30 · Minimal generation in the parent quotient

Base `813ca3a230755ceab122114280c7c08ae98f09ab`. The
[Lean module](../../../../lean/WittCarryAtlas/RR30.lean) uses the
[RR21 ternary spaces](../../rr21/README.md) and works on homogeneous
representatives. For a projected parent slice S of
[RR29](../../rr29/README.md), take the spaces in degree d to be

$$
E_d=(I_G+I_R)_d,\qquad K_d=(I_G+I_S)_d.
$$

Here G is the parent grid and R the full parent residual set.
Restriction has kernel $J_d=K_d/E_d$. In the model X indexes
multiplication by the degree-one variables, including the homogenizer
Z. Each operator respects subtraction and preserves both families of
equation spaces. Multiplication by Z still raises degree when its
affine reading is the constant one.

## What the theorem tests

* `Generated` starts with the parent equations and selected homogeneous
  representatives, closes under subtraction, and permits arbitrary
  sequences of degree-one multiplications. This is ideal generation
  in a standard graded algebra. Over the ternary field closure under
  subtraction with zero gives linear span.
* `Local` works separately in each degree. It grants all parent
  equations and all linear multiples of the preceding kernel piece.
  The selected representatives in degree d must supply the rest.
* `Model.criterion` proves that spanning in every local test is
  equivalent to generating the whole kernel. One direction uses
  induction on generated expressions. The other proceeds by degree,
  expanding each preceding kernel vector using the induction hypothesis.
* `Model.redundant` proves that removing a seed from a generating
  family preserves generation exactly when it already lies in the
  local span after removal. Thus `Model.minimal_iff` identifies
  irredundant homogeneous generating families with choices of bases
  in $J_d/(A_1J_{d-1})$ for the parent quotient A, taking $J_{-1}=0$.

The formal result treats minimality by single-element deletion.
For finite-dimensional pieces the usual basis cardinality theorem
then gives the required count in each degree. The concrete operators,
piece dimensions and generator computations are external to Lean.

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
  lean WittCarryAtlas/RR30.lean
)
```
