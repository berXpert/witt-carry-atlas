import WittCarryAtlas.Ternary.SignBalance

/-! # Two-zero response on the safe 5/3 crossing -/
noncomputable section
open Polynomial

namespace WittCarryAtlas.Ternary
open Witt
local notation "𝔽" => ZMod 3
local notation "𝒫" => Polynomial (ZMod 3)
variable {w : List 𝔽} {a b c u v i : 𝔽} {s n h : ℕ}
variable {j m k : ℕ}

def Crossing (w : List 𝔽) := Safe w ∧ unitEnd w ∧ 3*secondDepth w = 5*depth w

abbrev risePoly (w : List 𝔽) := B (twoZeros w)
abbrev riseOrder (w : List 𝔽) := secondDepth (twoZeros w)
abbrev riseSign (w : List 𝔽) := secondSign (twoZeros w)

theorem Crossing.trap (hw : Crossing w) : trapped w := by
  have := depth_pos w
  have := hw.2.2
  exact ⟨hw.2.1,by constructor <;> omega⟩

theorem Safe.aux_window (hs : Safe w) (hu : unitEnd w)
    (hp : 2*n ≤ 3*P w+1) (he : n ≤ 3*secondDepth w) :
    Van (auxC w - A w^3) n := by
  have := hu.scales.1
  have := depth_pos w
  by_cases hn : n = 0
  · subst n; simp [Van]
  exact ((hs.five_rows.1 hu (n-1) (by omega)).aux_cube (by omega) (by omega)).cut (by omega)

/-- The next term is visible through the strict 13k/2 window. -/
theorem Crossing.expansion (hw : Crossing w) (hn : 2*n ≤ 13*depth w+1) :
    Van (risePoly w - (B w^3 - A w^5 - A w^4*B w + 2*A w^3*B w^2)) n := by
  have hp := depth_pos w
  have he := hw.2.2
  obtain ⟨hp',hq⟩ := hw.2.1.scales
  have hd := hw.trap.first_gap.1
  have hj := (hw.2.1.regular.zero_signed hw.trap.2.1.le).1
  have hv := (hw.1.shift_aux (n := n-1) (by omega) (by omega) (by omega)
    (by omega)).cut (show n ≤ n-1+1 by omega)
  have hu := hw.1.aux_window (n := n-2*depth w) hw.2.1 (by omega) (by omega)
  have ha := (depth_first w).1
  have hb := (second_first w).1
  have hz := (depth_first (w++[0])).1
  have hj' := (second_first (w++[0])).1
  have h₁ := ((hz.pow 2).mul hu).cut (m := n) (by omega)
  have h₂ := (hz.mul (hj'.pow 2)).cut (m := n) (by omega)
  have h₃ := (((ha.pow 2).mul (hb.pow 3)).left 3).cut (m := n) (by omega)
  have h₄ := (ha.mul (hb.pow 4)).cut (m := n) (by omega)
  convert (((hv.sub h₁).sub h₂).add h₃).add h₄ using 1
  rw [risePoly,twoZeros,B_append_zero,B_append_zero,
    show A (w++[0]) = A w+B w from U_append_zero w]
  ring


theorem First.negate {x : 𝒫} (h : First x n a) : First (-x) n (-a) := by
  simpa using h.scale (show (-1:𝔽) ≠ 0 by decide)

theorem Crossing.second_error (hw : Crossing w) :
    First (risePoly w - (B w^3 - A w^5 - A w^4*B w))
      (3*depth w + 2*secondDepth w) (-lowSign w) := by
  have hp := depth_pos w
  have he := hw.2.2
  have h := (((depth_first w).pow 3).mul ((second_first w).pow 2)).scale
    (show (2:𝔽) ≠ 0 by decide)
  rw [unit_sq (second_first w).2.2,mul_one,show ∀ x : 𝔽, 2*x^3 = -x by decide] at h
  apply h.congr (m := 3*depth w + 2*secondDepth w + 1) _ (by omega)
  convert hw.expansion (n := 3*depth w + 2*secondDepth w + 1) (by omega) using 1
  rw [map_ofNat]; ring

theorem Crossing.first_error (hw : Crossing w) :
    First (risePoly w - (B w^3 - A w^5)) (4*depth w + secondDepth w)
      (-secondSign w) := by
  have hp := depth_pos w
  have he := hw.2.2
  have h := (((depth_first w).pow 4).mul (second_first w)).negate
  rw [show (A w).coeff (depth w) ^ 4 = 1 by rw [show 4 = 2*2 by rfl,pow_mul,
    unit_sq (depth_first w).2.2,one_pow],one_mul] at h
  apply h.congr (m := 3*depth w + 2*secondDepth w) _ (by omega)
  convert hw.second_error.1 using 1
  ring

end WittCarryAtlas.Ternary
