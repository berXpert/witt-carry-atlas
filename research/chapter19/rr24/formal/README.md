# RR24 · Comparing residual equations on a fixed grid

Base `18630e9e95dcf5c1471b2d12c3a88f8fb7226104`. The
[Lean module](../../../../lean/WittCarryAtlas/RR24.lean) uses
[RR21 ternary quotients](../../rr21/formal/README.md) and
[RR22 subtraction](../../rr22/formal/README.md).

## Two maps with the same target

Work in a fixed homogeneous degree d. Let V be the space of ternary
coefficient vectors on the chosen monomials. Let I be the grid equations
and $J_0,J_1$ two choices of residual equations in that same space. Put
$$
C_i=V/(I+J_i),\qquad C_*=V/(I+J_0+J_1).
$$
Both maps $p_i:C_i\to C_*$ send the class of a polynomial to its class
in the common quotient. No inclusion between the residual ideals is
needed.

In namespace `WittCarryAtlas.RR24`, the Boolean `side` selects 0
(false) or 1 (true). The following statements hold for either choice.

* `presentation` rewrites the common sum as $(I+J_i)+J_{1-i}$.
* `project` descends to equivalence classes. Theorems `surjective`
  and `preserves_sub` prove surjectivity and preservation of subtraction.
* `kernel` proves that a class maps to zero precisely when some member
  of $J_{1-i}$ represents it. Indeed if $x=u-v$ with $u\in I+J_i$
  and $v\in J_{1-i}$, then $-v$ represents the same class as x.

## Signed correction

For finite coefficient spaces write $k_i=\dim\ker p_i$. Subtracting
the two dimension identities with the same target gives
$$
\dim C_1-\dim C_0=k_1-k_0
=\dim\operatorname{im}(J_0\to C_1)
 -\dim\operatorname{im}(J_1\to C_0).
$$
For the offset-45 comparison, hold the grid and both new variables
fixed. Use the reference residual with the shifted sites placed at
zero in the new direction for side 0 and the actual carry graph for
side 1. This isolates the correction **relative to the reference
extension at 45**. The total change from 42 must also include the
change from 42 to that reference extension. Equal kernel dimensions
alone imply equality of the costs in degree d, even if neither kernel
vanishes.

The monomial interpretation, finite dimension argument, choice of
carry charts and numerical calculations are external to the proof.
The quotient results apply to arbitrary ternary subspaces.

## Replay

From the repository root with the pinned Lean toolchain.

```sh
set -e
cd lean
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
mkdir -p "$tmp/WittCarryAtlas"
lean -o "$tmp/WittCarryAtlas/RR21.olean" WittCarryAtlas/RR21.lean
LEAN_PATH="$tmp" lean -o "$tmp/WittCarryAtlas/RR22.olean" WittCarryAtlas/RR22.lean
LEAN_PATH="$tmp" lean WittCarryAtlas/RR24.lean
```
