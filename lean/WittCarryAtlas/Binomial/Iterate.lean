import WittCarryAtlas.Binomial.Return

/-! # Arbitrary signed returns

The list order is chronological. Excess uses each word's own matching sign.
The final signs can be prescribed separately, even when the slope is fixed.
-/
noncomputable section
open Polynomial

namespace WittCarryAtlas.Binomial
open Witt Ternary
local notation "𝔽" => ZMod 3
local notation "𝒫" => Polynomial (ZMod 3)
variable {w : List 𝔽} {i c : 𝔽} {a b n h : ℕ}

/-- A pair of digits, each independently nonzero. -/
abbrev Choice := {x : 𝔽 // x ≠ 0} × {x : 𝔽 // x ≠ 0}

/-- Apply the head first. -/
def turns (w : List 𝔽) : List Choice → List 𝔽
  | [] => w
  | p::ps => turns (turn w p.1 p.2) ps

def Gap (w : List 𝔽) (h : ℕ) := Van (unitA w-1) h ∧ Van (unitB w-1) h

theorem gap_one (w : List 𝔽) : Gap w 1 := by
  constructor
  · exact Van.of_eq fun j hj => by
      rw [show j = 0 by omega,coeff_one_zero]
      exact (normalize (depth_first w)).2
  · exact Van.of_eq fun j hj => by
      rw [show j = 0 by omega,coeff_one_zero]
      exact (normalize (second_first w)).2

theorem Gap.cut (hg : Gap w h) (hn : n ≤ h) : Gap w n := ⟨hg.1.cut hn,hg.2.cut hn⟩

theorem Band.turn_gap (hw : Band w) (hi : i ≠ 0) (hc : c ≠ 0) (hg : Gap w h) :
    Gap (turn w i c) (min (9*h) (margin w)) :=
  common_gap hg.1 hg.2 (hw.turn_units hi hc).1 (hw.turn_units hi hc).2

theorem Band.turn_excess (hw : Band w) (hi : i ≠ 0) (hc : c ≠ 0) (a b : ℕ) :
    min (9*wordExcess w a b) (margin w : ℕ∞) ≤ wordExcess (turn w i c) a b ∧
    (9*wordExcess w a b < (margin w : ℕ∞) →
      wordExcess (turn w i c) a b = 9*wordExcess w a b) :=
  transfer (a := a) (b := b) (normalize (depth_first w)).2 (normalize (second_first w)).2
    (hw.turn_units hi hc).1 (hw.turn_units hi hc).2

theorem Band.turns_data (hw : Band w) (ps : List Choice) :
    Band (turns w ps) ∧ depth (turns w ps) = 18^ps.length * depth w ∧
    secondDepth (turns w ps) = 18^ps.length * secondDepth w ∧
    margin (turns w ps) = 18^ps.length * margin w := by
  induction ps generalizing w with
  | nil => simp [turns,hw]
  | cons p ps ih =>
    obtain ⟨hu,hd,he,_,_,hl⟩ := hw.turn_data p.1.property p.2.property
    simpa only [turns,List.length_cons,pow_succ,mul_assoc,hd,he,hl] using ih hu

theorem Band.strict_turns (hw : Band w) (ps : List Choice)
    (hj : 9*wordExcess w a b < (margin w : ℕ∞)) :
    wordExcess (turns w ps) a b = 9^ps.length * wordExcess w a b ∧
    9*wordExcess (turns w ps) a b < (margin (turns w ps) : ℕ∞) := by
  induction ps generalizing w with
  | nil => simp [turns,hj]
  | cons p ps ih =>
    obtain ⟨hu,_,_,_,_,hl⟩ := hw.turn_data p.1.property p.2.property
    have he := (hw.turn_excess p.1.property p.2.property a b).2 hj
    have hp := hw.margin_pos
    have h' : 9*wordExcess (turn w p.1 p.2) a b < (margin (turn w p.1 p.2) : ℕ∞) := by
      rw [he,hl]
      apply lt_of_le_of_lt (mul_le_mul_right hj.le 9)
      exact_mod_cast (by omega : 9*margin w < 18*margin w)
    simpa only [turns,List.length_cons,pow_succ,mul_assoc,he] using ih hu h'

private theorem excess_iter (hw : Band w) (ps : List Choice) {j : ℕ∞}
    (hj : j ≤ wordExcess w a b) (hm : 9*j ≤ margin w) :
    9^ps.length*j ≤ wordExcess (turns w ps) a b := by
  induction ps generalizing w j with
  | nil => simpa [turns]
  | cons p ps ih =>
    obtain ⟨hu,_,_,_,_,hl⟩ := hw.turn_data p.1.property p.2.property
    have hv := (hw.turn_excess p.1.property p.2.property a b).1
    have he := (le_min (mul_le_mul_right hj 9) hm).trans hv
    have h' : 9*(9*j) ≤ (margin (turn w p.1 p.2) : ℕ∞) := by
      rw [hl]
      apply le_trans (mul_le_mul_right hm 9)
      exact_mod_cast (by omega : 9*margin w ≤ 18*margin w)
    simpa only [turns,List.length_cons,pow_succ,mul_assoc] using ih hu he h'

/-- Nonempty return list, including infinite initial excess. -/
theorem Band.turns_excess (hw : Band w) (p : Choice) (ps : List Choice) (a b : ℕ) :
    9^ps.length * min (9*wordExcess w a b) (margin w : ℕ∞) ≤
      wordExcess (turns w (p::ps)) a b := by
  obtain ⟨hu,_,_,_,_,hl⟩ := hw.turn_data p.1.property p.2.property
  refine excess_iter hu ps (hw.turn_excess p.1.property p.2.property a b).1 ?_
  rw [hl]
  apply le_trans (mul_le_mul_right (min_le_right _ _) 9)
  exact_mod_cast (by omega : 9*margin w ≤ 18*margin w)

private theorem gap_iter (hw : Band w) (ps : List Choice)
    (hg : Gap w h) (hm : 9*h ≤ margin w) : Gap (turns w ps) (9^ps.length*h) := by
  induction ps generalizing w h with
  | nil => simpa [turns]
  | cons p ps ih =>
    obtain ⟨hu,_,_,_,_,hl⟩ := hw.turn_data p.1.property p.2.property
    have he := hw.turn_gap p.1.property p.2.property hg
    rw [min_eq_left hm] at he
    simpa only [turns,List.length_cons,pow_succ,mul_assoc] using ih hu he (by omega)

theorem Band.turns_gap (hw : Band w) (p : Choice) (ps : List Choice) (hg : Gap w h) :
    Gap (turns w (p::ps)) (9^ps.length * min (9*h) (margin w)) := by
  obtain ⟨hu,_,_,_,_,hl⟩ := hw.turn_data p.1.property p.2.property
  exact gap_iter hu ps (hw.turn_gap p.1.property p.2.property hg) (by omega)


theorem turns_last (w : List 𝔽) (ps : List Choice) (p : Choice) :
    turns w (ps++[p]) = turn (turns w ps) p.1 p.2 := by
  induction ps generalizing w with
  | nil => rfl
  | cons q ps ih => exact ih (turn w q.1 q.2)

theorem Band.last_signs (hw : Band w) (ps : List Choice) (p : Choice) :
    lowSign (turns w (ps++[p])) = -p.1.val ∧
    secondSign (turns w (ps++[p])) = -p.2.val := by
  rw [turns_last]
  obtain ⟨_,_,_,hx,hy,_⟩ := (hw.turns_data ps).1.turn_data p.1.property p.2.property
  exact ⟨hx,hy⟩

/-- Simultaneously prescribe both signs, a minimum depth and an individual
gap on each response, without changing the ratio. -/
theorem Band.deep (hw : Band w) (hi : i ≠ 0) (hc : c ≠ 0) (n h : ℕ) :
    ∃ z, Band z ∧ n ≤ depth z ∧ depth z * secondDepth w = depth w * secondDepth z ∧
      lowSign z = i ∧ secondSign z = c ∧ Gap z h := by
  let p : Choice := (⟨-i,neg_ne_zero.mpr hi⟩,⟨-c,neg_ne_zero.mpr hc⟩)
  let ps := List.replicate (max n h) p
  have he : ps++[p] = p::ps := by
    rw [← List.replicate_succ',List.replicate_succ]
  obtain ⟨hu,hd,hb,_⟩ := hw.turns_data (p::ps)
  obtain ⟨hx,hy⟩ := hw.last_signs ps p
  rw [he] at hx hy
  refine ⟨_,hu,?_,by rw [hd,hb]; ring,by simpa [p] using hx,by simpa [p] using hy,?_⟩
  · rw [hd]
    apply le_trans _ (Nat.le_mul_of_pos_right _ (depth_pos w))
    apply le_trans _ (Nat.lt_pow_self (by decide : 1 < 18)).le
    simp [ps]
    omega
  · apply (hw.turns_gap p ps (gap_one w)).cut
    apply le_trans _ (Nat.le_mul_of_pos_right _ (lt_min (by decide) hw.margin_pos))
    apply le_trans _ (Nat.lt_pow_self (by decide : 1 < 9)).le
    simp [ps]

end WittCarryAtlas.Binomial
