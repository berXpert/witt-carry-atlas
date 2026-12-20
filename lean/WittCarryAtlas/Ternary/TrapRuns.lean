import WittCarryAtlas.Ternary.TieCounts
import WittCarryAtlas.Witt.ZeroBranch

/-! # Signed iteration in the open middle interval -/
noncomputable section
open Polynomial

namespace WittCarryAtlas.Ternary
open Witt
local notation "𝔽" => ZMod 3
local notation "𝒫" => Polynomial (ZMod 3)
variable {w : List 𝔽} {a b c u v : 𝔽} {s n h : ℕ}

abbrev unitEnd (w : List 𝔽) := ∃ p b, b ≠ (0 : 𝔽) ∧ w = p++[b]
abbrev inBand (w : List 𝔽) := 3*depth w < 2*secondDepth w ∧ secondDepth w < 2*depth w
abbrev trapped (w : List 𝔽) := unitEnd w ∧ inBand w
def secondSign (w : List 𝔽) := (B w).coeff (secondDepth w)

theorem unitEnd.regular (hw : unitEnd w) : stateR w := by
  obtain ⟨p,b,hb,rfl⟩ := hw
  exact after_unit p hb

theorem second_first (w : List 𝔽) : First (B w) (secondDepth w) (secondSign w) :=
  ⟨(e_eq_natTrailingDegree w).ge,rfl,coeff_natTrailingDegree_ne_zero.mpr (B_ne_zero w)⟩

theorem First.depth_sign {z : 𝔽} (hf : First (A w) n z) :
    depth w = n ∧ lowSign w = z := by
  have he : depth w = n := natTrailingDegree_eq_of_trailingDegree_eq_some hf.order
  exact ⟨he,by rw [lowSign,he,hf.2.1]⟩

theorem First.second_sign {z : 𝔽} (hf : First (B w) n z) :
    secondDepth w = n ∧ secondSign w = z := by
  have he : secondDepth w = n := natTrailingDegree_eq_of_trailingDegree_eq_some hf.order
  exact ⟨he,by rw [secondSign,he,hf.2.1]⟩

theorem zero_unequal (hne : depth w ≠ secondDepth w) :
    depth (w++[0]) = min (depth w) (secondDepth w) := by
  have he := d_append_zero_of_ne (w := w) (by
    rw [d_eq_natTrailingDegree,e_eq_natTrailingDegree,ne_eq,ENat.coe_inj]; exact hne)
  rw [d_eq_natTrailingDegree,d_eq_natTrailingDegree,e_eq_natTrailingDegree] at he
  exact ENat.coe_inj.mp (he.trans (by simp only [min_def,ENat.coe_le_coe]; split <;> rfl))

theorem zero_rise (hx : depth w < depth (w++[0])) : depth w = secondDepth w := by
  by_contra hn
  rw [zero_unequal hn] at hx
  omega

theorem stateR.band_step (hr : stateR w) (ht : inBand w) (hb : b ≠ 0) :
    trapped (w++[b]) ∧ depth (w++[b]) = secondDepth w ∧ secondDepth (w++[b]) = 3*depth w ∧
    lowSign (w++[b]) = secondSign w ∧ secondSign (w++[b]) = lowSign w := by
  obtain ⟨hd,he,ht'⟩ := hr.middle hb ht.1 ht.2
  refine ⟨⟨⟨w,b,hb,rfl⟩,ht'⟩,hd,he,?_,?_⟩
  · have hv : Van (A (w++[b])-B w) (2*depth w) := by
      rw [A,U_append_sign w (sq_eq_one_iff.mp (unit_sq hb)),sub_right_comm,sub_self]
      exact (Van.zero _).sub (((depth_first w).1.pow 2).left _)
    exact ((second_first w).congr hv ht.2).depth_sign.2
  · rw [secondSign,he]; exact (hr.reset hb ht.1.le).2

theorem trapped.even_run (ht : trapped w) {l : List 𝔽} (hl : l.length = 2*n) (hz : 0 ∉ l) :
    trapped (w++l) ∧ depth (w++l) = 3^n*depth w ∧ secondDepth (w++l) = 3^n*secondDepth w ∧
    lowSign (w++l) = lowSign w ∧ secondSign (w++l) = secondSign w := by
  have hm := mem_unitWords.mpr ⟨hl,hz⟩
  clear hl hz
  induction n generalizing l with
  | zero =>
    simp [unitWords] at hm
    subst l
    simpa using ht
  | succ n ih =>
    rw [Nat.mul_succ] at hm
    obtain ⟨_,hp₁,c,hc,rfl⟩ := mem_unitWords_succ.mp hm
    obtain ⟨p,hp,b,hb,rfl⟩ := mem_unitWords_succ.mp hp₁
    obtain ⟨ht',hd,he,ha,hj⟩ := ih hp
    obtain ⟨hm,hd',he',ha',hj'⟩ := ht'.1.regular.band_step ht'.2 hb
    obtain ⟨hs,hd'',he'',ha'',hj''⟩ := hm.1.regular.band_step hm.2 hc
    rw [← List.append_assoc,← List.append_assoc]
    exact ⟨hs,by rw [hd'',he',hd,pow_succ',mul_assoc],by rw [he'',hd',he,pow_succ',mul_assoc],
      ha''.trans (hj'.trans ha),hj''.trans (ha'.trans hj)⟩

theorem trapped.odd_run (ht : trapped w) {l : List 𝔽} (hl : l.length = 2*n+1) (hz : 0 ∉ l) :
    trapped (w++l) ∧ depth (w++l) = 3^n*secondDepth w ∧ secondDepth (w++l) = 3^n*(3*depth w) ∧
    lowSign (w++l) = secondSign w ∧ secondSign (w++l) = lowSign w := by
  obtain ⟨p,hp,b,hb,rfl⟩ := mem_unitWords_succ.mp (mem_unitWords.mpr ⟨hl,hz⟩)
  obtain ⟨hl,hz⟩ := mem_unitWords.mp hp
  obtain ⟨ht',hd,he,ha,hj⟩ := ht.even_run hl hz
  obtain ⟨hm,hd',he',ha',hj'⟩ := ht'.1.regular.band_step ht'.2 hb
  rw [← List.append_assoc]
  exact ⟨hm,hd'.trans he,by rw [he',hd,mul_left_comm],ha'.trans hj,hj'.trans ha⟩

end WittCarryAtlas.Ternary
