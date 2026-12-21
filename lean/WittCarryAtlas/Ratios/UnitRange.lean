import WittCarryAtlas.Ratios.Central
import WittCarryAtlas.Ratios.Tails

/-! # Every ratio in [1,3) has a unit-ending witness -/
noncomputable section
namespace WittCarryAtlas.Ratios
open Witt Ternary
local notation "𝔽" => ZMod 3
variable {w u v : List 𝔽} {k h n g : ℕ} {x y r s : ℚ}
set_option maxHeartbeats 1200000

theorem pair_ratio (hw : unitEnd w) (hl : 1 < ratio w) (hu : ratio w < 2) :
    ratio (S w) = 2 / ratio w := by
  have hd : depth w < secondDepth w := by
    have hh := ratio_gt_iff.mp hl
    rw [one_mul] at hh
    exact_mod_cast hh
  have he : secondDepth w < 2*depth w := by exact_mod_cast ratio_lt_iff.mp hu
  obtain ⟨ha,hb⟩ := finish_pair hw hd he
  rw [ratio,ha,hb,ratio]
  have := depth_pos w
  have := secondDepth_pos w
  push_cast
  field_simp; ring

theorem Interior.triple_ratio (hw : Interior w) :
    ratio (w++[0,1,1,1]) = 3 * ratio w / 2 := by
  obtain ⟨ha,hb⟩ := finish_triple hw
  rw [ratio,ha,hb,ratio]
  have := depth_pos w
  push_cast
  field_simp; ring

theorem ratio_1011 : ratio [1,0,1,1] = 1 := by
  have hd : depth [1,0,1,1] = 12 := ENat.coe_inj.mp
    ((d_eq_natTrailingDegree _).symm.trans Examples.witness_1011.1)
  have he : secondDepth [1,0,1,1] = 12 := ENat.coe_inj.mp
    ((e_eq_natTrailingDegree _).symm.trans Examples.witness_1011.2.1)
  rw [ratio,hd,he]
  norm_num

theorem ratio_12011 : ratio [1,2,0,1,1] = 4/3 := by
  obtain ⟨hi,hd,he,_⟩ := base12
  have h : ratio [1,2] = 3/2 := by rw [ratio,hd,he]; norm_num
  change ratio (S [1,2]) = _
  rw [pair_ratio hi.1 (by rw [h]; norm_num) (by rw [h]; norm_num),h]
  norm_num

theorem lower_realization (hl : 1 < r) (hu : r < 4/3) :
    ∃ w : List 𝔽, Interior w ∧ ratio w = 2/r ∧ ratio (S w) = r := by
  have hp : 0 < r := by linarith
  have ht : 4/3 < 2/r := (lt_div_iff₀ hp).mpr (by linarith)
  have hb : 2/r < 2 := (div_lt_iff₀ hp).mpr (by linarith)
  obtain ⟨w,hw,hr⟩ := interior_realization ht hb
  refine ⟨w,hw,hr,?_⟩
  rw [pair_ratio hw.1 (by linarith) (by linarith),hr]
  field_simp

theorem unit_realization (hl : 1 ≤ r) (hu : r < 3) :
    ∃ w : List 𝔽, unitEnd w ∧ ratio w = r := by
  rcases hl.eq_or_lt with h|h
  · exact ⟨[1,0,1,1],end_unit [1,0,1] one_ne_zero,ratio_1011.trans h⟩
  rcases lt_trichotomy r (4/3) with ht|ht|ht
  · obtain ⟨w,_,_,hh⟩ := lower_realization h ht
    exact ⟨S w,end_unit (I w) one_ne_zero,hh⟩
  · exact ⟨[1,2,0,1,1],end_unit [1,2,0,1] one_ne_zero,ratio_12011.trans ht.symm⟩
  by_cases hh : r ≤ 2
  · obtain ⟨w,hw,he,_⟩ := central_realization ht hh
    exact ⟨w,hw.1,he⟩
  obtain ⟨w,hw,hr⟩ := interior_realization (r := 2*r/3) (by linarith) (by linarith)
  refine ⟨w++[0,1,1,1],?_,by rw [hw.triple_ratio,hr]; ring⟩
  rw [show w++[0,1,1,1] = S w++[1] by simp [S,I,Z]]
  exact end_unit _ one_ne_zero

end WittCarryAtlas.Ratios
