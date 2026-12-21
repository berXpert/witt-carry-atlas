import WittCarryAtlas.Ratios.UnitRange

/-! # Reduce the upper range by pairs of zero-tail increments -/
noncomputable section
namespace WittCarryAtlas.Ratios
open Witt Ternary
local notation "𝔽" => ZMod 3
variable {w u v : List 𝔽} {k h n g : ℕ} {x y r s : ℚ}
set_option maxHeartbeats 1200000

theorem split_upper (hl : 3 ≤ r) :
    ∃ (s : ℚ) (g : ℕ), 3 ≤ s ∧ s < 5 ∧ r = s + 2*g := by
  let g := ⌊(r-3)/2⌋₊
  have h₁ : (g : ℚ) ≤ (r-3)/2 := Nat.floor_le (by linarith)
  have h₂ : (r-3)/2 < (g : ℚ)+1 := Nat.lt_floor_add_one _
  exact ⟨r-2*g,g,by linarith,by linarith,by ring⟩

theorem gap_ratio (hw : unitEnd w) (hl : 1 < ratio w) (hu : ratio w < 5/3) (g : ℕ) :
    ratio (gap w (2+g)) = 3 * ratio w + 2*g := by
  have hd : depth w < secondDepth w := by
    have ht := ratio_gt_iff.mp hl
    rw [one_mul] at ht
    exact_mod_cast ht
  have he : 3*secondDepth w < 5*depth w := by
    have ht := ratio_lt_iff.mp hu
    exact_mod_cast (show 3*(secondDepth w : ℚ) < 5*depth w by linarith)
  obtain ⟨ha,_,hb,_⟩ := zero_law hw hd (fun h => (he.ne h).elim) g
  rw [ratio,ha,hb,min_eq_left he.le,ratio]
  have hp := depth_pos w
  push_cast
  field_simp

theorem upper_strip (hl : 3 ≤ s) (hu : s < 5) (g : ℕ) :
    ∃ w : List 𝔽, unitEnd w ∧ ∃ n : ℕ, 0 < n ∧ ratio (gap w n) = s + 2*g := by
  rcases hl.eq_or_lt with h|h
  · refine ⟨[1],end_unit [] one_ne_zero,g+1,by omega,?_⟩
    rw [ratio,(odd_family g).1,(odd_family g).2,← h]
    push_cast
    ring
  by_cases he : s = 4
  · refine ⟨[1,2,0,1,1],end_unit [1,2,0,1] one_ne_zero,2+g,by omega,?_⟩
    rw [ratio,(even_family g).1,(even_family g).2,he]
    push_cast
    ring
  -- Below four, the lower branch at s/3 starts from 2/(s/3) = 6/s.
  -- Above four, the same theorem uses the central branch directly.
  obtain ⟨w,hw,hr⟩ := unit_realization (r := s/3) (by linarith) (by linarith)
  exact ⟨w,hw,2+g,by omega,by rw [gap_ratio hw (by linarith) (by linarith),hr]; ring⟩

theorem upper_realization (hl : 3 ≤ r) :
    ∃ w : List 𝔽, unitEnd w ∧ ∃ n : ℕ, 0 < n ∧ ratio (gap w n) = r := by
  obtain ⟨s,g,hs,hu,hg⟩ := split_upper hl
  rw [hg]
  exact upper_strip hs hu g

end WittCarryAtlas.Ratios
