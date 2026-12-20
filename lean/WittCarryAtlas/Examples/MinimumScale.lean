import WittCarryAtlas.Ternary.ScaleNine
import WittCarryAtlas.Examples.ScalePairs

/-! # Unconditional minimum of the multiplier of (7,8) -/
noncomputable section
open Polynomial

namespace WittCarryAtlas.Examples
open Witt Ternary
local notation "𝔽" => ZMod 3
variable {w : List 𝔽} {b : 𝔽}
variable {k x y : ℕ}

theorem band_eighteen72 (hl : 2*secondDepth w < 3*depth w) (hu : depth w < secondDepth w)
    (he : secondDepth w ≤ 72) (hd : 3 ∣ depth w) :
    18 ∣ depth w ∨ 18 ∣ secondDepth w := by
  rcases he.eq_or_lt with he|he
  · right; omega
  · exact (safe_below72 he).band_eighteen hl hu hd

theorem band_nine72 (hl : 2*secondDepth w < 3*depth w) (hu : depth w < secondDepth w)
    (hc : secondDepth w ≤ 72) (hd : depth w = k*x) (he : secondDepth w = k*y)
    (hx : ¬3 ∣ x) (hy : ¬3 ∣ y) : 9 ∣ k := by
  rcases hc.eq_or_lt with hc|hc
  · exact nine_of_factor hy (by omega)
  · exact (safe_below72 hc).band_nine hl hu hd he hx hy

theorem scale_seven_eight (hd : depth w = 7*k) (he : secondDepth w = 8*k) : 9 ≤ k := by
  have hp := depth_pos w
  by_contra! hn
  have hx := band_nine72 (w := w) (by omega) (by omega) (by omega)
    (hd.trans (Nat.mul_comm 7 k)) (he.trans (Nat.mul_comm 8 k)) (by decide) (by decide)
  omega

theorem ratio_eight_seven (hr : 7*secondDepth w = 8*depth w) :
    ∃ k, 9 ≤ k ∧ depth w = 7*k ∧ secondDepth w = 8*k := by
  have hd : depth w = 7*(depth w/7) := by omega
  have he : secondDepth w = 8*(depth w/7) := by omega
  exact ⟨_,scale_seven_eight hd he,hd,he⟩

theorem minimum_seven_eight :
    IsLeast {k : ℕ | ∃ w : List 𝔽, depth w = 7*k ∧ secondDepth w = 8*k} 9 := by
  refine ⟨⟨[1,0,2,2,0,0,1,1],witness_10220011.1,witness_10220011.2.1⟩,?_⟩
  rintro k ⟨w,hd,he⟩
  exact scale_seven_eight hd he

theorem minimum_ratio_depth :
    IsLeast {d : ℕ | ∃ w : List 𝔽, 7*secondDepth w = 8*depth w ∧ depth w = d} 63 := by
  constructor
  · obtain ⟨w,hd,he⟩ := minimum_seven_eight.1
    exact ⟨w,by omega,hd⟩
  · rintro d ⟨w,hr,rfl⟩
    obtain ⟨_,_,_,_⟩ := ratio_eight_seven hr
    omega

end WittCarryAtlas.Examples
