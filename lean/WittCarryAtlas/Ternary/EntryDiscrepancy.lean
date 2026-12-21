import WittCarryAtlas.Ternary.EntryWindows

/-! # Discrepancy windows and the signed competition on a repeated entry -/
noncomputable section
open Polynomial

namespace WittCarryAtlas.Ternary
open Witt
local notation "𝔽" => ZMod 3
local notation "𝒫" => Polynomial (ZMod 3)
variable {w : List 𝔽} {a b c u v i : 𝔽} {s n h : ℕ}
variable {j m k : ℕ}
variable {x y z t : 𝒫} {l : List 𝔽}

def D (w : List 𝔽) := B w^3 + A w^5

def sourceDiff (w : List 𝔽) (b : 𝔽) := B w^5 - C b*zeroA w^6

theorem EntryBase.z_van (hw : EntryBase w) : Van (zeroA w) (depth w) :=
  (depth_first (w++[0])).1.cut hw.zero.2.1.ge

theorem OneSource.disc (hw : OneSource w) (hb : b ≠ 0) :
    Van (D (entryOne w b) - (B w^9 - C b*zeroA w^10)) (11*depth w) := by
  have he := hw.2.2
  have hz := hw.base.z_van
  have h : Van (B (entryOne w b)-B w^3) (4*depth w) := by
    convert ((hw.base.first_B hb he.ge).cut (show 4*depth w ≤ 5*depth w by omega)).add
      ((hz.pow 4).left (C b)) using 1
    ring
  have ha := (hw.base.first_A hb).raise ((hz.pow 2).left _) (by omega) 4
  unfold D
  convert (h.cube.cut (m := 11*depth w) (by omega)).add (ha.cut (by omega)) using 1
  rw [mul_pow,show (-(C b):𝒫)^5 = -C b by
    rw [show 5 = 2*2+1 by rfl,pow_succ,pow_mul,neg_sq,const_sq hb,one_pow,one_mul]]
  ring

theorem EntryBase.cube_B (hw : EntryBase w) (hb : b ≠ 0) (hc : c ≠ 0) :
    Van (B (entryTwo w b c)^3 - (-(C b)*zeroA w^18)) (24*depth w) := by
  have h : Van (B (entryTwo w b c) - (-(C b)*zeroA w^6)) (8*depth w) := by
    convert ((hw.second_B hb hc).cut (show 8*depth w ≤ 9*depth w by omega)).add
      ((hw.z_van.pow 8).left (C c)) using 1
    ring
  convert h.cube using 1
  · rw [mul_pow,neg_pow,cube_const]; ring
  · ring

private theorem source_cube (w : List 𝔽) (b : 𝔽) :
    sourceDiff w b ^ 3 = B w^15 - C b*zeroA w^18 := by
  rw [sourceDiff,sub_pow_char,mul_pow,cube_const]; ring

theorem TwoSource.disc (hw : TwoSource w) (hb : b ≠ 0) (hc : c ≠ 0) :
    Van (D (entryTwo w b c) - sourceDiff w b^3) (4*depth w+12*secondDepth w) := by
  have he := hw.2.2
  have h : Van (A (entryTwo w b c)-B w^3) (4*depth w) := by
    convert ((hw.base.second_A hb hc (by omega)).cut
      (show 4*depth w ≤ 5*depth w by omega)).add ((hw.base.z_van.pow 4).left (C (b-c))) using 1
    ring
  have ha := h.raise ((second_first w).1.pow 3) (by omega) 4
  rw [D,source_cube]
  convert ((hw.base.cube_B hb hc).cut (m := 4*depth w+12*secondDepth w) (by omega)).add
    (ha.cut (by omega)) using 1
  ring

theorem Van.linear_fifth (ha : Van (x-(y+z)) n) (hy : Van y m) (hz : Van z k)
    (h₁ : m ≤ k) (h₂ : k ≤ n) (h₃ : s ≤ 4*m+n) (h₄ : s ≤ 3*m+2*k) :
    Van (x^5 - (y^5 - y^4*z)) s := by
  have hr : Van (x-y) k := by
    convert (ha.cut h₂).add hz using 1
    ring
  have hx := hr.perturb hy h₁
  have hu := (hr.cube.mul (hx.pow 2)).cut (m := s) (by omega)
  have hv := ((hy.pow 3).mul (hr.pow 2)).cut h₄
  have hw := ((hy.pow 4).mul ha).cut h₃
  convert (hu.add hv).sub hw using 1
  have h3 : (3 : 𝒫) = 0 := by simpa using CharP.cast_eq_zero 𝒫 3
  linear_combination (y^4*(x-y))*h3

theorem TwoSource.repeat_disc (hw : TwoSource w) (hb : b ≠ 0) :
    Van (D (entryTwo w b b) - (sourceDiff w b^3 - B w^12*zeroA w^3*A w*B w))
      (14*secondDepth w+3*depth w) := by
  have he := hw.2.2
  have ht := (((hw.base.z_van.pow 3).mul (depth_first w).1).mul (second_first w).1)
  have hf := (hw.repeated hb).linear_fifth (s := 14*secondDepth w+3*depth w)
    ((second_first w).1.pow 3) ht (by omega) (by omega) (by omega) (by omega)
  rw [D,source_cube]
  convert ((hw.base.cube_B hb hb).cut (by omega)).add hf using 1
  ring


theorem D_ne_zero (w : List 𝔽) : D w ≠ 0 := by
  intro h
  have he := congrArg natDegree (eq_neg_of_add_eq_zero_left h)
  rw [natDegree_neg,natDegree_pow,natDegree_pow,(B_top w).1,(A_top w).1,
    show w.length+2 = w.length+1+1 by rfl,pow_succ] at he
  have : 0 < 3^(w.length+1) := by positivity
  omega

theorem sourceDiff_ne_zero (w : List 𝔽) (hb : b ≠ 0) : sourceDiff w b ≠ 0 := by
  intro h
  have he := congrArg natDegree (sub_eq_zero.mp h)
  rw [natDegree_C_mul_of_isUnit (isUnit_iff_ne_zero.mpr hb),natDegree_pow,natDegree_pow,
    (B_top w).1,zeroA,(A_top _).1,List.length_append,List.length_singleton] at he
  rw [show w.length+1+1 = w.length+2 by rfl] at he
  have : 1 < 3^(w.length+2) := one_lt_pow₀ (by decide) (by omega)
  omega

theorem First.competition (hx : First x n a) (hy : First (y-x) m b) :
    (n < m → First y n a) ∧ (m < n → First y m b) ∧
    (n = m → (a+b ≠ 0 → First y n (a+b)) ∧
      ((n : ℕ∞) < y.trailingDegree ↔ a+b = 0)) := by
  refine ⟨fun h => hx.congr hy.1 h,fun h => hy.congr (m := n) ?_ h,?_⟩
  · rw [sub_sub_cancel]; exact hx.1
  intro he
  subst m
  have hv : Van y n := by simpa using hy.1.add hx.1
  have hc := hy.2.1
  rw [coeff_sub,hx.2.1,sub_eq_iff_eq_add,add_comm] at hc
  refine ⟨fun hn => ⟨hv,hc,hn⟩,?_⟩
  rw [lt_order_iff]
  refine ⟨fun h => hc.symm.trans (h n le_rfl),fun h i hi => ?_⟩
  rcases hi.eq_or_lt with rfl|hl
  · exact hc.trans h
  · exact le_order_iff.mp hv i hl

/-- Exact next term at 98m/5, including its sign, for either repeated digit. -/
theorem TwoSource.next_term (hw : TwoSource w) (hb : b ≠ 0) :
    First (D (entryTwo w b b) - sourceDiff w b^3)
      (13*secondDepth w + 4*depth w) (-secondSign w) := by
  have he := hw.2.2
  have hp := depth_pos w
  have hz : First (zeroA w) (depth w) (lowSign w) := by
    have h := depth_first (w++[0])
    change First _ _ (lowSign (w++[0])) at h
    rw [hw.base.zero.2.1,hw.base.zero.2.2.1] at h
    exact h
  have ha : First (A w) (depth w) (lowSign w) := depth_first w
  have hh := second_first w
  have ht := (((((hh.pow 12).mul (hz.pow 3)).mul ha).mul hh)).negate
  have hl : lowSign w ≠ 0 := ha.2.2
  rw [show 12*secondDepth w+3*depth w+depth w+secondDepth w =
    13*secondDepth w+4*depth w by omega,show secondSign w^12 = 1 by
      rw [show 12 = 2*6 by rfl,pow_mul,unit_sq hh.2.2,one_pow],
    one_mul,← pow_succ,show lowSign w ^ 4 = 1 by
      rw [show 4 = 2*2 by rfl,pow_mul,unit_sq hl,one_pow],one_mul] at ht
  apply ht.congr (m := 14*secondDepth w+3*depth w) _ (by omega)
  convert hw.repeat_disc hb using 1
  ring

theorem TwoSource.survivor (hw : TwoSource w) (hb : b ≠ 0)
    (hf : First (sourceDiff w b) (6*depth w+j) a) :
    let u := D (entryTwo w b b)
    let r := 18*depth w+3*j
    let t := 13*secondDepth w+4*depth w
    (15*j < 8*depth w → First u r a) ∧
    (8*depth w < 15*j → First u t (-secondSign w)) ∧
    (15*j = 8*depth w → (a ≠ secondSign w → First u r (a-secondSign w)) ∧
      ((r : ℕ∞) < u.trailingDegree ↔ a = secondSign w)) := by
  have he := hw.2.2
  have h := hf.pow 3
  rw [show ∀ t : 𝔽, t^3 = t by decide,show 3*(6*depth w+j) = 18*depth w+3*j by omega] at h
  obtain ⟨hl,hh,ht⟩ := h.competition (hw.next_term hb)
  refine ⟨fun _ => hl (by omega),fun _ => hh (by omega),fun _ => ?_⟩
  obtain ⟨hn,heq⟩ := ht (by omega)
  rw [← sub_eq_add_neg,sub_eq_zero] at heq
  rw [← sub_eq_add_neg] at hn
  exact ⟨fun ha => hn (sub_ne_zero.mpr ha),heq⟩


theorem First.delay (hx : First x n a) (hy : First y n a) (hn : x-y ≠ 0) :
    n < (x-y).natTrailingDegree := by
  rw [← ENat.coe_lt_coe,← trailingDegree_eq_natTrailingDegree hn,lt_order_iff]
  intro i hi
  rcases hi.eq_or_lt with rfl|h
  · rw [coeff_sub,hx.2.1,hy.2.1,sub_self]
  · exact le_order_iff.mp (hx.1.sub hy.1) i h

theorem TwoSource.delay (hw : TwoSource w) :
    6*depth w < (sourceDiff w (secondSign w)).natTrailingDegree := by
  have he := hw.2.2
  have hf := (second_first w).pow 5
  rw [he,show ∀ t : 𝔽, t^5 = t by decide] at hf
  have hz : First (zeroA w) (depth w) (lowSign w) := by
    have h := depth_first (w++[0])
    change First _ _ (lowSign (w++[0])) at h
    rw [hw.base.zero.2.1,hw.base.zero.2.2.1] at h
    exact h
  have hh := (hz.pow 6).scale (second_first w).2.2
  rw [show lowSign w^6 = 1 by rw [show 6 = 2*3 by rfl,pow_mul,unit_sq hz.2.2,one_pow],mul_one] at hh
  exact hf.delay hh (sourceDiff_ne_zero w (second_first w).2.2)

theorem OneSource.survivor (hw : OneSource w) (hb : b ≠ 0)
    (hf : First (B w^9-C b*zeroA w^10) (10*depth w+j) a) (hj : j < depth w) :
    First (D (entryOne w b)) (10*depth w+j) a :=
  hf.congr (hw.disc hb) (by omega)

end WittCarryAtlas.Ternary
