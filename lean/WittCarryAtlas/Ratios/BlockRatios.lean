import WittCarryAtlas.Ratios.Families
import WittCarryAtlas.Ratios.Affine

/-! # The scaled rational coordinate of a genuine block -/
noncomputable section
namespace WittCarryAtlas.Ratios
open Witt Ternary
local notation "𝔽" => ZMod 3
variable {w u v : List 𝔽} {k h n g : ℕ} {x y r s : ℚ}
set_option maxHeartbeats 1200000

theorem positive_orders (w : List 𝔽) :
    0 < d w ∧ d w < ⊤ ∧ 0 < e w ∧ e w < ⊤ :=
  ⟨lt_of_lt_of_le zero_lt_one (d_bounds w).1, lt_top_iff_ne_top.mpr (d_ne_top w),
   lt_of_lt_of_le zero_lt_one (e_bounds w).1, lt_top_iff_ne_top.mpr (e_ne_top w)⟩

theorem secondDepth_pos (w : List 𝔽) : 0 < secondDepth w := by
  have he := (e_bounds w).1
  rw [e_eq_natTrailingDegree,show (1 : ℕ∞) = ↑(1 : ℕ) by rfl, ENat.coe_le_coe] at he
  exact he

theorem ratio_pos (w : List 𝔽) : 0 < ratio w :=
  div_pos (by exact_mod_cast secondDepth_pos w) (by exact_mod_cast depth_pos w)

theorem ratio_eq_iff : ratio w = r ↔ (secondDepth w : ℚ) = r * depth w :=
  div_eq_iff (by exact_mod_cast (depth_pos w).ne')

theorem ratio_gt_iff : r < ratio w ↔ r * depth w < (secondDepth w : ℚ) :=
  lt_div_iff₀ (by exact_mod_cast depth_pos w)

theorem ratio_lt_iff : ratio w < r ↔ (secondDepth w : ℚ) < r * depth w :=
  div_lt_iff₀ (by exact_mod_cast depth_pos w)

theorem seed_ratio : ratio seed = 2 := by
  rw [ratio,seed_orders.1,seed_orders.2.1]
  norm_num

theorem Admissible.scaled_F (hw : Admissible w) (h : ℕ) :
    3 * ratio (F w (h+1)) = Descent.forward false h (3 * ratio w) := by
  obtain ⟨hd,he,_⟩ := hw.blockF (k := h+1) (by omega)
  have hm : depth w ≤ M w (h+1) := Nat.le_mul_of_pos_left _ (by positivity)
  have hp := depth_pos w
  rw [ratio,hd,he,ratio,Descent.forward,tau,Nat.cast_mul,Nat.cast_add,Nat.cast_mul,
    Nat.cast_sub hm]
  unfold M
  norm_num only [Descent.offset,Bool.false_eq_true,if_false,Int.cast_ofNat,Nat.cast_mul,
    Nat.cast_ofNat,Nat.cast_pow,pow_succ]
  field_simp
  ring

theorem Admissible.scaled_E (hw : Admissible w) (hk : 1 ≤ k) :
    3 * ratio (E w k) = Descent.forward true k (3 * ratio w) := by
  obtain ⟨hd,he,_⟩ := hw.blockE hk
  have hm : depth w ≤ M w k := Nat.le_mul_of_pos_left _ (by positivity)
  have hp := depth_pos w
  rw [ratio,hd,he,ratio,Descent.forward,lam,tau]
  simp only [Nat.cast_mul,Nat.cast_add,Nat.cast_sub hm,Nat.cast_ofNat,
    Descent.offset,if_true,Int.cast_ofNat]
  unfold M
  push_cast
  field_simp
  ring

theorem scaled_flip (hh : secondDepth u * secondDepth v = 3 * depth u * depth v) :
    3 * ratio v = 27 / (3 * ratio u) := by
  have hu := depth_pos u
  have hv := depth_pos v
  have he := secondDepth_pos u
  have ht : (secondDepth u : ℚ) * secondDepth v = 3 * depth u * depth v := by
    exact_mod_cast hh
  unfold ratio
  field_simp
  linarith

theorem Admissible.scaled_G (hw : Admissible w)
    (hs : Descent.Switch (Descent.forward false h (3 * ratio w))) :
    Interior (G w (h+1)) ∧ 3 * ratio (G w (h+1)) = 27 / Descent.forward false h (3 * ratio w) := by
  rw [← hw.scaled_F] at hs ⊢
  have hq := ratio_gt_iff.mp (show 3/2 < ratio (F w (h+1)) by linarith [hs.1])
  have ht : 3 * depth (F w (h+1)) < 2 * secondDepth (F w (h+1)) := by
    exact_mod_cast (show 3 * (depth (F w (h+1)) : ℚ) < 2 * secondDepth (F w (h+1)) by linarith)
  have hf := hw.FG (k := h+1) (by omega)
  have hg := hf.1.mpr ht
  exact ⟨(hw.blockG (by omega) hg).2.2,scaled_flip (hf.2 hg)⟩

theorem Admissible.scaled_D (hw : Admissible w) (hk : 1 ≤ k) :
    3 * ratio (D w k) = 27 / Descent.forward true k (3 * ratio w) := by
  rw [← hw.scaled_E hk]
  exact scaled_flip (hw.ED hk)

end WittCarryAtlas.Ratios
