import WittCarryAtlas.Ternary.GapOpen

/-! # Inclusive row comparisons for traps, including entry through O -/
noncomputable section
open Polynomial

namespace WittCarryAtlas.Ternary
open Witt
local notation "𝔽" => ZMod 3
local notation "𝒫" => Polynomial (ZMod 3)
variable {w : List 𝔽} {a b c u v : 𝔽} {s n h : ℕ}

def trapRows (w : List 𝔽) :=
  rowAgree w 0 (3*secondDepth w-2*depth w) ∧
  rowAgree w 1 (9*depth w-2*secondDepth w) ∧
  rowAgree w 2 (9*secondDepth w-6*depth w)

private theorem shift_three (hb : b ≠ 0) {r s t : ℕ}
    (h₀ : rowAgree w 1 r) (h₁ : rowAgree w 2 s) (h₂ : rowAgree w 3 t)
    (hr : 3*secondDepth (w++[b])-2*depth (w++[b]) ≤ r)
    (hs : 9*depth (w++[b])-2*secondDepth (w++[b]) ≤ s)
    (ht : 9*secondDepth (w++[b])-6*depth (w++[b]) ≤ t)
    (hu : 3*secondDepth (w++[b])-2*depth (w++[b]) < 9*depth w)
    (hv : 9*depth (w++[b])-2*secondDepth (w++[b]) < 21*depth w) : trapRows (w++[b]) := by
  refine ⟨rowAgree.shift (h₀.mono hr) ?_,rowAgree.shift (h₁.mono hs) ?_,
    rowAgree.shift (h₂.mono ht) ?_⟩ <;> simp only [cutoff,if_neg hb,triplingLimit] <;> omega

private theorem below_from_R (hr : stateR w) (hb : b ≠ 0) (ht : inBand (w++[b])) :
    inBand w := by
  obtain ⟨hl,hu⟩ := ht
  rcases lt_trichotomy (2*secondDepth w) (3*depth w) with hx|hx|hx
  · have := (hr.below_three_halves hb hx).2; omega
  · exact (hu.ne (hr.three_halves hb hx).2.1).elim
  refine ⟨hx,?_⟩
  by_contra! hh
  rcases hh.eq_or_lt with he|he
  · have hy := (hr.at_tie hb he.symm).2
    split at hy <;> omega
  · have := (hr.above_double hb he).2.1; omega

private theorem trap_R (hr : stateR w) (hb : b ≠ 0) (ht : inBand (w++[b]))
    (ih : inBand w → trapRows w) : trapRows (w++[b]) := by
  obtain ⟨hl,hu⟩ := below_from_R hr hb ht
  obtain ⟨_,h₁,h₂⟩ := ih ⟨hl,hu⟩
  obtain ⟨hd,he,_⟩ := hr.middle hb hl hu
  have h₃ := hr.invariants.2.2.2 1 le_rfl
  simp only [min_eq_left hu.le,Nat.sub_self,pow_zero,mul_one] at h₃
  apply shift_three hb h₁ h₂ h₃ <;> omega

private theorem vanish_agree {f g : ℚ[X]} (hf : AtWeight f n 0) (hg : AtWeight g n 0) :
    AgreeThrough 3 n f g := by
  intro i hi
  obtain ⟨z,hz,ha⟩ := hf i hi
  obtain ⟨y,hy,hc⟩ := hg i hi
  simp only [ite_self] at ha hc
  simpa using (negligible 3).sub_mem ((negligible 3).add_mem hz ((negligible_int z).mpr ha))
    ((negligible 3).add_mem hy ((negligible_int y).mpr hc))

private theorem trap_E (he : stateE w h) (hb : b ≠ 0) (ht : inBand (w++[b])) :
    trapRows (w++[b]) := by
  obtain ⟨hl,hu⟩ := ht
  have hx : 3*h < 4*depth w := by
    rcases lt_trichotomy (3*h) (4*depth w) with hx|hx|hx
    · exact hx
    · obtain ⟨a,ha,hm⟩ := he.2.1
      have hy := (he.boundary hb hx hm ha).2.2
      split at hy
      · exact (hu.ne hy.1).elim
      · omega
    · exact (hu.ne (he.opening hb hx).2.1).elim
  obtain ⟨_,_,hy,hd,hr⟩ := he.left hb hx
  have hh : depth w ≤ h := by
    by_contra! hn
    have := hr hn; omega
  have := hd hh
  have h₁ : rowAgree w 1 (6*h) := by
    have ho := he.2.2.1
    have h₀ := (ho 0 le_rfl (2*h) (by simp; omega)).expand_three
    rw [show 2*h*3 = 6*h by omega] at h₀
    exact vanish_agree (ho 1 (by decide) _ (by simp; omega)) h₀
  have h₂ := he.2.2.2.1 1 le_rfl
  have h₃ := he.2.2.2.2 1 le_rfl
  simp only [Nat.sub_self,pow_zero,mul_one] at h₂ h₃
  apply shift_three hb h₁ h₂ h₃ <;> omega

private theorem trap_O (ho : stateO w h) (hw : windows w 1 (24*h) (48*h))
    (hb : b ≠ 0) (ht : inBand (w++[b])) : trapRows (w++[b]) := by
  obtain ⟨hl,hu⟩ := ht
  rcases lt_trichotomy (2*depth w) (3*h) with hx|hx|hx
  · exact (hu.ne (ho.opening hb hx).2.1).elim
  · have hy := (ho.boundary hb hx).1
    have h₁ := ho.2.2.2.2.2 hx 0
    have h₂ := hw.1 1 le_rfl
    have h₃ := hw.2 1 le_rfl
    norm_num at h₁ h₂ h₃
    apply shift_three hb h₁ h₂ h₃ <;> omega
  · obtain ⟨hd,he⟩ := ho.strict hb hx
    omega

theorem gapState.trap_rows (hg : gapState w) (hb : b ≠ 0) (ht : inBand (w++[b])) :
    trapRows (w++[b]) := by
  rcases hg with hc|⟨_,he⟩|⟨_,ho,hw⟩
  · exact (ht.2.ne (hc.opening hb).2.1).elim
  · exact trap_E he hb ht
  · exact trap_O ho hw hb ht

theorem trapped.rows (ht : trapped w) : trapRows w := by
  suffices h : ∀ l : List 𝔽, ∀ a : 𝔽, a ≠ 0 → inBand (l++[a]) → trapRows (l++[a]) by
    obtain ⟨⟨p,b,hb,rfl⟩,hh⟩ := ht
    exact h p b hb hh
  intro l
  induction l using List.reverseRec with
  | nil =>
    intro a ha h
    exact (h.2.ne (stateC.initial.opening ha).2.1).elim
  | append_singleton p b ih =>
    intro a ha h
    by_cases hb : b = 0
    · subst b
      exact (after_zero_strong p).trap_rows ha h
    exact trap_R (after_unit p hb) ha h (ih b hb)

end WittCarryAtlas.Ternary
