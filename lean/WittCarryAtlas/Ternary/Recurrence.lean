import WittCarryAtlas.Witt.Append
import WittCarryAtlas.Ternary.Sign
import WittCarryAtlas.Ternary.Empty

/-! # The exact ternary child response from Witt addition -/

open Polynomial

namespace WittCarryAtlas.Ternary

open Witt

/-- Either nonzero digit cancels the linear contribution of the zero continuation. -/
theorem U_append_sign (w : List (ZMod 3)) {b : ZMod 3} (hb : IsSign b) :
    U (w ++ [b]) = B w - C b * A w ^ 2 := by
  have hs : (C b : (ZMod 3)[X]) ^ 2 = 1 := by
    rw [← map_pow, sq_eq_one_iff.mpr hb, map_one]
  rw [U_append_digit, U_append_zero, teichmuller_carry, hs]
  ring

end WittCarryAtlas.Ternary
