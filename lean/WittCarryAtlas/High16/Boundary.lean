import WittCarryAtlas.High16.Below

/-! Reading the degree 5m coefficient selects the high side. -/
noncomputable section
namespace WittCarryAtlas.High16
open Polynomial Witt
open Ternary hiding P Van
open Transport (Van P)
local notation "𝔽" => ZMod 3
variable {w : List 𝔽} {r : P}

private theorem response_head {m : ℕ} {s d q f : P}
    (hs : HasOrder s m) (hd : Van (5*m) d) (hq : Van (7*m+1) q)
    (hf : Van (7*m+1) (f-(s^2*d+q))) :
    Van (7*m) f ∧ f.coeff (7*m) = d.coeff (5*m) := by
  have h := hf.add hq
  rw [← sub_sub,sub_add_cancel] at h
  have v : Van (2*m) (s^2) := hs.sq.ge
  have hv := (h.lower (by omega : 7*m ≤ _)).add ((v.mul hd).lower (by omega))
  rw [sub_add_cancel] at hv
  have e := le_order_iff.mp h (7*m) (by omega)
  rw [coeff_sub,sub_eq_zero,show 7*m = 2*m+5*m by omega,coeff_mul_of_order_ge v hd,
    hs.coeff_sq,unit_sq hs.coeff_ne_zero,one_mul] at e
  rw [show 7*m = 2*m+5*m by omega]
  exact ⟨by rwa [show 2*m+5*m = 7*m by omega],e⟩

theorem fifth_coeff {m : ℕ} {s : P} (hs : HasOrder s m) :
    (s^5).coeff (5*m) = s.coeff m := by
  rw [show s^5 = (s^2)^2*s by ring,show 5*m = 2*(2*m)+m by omega,
    hs.sq.sq.coeff_mul hs,hs.sq.coeff_sq,hs.coeff_sq,unit_sq hs.coeff_ne_zero,one_pow,one_mul]

theorem Covered.heads (h : Covered w) (hr : represents w r) (hd : matched w r) :
    let m := depth w
    let c := (testPoly w r).coeff (5*m)
    (Van (7*m) (fastResponse w) ∧ (fastResponse w).coeff (7*m) = c-(A w).coeff m) ∧
    (Van (7*m) (companionResponse w) ∧ (companionResponse w).coeff (7*m) = c) := by
  have hp := h.tie.pos
  have vs : Van (depth w) (A w) := h.tie.first.ge
  obtain ⟨hf,hg⟩ := h.matched_pair hr hd
  have vq := (h.cubic_bound hr hd).lower (by omega : 7*depth w+1 ≤ _)
  have vd := Transport.Van.sub hd (vs.pow 5)
  have f := response_head h.tie.first vd vq (hf.lower (by omega))
  rw [coeff_sub,fifth_coeff h.tie.first] at f
  exact ⟨f,response_head h.tie.first hd vq (hg.lower (by omega))⟩

private theorem strict_iff {f : P} {m n : ℕ} (hf : HasOrder f n) (hv : Van m f) :
    m < n ↔ f.coeff m = 0 := by
  have hl : m ≤ n := ENat.coe_le_coe.mp (hv.trans hf.le)
  exact ⟨fun h => (hasOrder_iff.mp hf).1 _ h,fun h =>
    lt_of_le_of_ne hl (fun e => hf.coeff_ne_zero (e ▸ h))⟩

/-- The two equivalences include the case where matching already failed below 5m. -/
theorem Covered.sides (h : Covered w) (hr : represents w r) :
    let m := depth w
    let c := (testPoly w r).coeff (5*m)
    (7*m < (depths w m).d ↔ matched w r ∧ c = (A w).coeff m) ∧
    (7*m < (depths w m).g ↔ matched w r ∧ c = 0) := by
  dsimp only
  by_cases hd : matched w r
  · obtain ⟨⟨vf,ef⟩,⟨vg,eg⟩⟩ := h.heads hr hd
    have of' : HasOrder (fastResponse w) (depths w (depth w)).d := d_eq_natTrailingDegree _
    have og : HasOrder (companionResponse w) (depths w (depth w)).g := d_eq_natTrailingDegree _
    rw [strict_iff of' vf,strict_iff og vg,ef,eg,sub_eq_zero]
    simp only [hd,true_and,and_self]
  · obtain ⟨hl,hf,hg⟩ := h.unmatched hr hd
    simp only [hd,false_and,iff_false]
    omega

theorem Covered.high_iff (h : Covered w) (hr : represents w r) :
    highStem w ↔ matched w r ∧
      ((testPoly w r).coeff (5*depth w) = 0 ∨
       (testPoly w r).coeff (5*depth w) = (A w).coeff (depth w)) := by
  obtain ⟨hf,hg⟩ := h.sides hr
  rw [highStem,lt_max_iff,hf,hg,← and_or_left,or_comm]

end WittCarryAtlas.High16
