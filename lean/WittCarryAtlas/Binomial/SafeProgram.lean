import WittCarryAtlas.Ratios.Realization
import WittCarryAtlas.Binomial.Iterate

/-! # Safe interpretation of the central programs -/
noncomputable section
open Polynomial

namespace WittCarryAtlas.Binomial
open Witt Ternary
local notation "𝔽" => ZMod 3
local notation "𝒫" => Polynomial (ZMod 3)
variable {w : List 𝔽} {i c : 𝔽} {a b n h : ℕ}
open Ratios
variable {r : ℚ}
set_option maxHeartbeats 1000000

private theorem safe_stem (hs : Safe w) (hr : Ratios.Range w) (n : ℕ) :
    Safe (stem w n) ∧ Ratios.Range (stem w n) := by
  induction n with
  | zero => exact ⟨hs,hr⟩
  | succ n ih =>
    have := ih.2.2.1
    exact ⟨(ih.1.zero_of_ne (by omega)).unit one_ne_zero,ih.2.next⟩

private theorem safe_arms (hs : Safe w) (hw : Wing w n) :
    Safe (Z (leftArm w)) ∧ Safe (Z (rightArm w)) := by
  obtain ⟨hy,hl,hu⟩ := hw.2
  have := hw.1.1.2.1
  have hi : Safe (I w) := (hs.zero_of_ne (by omega)).unit one_ne_zero
  constructor
  · obtain ⟨hd,_⟩ := hw.pair
    have hz : Safe (Y w) := by
      apply safe_zero.mpr
      refine ⟨hi.unit one_ne_zero,fun h => ?_⟩
      have : 3*depth (S w) ≤ 2*depth (Y w) := h.2.2
      omega
    obtain ⟨hx,he⟩ := hw.left
    exact Safe.zero_of_ne (w := leftArm w) (hz.unit one_ne_zero) (by omega)
  · have h2 : (2 : 𝔽) ≠ 0 := by decide
    obtain ⟨hx,he⟩ := hw.right
    exact Safe.zero_of_ne (w := rightArm w) (((hi.unit h2).unit h2).unit h2) (by omega)

theorem safe_interpret {p : List Descent.Block} (hl : Descent.Legal p r) :
    Safe (interpret p) := by
  induction p generalizing r with
  | nil =>
    have h2 : (2 : 𝔽) ≠ 0 := by decide
    exact ((safe_nil.unit one_ne_zero).unit h2).unit one_ne_zero
  | cons q p ih =>
    obtain ⟨e,k,b⟩ := q
    obtain ⟨y,ht,_,ha,_⟩ := hl
    have hw := (interpret_legal ht).1
    have arms (j : ℕ) (hj : 1 ≤ j) :=
      safe_arms (safe_stem (ih ht) hw.range j).1 (hw.wing hj).1
    cases e
    · have hu := (arms (k+1) (by omega)).1.unit one_ne_zero
      cases b
      · exact hu.unit one_ne_zero
      · exact hu
    · have hu := (arms k (ha.resolve_left (by decide))).2.unit one_ne_zero
      cases b
      · exact hu.unit one_ne_zero
      · exact hu

private theorem central_band (hl : 4/3 < r) (hu : r < 2) :
    ∃ w, Band w ∧ ratio w = r := by
  obtain ⟨p,hp⟩ := Descent.program_exists
    (show Descent.Central (3*r) from ⟨by linarith,by linarith⟩)
  obtain ⟨_,he,hi⟩ := interpret_legal hp
  have hn : p ≠ [] := by
    rintro rfl
    change 3*r = 6 at hp
    linarith
  obtain ⟨hw,ha,hb⟩ := hi hn
  exact ⟨_,⟨safe_interpret hp,hw,by omega,hb⟩,by linarith⟩

theorem safe_band (hl : 1 < r) (hu : r < 2) :
    ∃ w, Band w ∧ ratio w = r := by
  rcases lt_or_ge (4/3) r with hh|hh
  · exact central_band hh hu
  have hp : 0 < r := by linarith
  obtain ⟨w,hw,hr⟩ := central_band (r := 2/r)
    ((lt_div_iff₀ hp).mpr (by linarith)) ((div_lt_iff₀ hp).mpr (by linarith))
  have hx : S w = block w 1 := by simp [S,I,Z,block]
  refine ⟨S w,hx.symm ▸ (hw.block_data one_ne_zero).1,?_⟩
  rw [pair_ratio hw.2.1 (ratio_gt_iff.mpr (by rw [one_mul]; exact_mod_cast hw.2.2.1))
    (ratio_lt_iff.mpr (by exact_mod_cast hw.2.2.2)),hr]
  field_simp

/-- Any two independent leading signs and both requested lower bounds,
with the original rational value. -/
theorem interior_gap (hl : 1 < r) (hu : r < 2) (hi : i ≠ 0) (hc : c ≠ 0) (n h : ℕ) :
    ∃ w, Band w ∧ ratio w = r ∧ n ≤ depth w ∧ lowSign w = i ∧ secondSign w = c ∧ Gap w h := by
  obtain ⟨w,hw,rfl⟩ := safe_band hl hu
  obtain ⟨z,hz,hd,he,hx,hy,hg⟩ := hw.deep hi hc n h
  refine ⟨z,hz,?_,hd,hx,hy,hg⟩
  have hp : (0:ℚ) < depth w := by exact_mod_cast depth_pos w
  have hq : (0:ℚ) < depth z := by exact_mod_cast depth_pos z
  rw [ratio,ratio,div_eq_div_iff hq.ne' hp.ne',mul_comm,mul_comm (secondDepth w : ℚ)]
  exact_mod_cast he.symm

end WittCarryAtlas.Binomial
