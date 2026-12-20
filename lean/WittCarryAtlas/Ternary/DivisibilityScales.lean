import WittCarryAtlas.Ternary.TwoZeros

/-! # Prefix safety and the two scales before an exceptional zero -/
noncomputable section
open Polynomial

namespace WittCarryAtlas.Ternary
open Witt
local notation "𝔽" => ZMod 3
local notation "𝒫" => Polynomial (ZMod 3)
variable {w : List 𝔽} {a b c u v : 𝔽} {s n h : ℕ}

/-- Safety excludes completed exceptional edges, including the last one. -/
def Safe (w : List 𝔽) : Prop :=
  ∀ p l : List 𝔽, w = p++[0]++l → ¬exceptionalStep p

theorem safe_nil : Safe [] := by
  intro p l he
  simp at he

theorem Safe.prefix {l : List 𝔽} (hw : Safe (w++l)) : Safe w := by
  intro p t he
  exact hw p (t++l) (by rw [he,List.append_assoc (p++[0])])

theorem safe_snoc : Safe (w++[b]) ↔ Safe w ∧ (b = 0 → ¬exceptionalStep w) := by
  constructor
  · exact fun hs => ⟨hs.prefix,fun hb => hs w [] (by rw [hb,List.append_nil])⟩
  · rintro ⟨hs,hb⟩ p l he
    rcases l.eq_nil_or_concat with rfl|⟨l,c,rfl⟩
    · rw [List.append_nil,List.append_singleton_inj] at he
      exact he.1 ▸ hb he.2
    · rw [List.concat_eq_append,← List.append_assoc,List.append_singleton_inj] at he
      exact hs p l he.1

theorem Safe.unit (hw : Safe w) (hb : b ≠ 0) : Safe (w++[b]) :=
  safe_snoc.mpr ⟨hw,fun he => (hb he).elim⟩

theorem safe_zero : Safe (w++[0]) ↔ Safe w ∧ ¬exceptionalStep w := by
  simp only [safe_snoc,forall_const]

theorem no_unit_zero (w : List 𝔽) : ¬unitEnd (w++[0]) := by
  rintro ⟨p,b,hb,he⟩
  exact hb (List.append_singleton_inj.mp he).2.symm

def P (w : List 𝔽) : ℕ :=
  match w.getLast? with
  | none => 4
  | some b => if b = 0 then min (4*depth w) (3*secondDepth w.dropLast)
              else min (3*depth w) (2*secondDepth w)

def Q (w : List 𝔽) : ℕ :=
  match w.getLast? with
  | none => 2
  | some b => if b = 0 then 2*min (depth w.dropLast) (secondDepth w.dropLast)
              else min (2*depth w) (secondDepth w)

theorem unit_scales (w : List 𝔽) (hb : b ≠ 0) :
    P (w++[b]) = min (3*depth (w++[b])) (2*secondDepth (w++[b])) ∧
    Q (w++[b]) = min (2*depth (w++[b])) (secondDepth (w++[b])) := by
  simp only [P,Q,List.getLast?_concat,if_neg hb,and_self]

theorem unitEnd.scales (hw : unitEnd w) :
    P w = min (3*depth w) (2*secondDepth w) ∧ Q w = min (2*depth w) (secondDepth w) := by
  obtain ⟨p,b,hb,rfl⟩ := hw
  exact unit_scales p hb

theorem zero_scales (w : List 𝔽) :
    P (w++[0]) = min (4*depth (w++[0])) (3*secondDepth w) ∧
    Q (w++[0]) = 2*min (depth w) (secondDepth w) := by
  simp only [P,Q,List.getLast?_concat,List.dropLast_concat,if_true,and_self]

/-- Retain the entry stem for E. No disjointness of the carry predicates is needed. -/
def zeroClass (w : List 𝔽) : Prop :=
  (stateC w ∧ P w = 4*depth w ∧ Q w = 2*depth w) ∨
  (∃ h, stateE w h ∧ 2*depth w < 3*h ∧ P w = min (4*depth w) (3*h) ∧
    Q w = 2*min (depth w) h ∧ ∃ p, w = p++[0] ∧ unitEnd p ∧ secondDepth p = h) ∨
  (∃ h, stateO w h ∧ 2*depth w < 3*h ∧ P w = 4*depth w ∧ Q w = 2*depth w)

theorem zeroClass.start : zeroClass [] := by
  left
  rw [initial_depth]
  exact ⟨stateC.initial,rfl,rfl⟩

theorem zeroClass.advance (hz : zeroClass w) :
    depth w < secondDepth w ∧ depth (w++[0]) = depth w ∧
    P (w++[0]) = 4*depth w ∧ Q (w++[0]) = 2*depth w ∧ zeroClass (w++[0]) := by
  have hp := depth_pos w
  have data : 4*depth w < 3*secondDepth w ∧ depth (w++[0]) = depth w ∧
      (stateC (w++[0]) ∨ ∃ h, stateO (w++[0]) h ∧ 2*depth w < 3*h) := by
    rcases hz with ⟨hc,_⟩|⟨h,he,hl,_⟩|⟨h,ho,hl,_⟩
    · have := hc.high
      exact ⟨by omega,hc.zero.1,.inl hc.zero.2⟩
    · have ht := he.zero
      split at ht
      · rename_i hx
        have := he.small hx
        exact ⟨by omega,ht.1,.inl ht.2⟩
      · have := he.large (by omega)
        exact ⟨by omega,(zero_unequal (w := w) (by omega)).trans (min_eq_left (by omega)),
          .inr ⟨_,ht,hl⟩⟩
    · have ht := ho.zero
      rw [if_pos (by omega)] at ht
      have := ho.second
      exact ⟨by omega,ht.1,.inl ht.2⟩
  obtain ⟨hl,hd,hh⟩ := data
  obtain ⟨hs,hq⟩ := zero_scales w
  rw [min_eq_left (by omega)] at hs hq
  refine ⟨by omega,hd,by omega,hq,?_⟩
  rcases hh with hc|⟨h,ho,hx⟩
  · exact .inl ⟨hc,hs,by omega⟩
  · exact .inr (.inr ⟨_,ho,by omega,hs,by omega⟩)

theorem unitEnd.zero_class (hw : unitEnd w) (hn : ¬exceptionalStep w) :
    zeroClass (w++[0]) := by
  obtain ⟨hs,hq⟩ := zero_scales w
  have hz := hw.regular.zero
  split at hz
  · have hp := depth_pos w
    have hx := lt_of_not_ge (mt (exceptional_iff hw).1.mpr hn)
    have ht : 2*depth (w++[0]) < 3*secondDepth w ∧
        min (depth w) (secondDepth w) = min (depth (w++[0])) (secondDepth w) := by
      by_cases he : depth w = secondDepth w
      · have hv : Van (A (w++[0])) (depth w) := by
          rw [A,U_append_zero]
          exact (depth_first w).1.add ((second_first w).1.cut he.le)
        have : depth w ≤ depth (w++[0]) := ENat.coe_le_coe.mp (le_trans hv (d_eq_natTrailingDegree _).le)
        omega
      · have hh := zero_unequal he
        have := hz.1
        omega
    exact .inr (.inl ⟨_,hz,ht.1,hs,by rw [hq,ht.2],w,rfl,hw,rfl⟩)
  · exact .inl ⟨hz.2,by omega,by omega⟩

theorem Safe.cases (hs : Safe w) : unitEnd w ∨ zeroClass w := by
  induction w using List.reverseRec with
  | nil => exact .inr zeroClass.start
  | append_singleton p b ih =>
    by_cases hb : b = 0
    · subst b
      obtain ⟨hp,hn⟩ := safe_zero.mp hs
      rcases ih hp with hw|hz
      · exact .inr (hw.zero_class hn)
      · exact .inr hz.advance.2.2.2.2
    · exact .inl ⟨_,_,hb,rfl⟩

theorem Safe.zero_class (hs : Safe w) (hn : ¬unitEnd w) : zeroClass w :=
  hs.cases.resolve_left hn


theorem Safe.scale_bounds (hs : Safe w) : P w ≤ 4*depth w ∧ Q w ≤ 2*depth w := by
  rcases hs.cases with hu|⟨_,hp,hq⟩|⟨_,_,_,hp,hq,_⟩|⟨_,_,_,hp,hq⟩
  · obtain ⟨hp,hq⟩ := hu.scales
    omega
  all_goals omega

private theorem R_step (hw : unitEnd w) (hb : b ≠ 0) :
    P (w++[b]) = 3*Q w ∧ Q (w++[b]) = P w := by
  obtain ⟨hp,hq⟩ := hw.scales
  obtain ⟨hp',hq'⟩ := unit_scales w hb
  have hr := hw.regular
  rcases lt_or_ge (2*secondDepth w) (3*depth w) with hl|hl
  · obtain ⟨hd,he⟩ := hr.below_three_halves hb hl
    omega
  have he := (hr.reset hb hl).1
  have hd := unit_depth_ge (w := w) hb
  rcases lt_or_ge (secondDepth w) (2*depth w) with hh|hh
  · have := depth_below hb hh
    omega
  · omega

theorem Safe.scale_unit (hs : Safe w) (hb : b ≠ 0) :
    P (w++[b]) = 3*Q w ∧ Q (w++[b]) = P w := by
  obtain ⟨hp',hq'⟩ := unit_scales w hb
  have openStep (ho : opens w b) (hp : P w = 4*depth w) (hq : Q w = 2*depth w) :
      P (w++[b]) = 3*Q w ∧ Q (w++[b]) = P w := by
    obtain ⟨hd,he,_⟩ := ho
    unfold tied at he
    omega
  rcases hs.cases with hw|⟨hc,hp,hq⟩|⟨h,he,hl,hp,hq,_⟩|⟨h,ho,hl,hp,hq⟩
  · exact R_step hw hb
  · exact openStep (hc.opening hb) hp hq
  · rcases lt_trichotomy (3*h) (4*depth w) with hx|hx|hx
    · obtain ⟨_,_,hy,hd,hu⟩ := he.left hb hx
      rcases le_or_gt (depth w) h with hh|hh
      · have := hd hh; omega
      · have := hu hh; omega
    · obtain ⟨a,ha,hm⟩ := he.2.1
      obtain ⟨hd,_,hy⟩ := he.boundary hb hx hm ha
      split at hy
      · have ht := hy.1; unfold tied at ht; omega
      · omega
    · exact openStep (he.opening hb hx) (by omega) (by omega)
  · exact openStep (ho.opening hb hl) hp hq

/-- No safety hypothesis on the child, even if this zero is exceptional. -/
theorem Safe.scale_zero (hs : Safe w) :
    P (w++[0]) ≤ 3*Q w ∧ Q (w++[0]) ≤ P w ∧
    P (w++[0]) ≤ 4*depth w ∧ Q (w++[0]) ≤ 2*depth w := by
  rcases hs.cases with hw|hz
  · obtain ⟨hp,hq⟩ := hw.scales
    obtain ⟨hu,hv⟩ := zero_scales w
    by_cases ht : depth w < depth (w++[0])
    · have := zero_rise ht; omega
    · omega
  · obtain ⟨_,_,hu,hv,_⟩ := hz.advance
    rcases hz with ⟨_,hp,hq⟩|⟨_,_,hl,hp,hq,_⟩|⟨_,_,_,hp,hq⟩ <;> omega

theorem Safe.scale_even (hs : Safe w) : 2 ∣ P w ∧ 2 ∣ Q w := by
  induction w using List.reverseRec with
  | nil => change 2 ∣ 4 ∧ 2 ∣ 2; decide
  | append_singleton w b ih =>
    have hw := hs.prefix
    obtain ⟨hp,hq⟩ := ih hw
    by_cases hb : b = 0
    · subst b
      obtain ⟨hu,hv⟩ := zero_scales w
      rcases hw.cases with he|hz
      · have := he.scales.2
        have := hw.scale_zero.2.2.1
        omega
      · have := hz.advance.2.2.1
        omega
    · obtain ⟨hu,hv⟩ := hw.scale_unit hb
      omega

end WittCarryAtlas.Ternary
