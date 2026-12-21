import WittCarryAtlas.Ratios.FixedRatios
import Mathlib.Data.Rat.Lemmas

/-! # Neither reciprocal block can fix a rational ratio

Completing the square gives an integer strictly between consecutive
squares. A rational square that is an integer must be an integer square.
-/
noncomputable section
namespace WittCarryAtlas.Ratios
open Witt Ternary
local notation "𝔽" => ZMod 3
variable {w u v : List 𝔽} {k h n g : ℕ} {x y r s : ℚ}
set_option maxHeartbeats 1200000

private theorem between_squares {m N : ℕ} (hl : m^2 < N) (hu : N < (m+1)^2)
    (hx : x^2 = (N:ℚ)) : False := by
  have hs : IsSquare (N:ℚ) := ⟨x,by rw [← hx,pow_two]⟩
  obtain ⟨z,hz⟩ := Rat.isSquare_natCast_iff.mp hs
  rw [← pow_two] at hz
  rcases le_or_gt z m with h|h
  · exact hl.not_ge (hz.trans_le (Nat.pow_le_pow_left h _))
  · exact hu.not_ge ((Nat.pow_le_pow_left h 2).trans_eq hz.symm)

private theorem no_G_square (s : ℕ) (hs : s = 2 ∨ 4 ≤ s)
    (he : x^2 = (64:ℚ)*s^2+34*s+64) : False := by
  have hx : x^2 = ↑(64*s^2+34*s+64 : ℕ) := by push_cast; exact he
  rcases hs with rfl|hs
  · exact between_squares (m := 19) (by decide) (by decide) hx
  · exact between_squares (m := 8*s+2) (by nlinarith) (by nlinarith) hx

private theorem no_D_square (s : ℕ) (hs : 2 ≤ s)
    (he : x^2 = (81:ℚ)*s^2+9*s+16) : False := by
  have hx : x^2 = ↑(81*s^2+9*s+16 : ℕ) := by push_cast; exact he
  exact between_squares (m := 9*s) (by nlinarith) (by nlinarith) hx

theorem paired_ratio (hp : secondDepth u * secondDepth v = 3 * depth u * depth v) :
    ratio u * ratio v = 3 := by
  have hh := (eq_div_iff (by have := ratio_pos u; positivity : 3 * ratio u ≠ 0)).mp
    (scaled_flip hp)
  linarith

theorem Admissible.G_ne (hw : Admissible w) (hk : 1 ≤ k) (hg : 27*M w k < 4*tau w k) :
    ratio (G w k) ≠ ratio w := by
  intro he
  have hp := paired_ratio ((hw.FG hk).2 hg)
  rw [he] at hp
  have ht : (6*ratio w+8*((2:ℚ)^k-1))^2 = 64*((2:ℚ)^k)^2+34*2^k+64 := by
    have h := congrArg (fun x : ℚ => x * ratio w) (hw.F_linear hk)
    change (9*(2:ℚ)^k * _)*ratio w = _ at h
    rw [mul_assoc (9*(2:ℚ)^k),hp] at h
    linarith
  apply no_G_square (x := 6*ratio w+8*((2:ℚ)^k-1)) (2^k) _ (by push_cast; exact ht)
  rcases hk.eq_or_lt with h|h
  · left; rw [← h]; rfl
  · right; exact Nat.pow_le_pow_right (by decide : 0 < 2) (show 2 ≤ k by omega)

theorem Admissible.D_ne (hw : Admissible w) (hk : 1 ≤ k) : ratio (D w k) ≠ ratio w := by
  intro he
  have hp := paired_ratio (hw.ED hk)
  rw [he] at hp
  have ht : (3*ratio w+9*(2:ℚ)^k-4)^2 = 81*((2:ℚ)^k)^2+9*2^k+16 := by
    have h := congrArg (fun x : ℚ => x * ratio w) (hw.E_linear hk)
    change (9*(2:ℚ)^k * _)*ratio w = _ at h
    rw [mul_assoc (9*(2:ℚ)^k),hp] at h
    linarith
  exact no_D_square (x := 3*ratio w+9*(2:ℚ)^k-4) (2^k)
    (Nat.pow_le_pow_right (by decide : 0 < 2) hk) (by push_cast; exact ht)

end WittCarryAtlas.Ratios
