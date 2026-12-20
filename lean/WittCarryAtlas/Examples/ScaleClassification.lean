import WittCarryAtlas.Examples.MinimumScale
import WittCarryAtlas.Ternary.ScaleSpectrum

/-! # Finite consequences for arbitrary word lengths -/
noncomputable section
open Polynomial

namespace WittCarryAtlas.Examples
open Witt Ternary
local notation "𝔽" => ZMod 3
variable {w : List 𝔽} {b : 𝔽}
variable {k x y m n : ℕ}

theorem unique_factors72 (hl : 2*secondDepth w < 3*depth w) (hu : depth w < secondDepth w)
    (hc : secondDepth w ≤ 72) (hd : depth w = k*x) (he : secondDepth w = k*y)
    (hx : ¬3 ∣ x) (hy : ¬3 ∣ y) :
    k = 9 ∧ x = 7 ∧ y = 8 ∧ depth w = 63 ∧ secondDepth w = 72 := by
  have hk := band_nine72 hl hu hc hd he hx hy
  have h6 := Rows.six72 (w := w) (by omega) hc
  have hp : 0 < k := by
    have := depth_pos w
    by_contra! hn
    rw [show k = 0 by omega,zero_mul] at hd
    omega
  have hab : x < y := by
    rw [hd,he] at hu
    exact (Nat.mul_lt_mul_left hp).mp hu
  have hba : 2*y < 3*x := by
    rw [hd,he,mul_left_comm 2,mul_left_comm 3] at hl
    exact (Nat.mul_lt_mul_left hp).mp hl
  have hle := Nat.mul_le_mul_right y (show 9 ≤ k by omega)
  have ht : y = 5 ∨ y = 7 ∨ y = 8 := by omega
  have hxy : x = 7 ∧ y = 8 := by
    rcases ht with rfl|rfl|rfl <;> omega
  rw [hxy.1] at hd
  rw [hxy.2] at he
  omega

/-- Test the two entries after division by their actual greatest common divisor. -/
theorem unique_reduced72 (hl : 2*secondDepth w < 3*depth w) (hu : depth w < secondDepth w)
    (hc : secondDepth w ≤ 72) :
    let k := Nat.gcd (depth w) (secondDepth w)
    (¬3 ∣ depth w/k) ∧ (¬3 ∣ secondDepth w/k) ↔ depth w = 63 ∧ secondDepth w = 72 := by
  dsimp only
  constructor
  · rintro ⟨hx,hy⟩
    exact (unique_factors72 hl hu hc (Nat.mul_div_cancel' (Nat.gcd_dvd_left _ _)).symm
      (Nat.mul_div_cancel' (Nat.gcd_dvd_right _ _)).symm hx hy).2.2.2
  · rintro ⟨hd,he⟩
    rw [hd,he]
    decide

/-- With 3 not dividing m, the endpoint 6m = 72 is impossible. -/
theorem scale_spectrum72 (hn : ¬3 ∣ m) (hc : 6*m ≤ 72) :
    (4*m < n ∧ n < 6*m ∧ ∃ w, depth w = n ∧ secondDepth w = 6*m) ↔
      scaleSource m n := by
  rw [← safe_scale_spectrum hn]
  constructor
  · rintro ⟨hl,hu,w,hd,he⟩
    exact ⟨hl,hu,w,safe_below72 (by omega),hd,he⟩
  · rintro ⟨hl,hu,w,_,hd,he⟩
    exact ⟨hl,hu,w,hd,he⟩

end WittCarryAtlas.Examples
