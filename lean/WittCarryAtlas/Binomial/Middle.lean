import WittCarryAtlas.Binomial.TieGap

/-! # Scaling strict margins and finishing between two and three -/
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

/-- All positive integral linear margins grow with the same multiplier. -/
theorem Band.inflate (hw : Band w) (h : ℕ) :
    ∃ z k, Band z ∧ h ≤ k ∧ depth z = k*depth w ∧ secondDepth z = k*secondDepth w ∧
      lowSign z = lowSign w ∧ secondSign z = secondSign w ∧ Gap z h := by
  let p : Choice := (⟨-lowSign w,neg_ne_zero.mpr (low_ne _)⟩,
    ⟨-secondSign w,neg_ne_zero.mpr (high_ne _)⟩)
  let ps := List.replicate h p
  have he : ps++[p] = p::ps := by rw [← List.replicate_succ',List.replicate_succ]
  obtain ⟨hu,hd,hb,_⟩ := hw.turns_data (p::ps)
  obtain ⟨hx,hy⟩ := hw.last_signs ps p
  rw [he] at hx hy
  refine ⟨_,_,hu,?_,hd,hb,by simpa [p] using hx,by simpa [p] using hy,?_⟩
  · exact le_trans (by simp [ps]) (Nat.lt_pow_self (by decide : 1 < 18)).le
  · apply (hw.turns_gap p ps (gap_one w)).cut
    apply le_trans _ (Nat.le_mul_of_pos_right _ (lt_min (by decide) hw.margin_pos))
    simpa [ps] using (Nat.lt_pow_self (n := h) (by decide : 1 < 9)).le

theorem wide_interior (hl : 1 < r) (hu : r < 2) (hi : i ≠ 0) (hc : c ≠ 0)
    (h : ℕ) :
    ∃ w, Band w ∧ ratio w = r ∧ h ≤ depth w ∧ lowSign w = i ∧ secondSign w = c ∧
      Gap w h ∧ depth w+h ≤ secondDepth w ∧ secondDepth w+h ≤ 2*depth w ∧
      (3*secondDepth w < 5*depth w → 3*secondDepth w+h ≤ 5*depth w) := by
  obtain ⟨w,hw,rfl,_,hx,hy,_⟩ := interior_gap hl hu hi hc h h
  obtain ⟨z,k,hz,hk,hd,he,hα,hβ,hg⟩ := hw.inflate h
  have hp := depth_pos w
  have ht := hw.2.2.1
  have hs := hw.2.2.2
  have ha := Nat.mul_le_mul_left k ht
  have hb := Nat.mul_le_mul_left k hs
  rw [Nat.mul_succ] at ha hb
  rw [mul_left_comm k 2] at hb
  refine ⟨_,hz,?_,hk.trans (hd.symm ▸ Nat.le_mul_of_pos_right k hp),hα.trans hx,hβ.trans hy,
    hg,by omega,by omega,?_⟩
  · have hd' : (0:ℚ) < depth z := by exact_mod_cast depth_pos z
    have hp' : (0:ℚ) < depth w := by exact_mod_cast hp
    rw [ratio,ratio,div_eq_div_iff hd'.ne' hp'.ne',hd,he]
    push_cast
    ring
  · rw [he,hd,mul_left_comm 3 k,mul_left_comm 5 k]
    intro hv
    have := Nat.mul_le_mul_left k (Nat.lt_of_mul_lt_mul_left hv)
    rw [Nat.mul_succ] at this
    omega

theorem middle_step (hw : Band w) (hg : Gap w h) (hh : 0 < h)
    (hl : depth w+h ≤ secondDepth w) (hu : secondDepth w+h ≤ 2*depth w)
    (hi : i ≠ 0) :
    let u := block w i++[1]
    Safe u ∧ unitEnd u ∧ depth u = 6*depth w ∧ secondDepth u = 9*secondDepth w ∧
      lowSign u = -i ∧ secondSign u = secondSign w ∧ Gap u h := by
  obtain ⟨hs,hd,he,_⟩ := hw.block_data hi
  obtain ⟨ha,hb⟩ := hw.block_windows hi
  obtain ⟨hx,hy⟩ := hg.jets
  have hv := ((hx.sq (low_ne w)).third.scale (-i))
  rw [mul_one,← Nat.mul_assoc] at hv
  have hj : Jet (B (block w i)) (6*depth w) (-i) h := by
    rw [show 6 = 2*3 by rfl,pow_mul (A w) 2 3] at hb
    exact hv.transfer hb (by omega)
  have hk := hy.third.transfer ha (by omega)
  have hg₁ : Van (A (block w i++[1]) - B (block w i)) (2*depth (block w i)) := by
    rw [A,U_append_sign _ (Or.inl rfl),sub_right_comm,sub_self]
    exact (Van.zero _).sub (((depth_first _).1.pow 2).left _)
  have := hs.2.1.scales.1
  have hg₂ := hs.1.unit_cube hs.2.1 one_ne_zero (n := 9*secondDepth w+h)
    (by omega) (by omega) (by omega)
  have h₁ := hj.transfer hg₁ (by omega)
  have h₂ := hk.third.transfer hg₂ (by omega)
  rw [← Nat.mul_assoc] at h₂
  exact ⟨hs.1.unit one_ne_zero,end_unit _ one_ne_zero,
    jet_pair h₁ h₂ (neg_ne_zero.mpr hi) (high_ne _) hh⟩

theorem middle_gap (hl : 2 < r) (hu : r < 3) (hi : i ≠ 0) (hc : c ≠ 0)
    (n h : ℕ) (hh : 0 < h) :
    ∃ w, Safe w ∧ unitEnd w ∧ ratio w = r ∧ n ≤ depth w ∧ lowSign w = i ∧
      secondSign w = c ∧ Gap w h := by
  obtain ⟨w,hw,hr,hn,_,hy,hg,h₁,h₂,_⟩ := wide_interior (r := 2*r/3)
    (by linarith) (by linarith) one_ne_zero hc (max n h)
  obtain ⟨hs,hu',hd,he,hx,hy',hg'⟩ := middle_step hw hg (by omega) h₁ h₂ (neg_ne_zero.mpr hi)
  refine ⟨_,hs,hu',?_,by omega,hx.trans (neg_neg i),hy'.trans hy,hg'.cut (by omega)⟩
  rw [ratio,hd,he]
  have hp : (0:ℚ) < depth w := by exact_mod_cast depth_pos w
  rw [ratio,div_eq_iff hp.ne'] at hr
  push_cast
  rw [hr]
  field_simp
  ring

end WittCarryAtlas.Binomial
