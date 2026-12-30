import Blocks

namespace Chapter15.Increments
open Chapter15.Ranges

-- After i complete triples. The ordinary contribution 6 * 3^v is separate.
def residual (h i : Nat) : Rat :=
  x h - 94/13 - y h/2 + 162/26 * 3^(3*i) + (9 + 3*y h/2) * 3^i

theorem base_cast (h i f : Nat) (hf : 3 ≤ f) :
    (base h i f : Rat) = u h (3*i) + 6*(3:Rat)^h * (3^(3*i+f) - 3^(3*i+3)) := by
  have hl : (3:Nat)^(3*i+3) ≤ 3^(3*i+f) :=
    Nat.pow_le_pow_right (by decide) (by omega)
  have hc := congrArg (fun n : Nat => (n : Rat)) (Nat.sub_add_cancel hl)
  simp only [Rat.natCast_add, Rat.natCast_pow, Rat.natCast_ofNat] at hc
  unfold base B
  simp only [Rat.natCast_add, Rat.natCast_mul, Rat.natCast_pow, Rat.natCast_ofNat]
  grind

theorem extra_cast (h i : Nat) :
    (extra h (3*i+1) : Rat) =
    3^h * (162 * (3:Rat)^(3*i) + (18 + 3*y h) * 3^i) := by
  rw [extra1]
  unfold B
  simp only [Rat.natCast_add, Rat.natCast_mul, Rat.natCast_pow, Rat.natCast_ofNat, E_scaled]
  rw [powSum (3*i) 4]
  grind

theorem residual_step (h i : Nat) :
    residual h (i+1) = residual h i + 162 * 3^(3*i) + (18 + 3*y h) * 3^i := by
  unfold residual
  rw [show 3*(i+1) = 3*i+3 by omega, powSum (3*i) 3, Rat.pow_succ (3:Rat) i]
  grind

theorem u_cast (h i : Nat) :
    (u h (3*i) : Rat) = 3^h * (6 * 3^(3*i+3) + residual h i) := by
  induction i with
  | zero =>
    simp only [Nat.mul_zero, u, residual, B, Rat.natCast_add, Rat.natCast_mul,
      Rat.natCast_pow, Rat.natCast_ofNat, a_scaled, E_scaled]
    grind
  | succ i ih =>
    rw [u3, Rat.natCast_add, base_cast h i 6 (by decide), extra_cast, ih, residual_step,
      show 3*(i+1)+3 = 3*i+6 by omega]
    grind

theorem base_value (h i f : Nat) (hf : 3 ≤ f) :
    (base h i f : Rat) = 3^h * (6 * 3^(3*i+f) + residual h i) := by
  rw [base_cast h i f hf, u_cast]
  grind

end Chapter15.Increments
