import WittCarryAtlas.Ternary.NoConsecutive

/-! # First positive return to a tie along a unit run -/
noncomputable section
open Polynomial

namespace WittCarryAtlas.Ternary
open Witt
local notation "𝔽" => ZMod 3
local notation "𝒫" => Polynomial (ZMod 3)
variable {w : List 𝔽} {a b c u v : 𝔽} {s n h : ℕ}

def firstReturn (w l : List 𝔽) : Prop :=
  0 < l.length ∧ tied (w++l) ∧ ∀ i : ℕ, 0 < i → i < l.length → ¬tied (w++l.take i)

private theorem two (h₁ : ¬tied (w++[b])) (h₂ : tied (w++[b]++[c])) :
    firstReturn w [b,c] := by
  refine ⟨by simp,by simpa using h₂,fun i hi hi' => ?_⟩
  simp at hi'
  have : i = 1 := by omega
  subst i
  exact h₁

theorem stateR.decline_return (hr : stateR w) (ht : tied w) (hb : b ≠ 0) (hc : c ≠ 0)
    (hn : b ≠ trigger w) :
    firstReturn w [b,c] ∧ depth (w++[b]++[c]) = 3*depth w ∧
      trigger (w++[b]++[c]) = -trigger w := by
  have hx := (hr.at_tie hb ht).2
  rw [if_neg hn] at hx
  obtain ⟨_,ht',hs⟩ := (after_unit w hb).three_halves hc hx.2.1
  obtain ⟨_,hl,hd⟩ := hr.two_depth ht.ge hb hc
  exact ⟨two hl.ne ht',hd,hs.trans hx.2.2⟩

theorem stateR.high_return (hr : stateR w) (hu : 2*depth w < secondDepth w)
    (hb : b ≠ 0) (hc : c ≠ 0) :
    firstReturn w [b,c] ∧ depth (w++[b]++[c]) = 3*depth w ∧
      trigger (w++[b]++[c]) = -b := by
  obtain ⟨_,hx,hs⟩ := hr.above_double hb hu
  obtain ⟨_,ht',hs'⟩ := (after_unit w hb).three_halves hc hx
  obtain ⟨_,hl,hd⟩ := hr.two_depth hu.le hb hc
  exact ⟨two hl.ne ht',hd,hs'.trans hs⟩

theorem stateR.cancel_pair (hr : stateR w) (hx : cancelsAt w b) (hc : c ≠ 0) :
    ¬tied (w++[b]) ∧ depth (w++[b]++[c]) = 3*depth w ∧
      2*depth (w++[b]++[c]) < secondDepth (w++[b]++[c]) := by
  obtain ⟨ht,hs⟩ := cancelsAt_iff.mp hx
  have hh := (hr.at_tie hx.1 ht).2
  rw [if_pos hs] at hh
  obtain ⟨_,hl,hd⟩ := hr.two_depth ht.ge hx.1 hc
  exact ⟨hl.ne,hd,((after_unit w hx.1).below_three_halves hc hh.2).2⟩

theorem stateR.cancel_return (hr : stateR w) (hx : cancelsAt w b)
    (hc : c ≠ 0) (hu : u ≠ 0) (hv : v ≠ 0) :
    firstReturn w [b,c,u,v] ∧ depth (w++[b,c,u,v]) = 9*depth w ∧
      trigger (w++[b,c,u,v]) = -u := by
  obtain ⟨h₁,hd,h₂⟩ := hr.cancel_pair hx hc
  obtain ⟨hf,hd',hs⟩ := (after_unit _ hc).high_return h₂ hu hv
  have h₃ := hf.2.2 1 (by simp) (by simp)
  refine ⟨⟨by simp,by simpa using hf.2.1,?_⟩,?_,by simpa using hs⟩
  · intro i hi hi'
    simp at hi'
    interval_cases i
    · exact h₁
    · simpa using h₂.ne'
    · simpa using h₃
  · rw [hd] at hd'
    simpa [show 3*(3*depth w) = 9*depth w by omega] using hd'


/-- Count actual jumps, updating the prefix at every step. -/
def cancelCount (w : List 𝔽) : List 𝔽 → ℕ
  | [] => 0
  | b::l => (if cancelsAt w b then 1 else 0) + cancelCount (w++[b]) l

private theorem noJump (ht : ¬tied w) (b : 𝔽) : ¬cancelsAt w b :=
  fun hx => ht (cancelsAt_iff.mp hx).1

/-- The block [t,1,-t,1] restores the initial trigger t. -/
theorem stateR.repeat_cancel (hr : stateR w) (ht : tied w) (n : ℕ) :
    let l := (List.replicate n [trigger w,1,-trigger w,1]).flatten
    l.length = 4*n ∧ 0 ∉ l ∧ cancelCount w l = n ∧ tied (w++l) ∧
    depth (w++l) = 9^n*depth w ∧ trigger (w++l) = trigger w := by
  induction n generalizing w with
  | zero => simpa [cancelCount] using ht
  | succ n ih =>
    have hx : cancelsAt w (trigger w) := cancelsAt_iff.mpr ⟨ht,rfl⟩
    obtain ⟨hf,hd,hs⟩ := hr.cancel_return hx one_ne_zero (neg_ne_zero.mpr ht.trigger_ne) one_ne_zero
    rw [neg_neg] at hs
    let l : List 𝔽 := [trigger w,1,-trigger w,1]
    have hr' : stateR (w++l) := by
      simpa [l] using after_unit (w++[trigger w,1,-trigger w]) one_ne_zero
    have hh := ih hr' hf.2.1
    dsimp only at hh ⊢
    change trigger (w++l) = trigger w at hs
    change depth (w++l) = 9*depth w at hd
    rw [hs,hd] at hh
    obtain ⟨hl,hz,hn,ht',hd',hs'⟩ := hh
    rw [List.replicate_succ,List.flatten_cons,← List.append_assoc]
    refine ⟨?_,?_,?_,ht',?_,hs'⟩
    · rw [List.length_append,hl]
      simp
      omega
    · simp [hz,Ne.symm ht.trigger_ne,ht.trigger_ne]
    · have h₁ : ¬tied (w++[trigger w]) := hf.2.2 1 (by simp) (by simp)
      have h₂ : ¬tied (w++[trigger w]++[1]) := by simpa using hf.2.2 2 (by simp) (by simp)
      have h₃ : ¬tied (w++[trigger w]++[1]++[-trigger w]) := by
        simpa using hf.2.2 3 (by simp) (by simp)
      simp only [List.cons_append,List.nil_append,cancelCount,if_pos hx,
        if_neg (noJump h₁ _),if_neg (noJump h₂ _),if_neg (noJump h₃ _),zero_add]
      simpa [l] using (congrArg (1 + ·) hn).trans (Nat.add_comm 1 n)
    · rw [pow_succ,mul_assoc]
      exact hd'

end WittCarryAtlas.Ternary
