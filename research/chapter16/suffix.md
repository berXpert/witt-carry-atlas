# Summing descendants

At every prime, the last digit b enters the next response as

$$
U(wb)=U(w0)-\sum_{j=1}^{p-1}\frac{\binom pj}{p}\, b^j U(w)^{p-j}.
$$

This follows from the last summand of the ghost recurrence in
[16.3](independence/README.md), subtracting its value at zero before
reducing modulo p. Summing over b kills the constant and powers
1 through p−2. The sum of the last power is −1 by the cyclic structure
of the nonzero field elements. Hence the sum of all children is U(w)
even for p=2. Iterating gives the identity for all suffix lengths.

## Lean handoff

The ternary step below is a draft for separate compilation in the Atlas
Lean project. It has not been built or added to the theorem register.

```lean
import WittCarryAtlas.Ternary.Recurrence

open Polynomial
namespace WittCarryAtlas.Ternary
open Witt

theorem sum_three_children (w : List (ZMod 3)) :
    U (w ++ [0]) + U (w ++ [1]) + U (w ++ [-1]) = U w := by
  have h : (3 : (ZMod 3)[X]) = 0 := by
    simpa using congrArg (C : ZMod 3 →+* (ZMod 3)[X])
      (show (3 : ZMod 3) = 0 by decide)
  rw [U_append_zero, U_append_sign w (b := 1) (Or.inl rfl),
      U_append_sign w (b := -1) (Or.inr rfl), map_neg, map_one]
  change U w + B w + (B w - 1 * A w ^ 2) +
    (B w - -1 * A w ^ 2) = U w
  linear_combination B w * h

end WittCarryAtlas.Ternary
```
