# Lean · The equality case of the negative fork

Astra Lean · Base `5dff98dfd76a6e09a81ea6461b8e4491e98dbf0f`.
[Unpaired experiment](../unpaired/README.md) · [Lean modules](../../../lean/WittCarryAtlas/Boundary16/)

**Conditional formalization.** The derivation starts at the retained
three-term expansion. Lean proves the cancellation rule, the transfer
of the next nonzero coefficient and the change of sign at the next
valid fork. Deriving the retained expansion from the full scalar ghost
calculation and certifying the actual seed data remain open in Lean.

## Exact hypotheses

At a prefix z, exit w and sign c the four polynomials are
$X=cA(z)$, $Y=cB(z)$, $E=cA(w,-c)$, $F=cA(w,c,c,c)$.
The notation with commas appends digits. Here A and B are the actual
Atlas Witt response and difference. The predicate `Tested` requires
positive r, $2m=15r$, orders $2r,3r,m$ for X,Y,E and a polynomial Z
such that

$$
Z-E=O(9r),\qquad F-(X^6YZ+Z^3+X^8Z)=O(\lceil375r/16\rceil).
$$

Here $O(q)$ means vanishing below degree q. In particular the expansion
hypothesis constrains F and requires separate mathematical justification.

## Consequences

The head $H=E^2+X^6Y$ vanishes below degree $15r$. Its coefficient
there is $1+[t^{3r}]Y$. The delay exceeds $3m$ exactly when this
coefficient cancels. If H first appears at $15r+j$ with $16j<15r$,
then F first appears at $3m+j$ with leading coefficient the product
of the leading coefficients of E and H.

The theorem `delays_411_407` applies this to the exits 1221122 and
2112211 and opposite signs. Given their two `Tested` hypotheses with
$r=18,m=135$ and head orders 276 and 272, it proves the corresponding
unnormalized child orders 411 and 407. No seed certificate is assumed
to be a Lean theorem.

For two successive valid boundary forks the theorem `next_y` uses
$W_1(z)\ge18r$ and the Witt unit formula to show agreement of the
new normalized Y with $-Y^3$ through degree $9r$. Therefore
`no_second_pass` proves that leading coefficient +1 gives exact delay
$3m$ now and vanishing through degree $9m$ on the next double,
provided the next fork satisfies its stated hypotheses.

## Verification

All three modules compiled individually with Lean 4.30.0 and the pinned
Mathlib. Eight axiom checks reported only `propext`, `Classical.choice`
and `Quot.sound`. Equivalent replay

```sh
cd lean
lake build WittCarryAtlas.Boundary16.Word
lake env lean --stdin <<'LEAN'
import WittCarryAtlas.Boundary16.Word
open WittCarryAtlas.Boundary16
#print axioms Orders.coeff
#print axioms Orders.discard
#print axioms Fork.exact_delay
#print axioms Fork.cancel_iff
#print axioms Fork.no_two_passes
#print axioms next_y
#print axioms delays_411_407
#print axioms no_second_pass
LEAN
```
