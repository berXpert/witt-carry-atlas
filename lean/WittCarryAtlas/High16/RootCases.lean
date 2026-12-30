import WittCarryAtlas.High16.Boundary

/-! Balanced starts, ordinary windows and the exact short-window test. -/
noncomputable section
namespace WittCarryAtlas.High16
open Polynomial Witt
open Ternary hiding P Van
open Transport (Van P)
open Companion16
local notation "𝔽" => ZMod 3
variable {w z y : List 𝔽} {a b c : 𝔽}

theorem Tie.balanced (t : Tie w (depth w)) :
    ¬highStem w ↔ (depths w (depth w)).d = (depths w (depth w)).g := by
  have ht : tied w := natTrailingDegree_eq_of_trailingDegree_eq_some t.second
  have hb : IsSign (trigger w) := sq_eq_one_iff.mp (unit_sq ht.trigger_ne)
  have pair : Separation _ _ (depths w (depth w)).d (depths w (depth w)).g _ _ :=
    from_stem t.stem t.window (t.branches hb) (word_order _) (word_order _)
  have := pair.depth
  unfold highStem
  omega

theorem Tie.mirror_of_not_high (t : Tie w (depth w)) (hn : ¬highStem w)
    (path : List Bool) :
    (depths (walk w (depth w) path) (2^path.length*depth w)).swap =
      depths (walk w (depth w) (path.map (!·))) (2^path.length*depth w) := by
  have hp := t.pos
  exact t.mirror (by unfold highStem at hn; omega) (t.balanced.mp hn) path

theorem ordinary_represents (hs : Safe (z++[a]++[b])) (ha : a ≠ 0) (hb : b ≠ 0)
    (ht : tied (z++[a]++[b])) (hn : ¬shortPrefix z) :
    represents (z++[a]++[b]) 0 := by
  rw [represents,sub_zero]
  exact ordinary_defect hs ha hb ht hn

theorem short_represents (hs : Safe (y++[c]++[a]++[b])) (hn : ¬unitEnd y)
    (hc : c ≠ 0) (ha : a ≠ 0) (hb : b ≠ 0) (ht : tied (y++[c]++[a]++[b])) :
    represents (y++[c]++[a]++[b]) (A y^27) := by
  obtain ⟨hm,hv⟩ := short_defect hs hn hc ha hb ht
  rw [represents,hm,show 6*(6*depth y) = 36*depth y by omega]
  exact hv

theorem short_high_iff (hs : Safe (y++[c]++[a]++[b])) (hn : ¬unitEnd y)
    (hc : c ≠ 0) (ha : a ≠ 0) (hb : b ≠ 0) (ht : tied (y++[c]++[a]++[b])) :
    let v := y++[c]++[a]++[b]
    let d := A v^2 * delayedChild v - A y^27
    highStem v ↔ Van (5*depth v) d ∧
      (d.coeff (5*depth v) = 0 ∨ d.coeff (5*depth v) = (A v).coeff (depth v)) :=
  (covered_safe hs ht).high_iff (short_represents hs hn hc ha hb ht)

theorem matched_zero (w : List 𝔽) : matched w 0 ↔ 3*depth w ≤ delay w := by
  have he : HasOrder (delayedChild w) (delay w) := d_eq_natTrailingDegree _
  have ha : HasOrder (A w) (depth w) := d_eq_natTrailingDegree _
  rw [matched,testPoly,sub_zero,Van,show (A w^2 * delayedChild w).trailingDegree =
    ↑(2*depth w + delay w) from ha.sq.mul he,ENat.coe_le_coe]
  omega

theorem Covered.zero_sides (h : Covered w) (hr : represents w 0) :
    let m := depth w
    (7*m < (depths w m).d ↔ delay w = 3*m ∧
      (delayedChild w).coeff (3*m) = (A w).coeff m) ∧
    (7*m < (depths w m).g ↔ 3*m < delay w) := by
  dsimp only
  obtain ⟨hf,hg⟩ := h.sides hr
  rw [hf,hg,matched_zero,testPoly,sub_zero]
  have he : HasOrder (delayedChild w) (delay w) := d_eq_natTrailingDegree _
  rcases lt_trichotomy (delay w) (3*depth w) with hk|hk|hk
  · simp [hk.not_ge,hk.ne,hk.not_gt]
  · rw [hk] at he ⊢
    rw [show 5*depth w = 2*depth w+3*depth w by omega,h.tie.first.sq.coeff_mul he,
      h.tie.first.coeff_sq,unit_sq h.tie.first.coeff_ne_zero,one_mul]
    simp [he.coeff_ne_zero]
  · have hv := (hasOrder_iff.mp (h.tie.first.sq.mul he)).1 (5*depth w) (by omega)
    simp [hv,h.tie.first.coeff_ne_zero.symm,hk,hk.le,hk.ne.symm]

theorem ordinary_sides (hs : Safe (z++[a]++[b])) (ha : a ≠ 0) (hb : b ≠ 0)
    (ht : tied (z++[a]++[b])) (hn : ¬shortPrefix z) :
    let v := z++[a]++[b]
    let m := depth v
    (7*m < (depths v m).d ↔ delay v = 3*m ∧
      (delayedChild v).coeff (3*m) = (A v).coeff m) ∧
    (7*m < (depths v m).g ↔ 3*m < delay v) :=
  (covered_safe hs ht).zero_sides (ordinary_represents hs ha hb ht hn)

end WittCarryAtlas.High16
