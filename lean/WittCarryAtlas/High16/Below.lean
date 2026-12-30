import WittCarryAtlas.High16.Matched

/-! When the test fails before 5m, its first mismatch determines both depths. -/
noncomputable section
namespace WittCarryAtlas.High16
open Polynomial Witt
open Ternary hiding P Van
open Transport (Van P exact_add)
open Companion16
local notation "𝔽" => ZMod 3
variable {w : List 𝔽} {r : P}

private theorem below_aux {s d d' q f z : P} {n : ℕ}
    (hf : Van n (f-(s^2*(d-s^5)+q+z))) (hs : Van n (s^7))
    (hq : Van n q) (hz : Van n z) (hd : Van n (s^2*(d'-d))) :
    Van n (f-s^2*d') := by
  convert (((hf.sub hs).add hq).add hz).sub hd using 1
  ring

theorem Tie.below (t : Tie w (depth w)) (hr : represents w r) (hk : 7*depth w ≤ 3*delay w) :
    Van (7*depth w) (fastResponse w - A w^2 * testPoly w r) := by
  have ht : tied w := natTrailingDegree_eq_of_trailingDegree_eq_some t.second
  have hp : 2*depth w < delay w := (cancelsAt_iff.mpr ⟨ht,rfl⟩).2
  have ve : Van (delay w) (delayedChild w) := (d_eq_natTrailingDegree _).ge
  have vs : Van (depth w) (A w) := t.first.ge
  have hq : Van (7*depth w) (cubicTerms w) :=
    ((ve.pow 3).lower hk).add ((((vs.pow 5).mul ve).scale _).lower (by omega))
  exact below_aux (t.word_normal.1.lower (by omega)) (vs.pow 7) hq
    (((vs.mul ve).mul t.discrepancy_order).lower (by omega))
    (((vs.pow 2).mul hr.diff).lower (by omega))

theorem first_mismatch {n : ℕ} {f : P} (hf : ¬Van n f) :
    HasOrder f f.natTrailingDegree ∧ f.natTrailingDegree < n := by
  have hn : f ≠ 0 := by intro he; simp [Van,he] at hf
  have ho := trailingDegree_eq_natTrailingDegree hn
  exact ⟨ho,lt_of_not_ge fun h => hf ((ENat.coe_le_coe.mpr h).trans ho.ge)⟩

theorem Covered.unmatched (h : Covered w) (hr : represents w r) (hd : ¬matched w r) :
    let m := depth w
    let l := (testPoly w r).natTrailingDegree
    l < 5*m ∧ (depths w m).d = 2*m+l ∧ (depths w m).g = 2*m+l := by
  obtain ⟨ho,hl⟩ := first_mismatch hd
  refine ⟨hl,?_⟩
  rcases lt_or_ge (2*delay w) (5*depth w) with hk|hk
  · have h0 := h.cutoff
    obtain ⟨hf,hg⟩ := short_pair h.tie (by omega) (by omega)
    have ve : HasOrder (delayedChild w) (delay w) := d_eq_natTrailingDegree _
    have vr : Van (2*depth w+delay w+1) r := by
      have x := (h.ghost.lower (by omega : 2*depth w+delay w+1 ≤ _)).sub (Van.lower hr (by omega))
      rwa [sub_sub_cancel] at x
    have vt := exact_add (h.tie.first.sq.mul ve)
      (show Van (2*depth w+delay w+1) (-r) by unfold Van; rw [trailingDegree_neg]; exact vr)
    rw [← sub_eq_add_neg] at vt
    have eq : (testPoly w r).natTrailingDegree = 2*depth w+delay w :=
      natTrailingDegree_eq_of_trailingDegree_eq_some vt
    exact ⟨by omega,by omega⟩
  · have hv := h.tie.below hr (by omega)
    have ht := exact_add (h.tie.first.sq.mul ho) (hv.lower (by omega))
    rw [add_sub_cancel] at ht
    have hf : (depths w (depth w)).d = 2*depth w+(testPoly w r).natTrailingDegree :=
      natTrailingDegree_eq_of_trailingDegree_eq_some ht
    have he : tied w := natTrailingDegree_eq_of_trailingDegree_eq_some h.tie.second
    have hb : IsSign (trigger w) := sq_eq_one_iff.mp (unit_sq he.trigger_ne)
    have pair : Separation _ _ (depths w (depth w)).d (depths w (depth w)).g _ _ :=
      from_stem h.tie.stem h.tie.window (h.tie.branches hb) (word_order _) (word_order _)
    exact ⟨hf,(pair.depth.1 (.inl (by omega))).symm.trans hf⟩

theorem Covered.high_matched (h : Covered w) (hr : represents w r) (hh : highStem w) :
    matched w r := by
  by_contra hd
  obtain ⟨hl,hf,hg⟩ := h.unmatched hr hd
  unfold highStem at hh
  omega

end WittCarryAtlas.High16
