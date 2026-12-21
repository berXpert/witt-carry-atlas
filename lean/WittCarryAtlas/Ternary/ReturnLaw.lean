import WittCarryAtlas.Ternary.ReturnWindows

/-! # Exact excess, signed thresholds and the eight words -/
noncomputable section
open Polynomial

namespace WittCarryAtlas.Ternary
open Witt
local notation "𝔽" => ZMod 3
local notation "𝒫" => Polynomial (ZMod 3)
variable {w : List 𝔽} {a b c u v i : 𝔽} {s n h : ℕ}
variable {j m k : ℕ}
variable {x y z t : 𝒫} {l : List 𝔽}

def J (w : List 𝔽) := (D w).natTrailingDegree - 5*depth w
def discSign (w : List 𝔽) := (D w).coeff (D w).natTrailingDegree

theorem OppCross.initial (hw : OppCross w) :
    First (A w^5) (5*depth w) (lowSign w) ∧
    First (B w^3) (5*depth w) (-lowSign w) := by
  have ha := (depth_first w).pow 5
  have hh := (second_first w).pow 3
  rw [show ∀ x : 𝔽, x^5 = x by decide] at ha
  rw [hw.1.2.2,show ∀ x : 𝔽, x^3 = x by decide,hw.2] at hh
  exact ⟨ha,hh⟩

theorem OppCross.delay (hw : OppCross w) : 5*depth w < (D w).natTrailingDegree := by
  have he : D w = B w^3 - -(A w^5) := by rw [D,sub_neg_eq_add]
  rw [he]
  exact hw.initial.2.delay hw.initial.1.negate (he ▸ D_ne_zero w)

theorem OppCross.first (hw : OppCross w) :
    First (D w) (5*depth w + J w) (discSign w) := by
  rw [J,Nat.add_sub_of_le hw.delay.le]
  exact ⟨(trailingDegree_eq_natTrailingDegree (D_ne_zero w)).ge,rfl,
    coeff_natTrailingDegree_ne_zero.mpr (D_ne_zero w)⟩

theorem First.disc_read (hf : First (D w) (5*depth w+j) a) : J w = j ∧ discSign w = a := by
  have he := natTrailingDegree_eq_of_trailingDegree_eq_some hf.order
  rw [J,discSign,he,Nat.add_sub_cancel_left]
  exact ⟨rfl,hf.2.1⟩

theorem OppCross.core (hw : OppCross w) :
    First (returnCore w) (90*depth w + 9*J w) (-(lowSign w*discSign w)) := by
  obtain ⟨ha,hh⟩ := hw.initial
  have hd : First (A w^5-B w^3) (5*depth w) (-lowSign w) := by
    refine ⟨ha.1.sub hh.1,?_,hh.2.2⟩
    rw [coeff_sub,ha.2.1,hh.2.1]; exact (by decide : ∀ a : 𝔽, a - -a = -a) _
  have hf := (hd.mul hw.first).pow 9
  rw [show ∀ a : 𝔽, a^9 = a by decide,neg_mul,
    show 9*(5*depth w+(5*depth w+J w)) = 90*depth w+9*J w by omega] at hf
  have he : (A w^5-B w^3)*D w = A w^10 - B w^6 := by rw [D]; ring
  rw [he,show 9 = 3^2 by rfl,sub_pow_char_pow,← pow_mul (A w),← pow_mul (B w),
    show 10*3^2 = 90 by rfl,show 6*3^2 = 54 by rfl] at hf
  unfold returnCore
  exact hf

theorem Crossing.extra (hw : Crossing w) (hi : i ≠ 0) (hc : c ≠ 0) :
    First (D (returnOne w i c) - C c*returnCore w) (84*depth w+4*secondDepth w) c := by
  have hk := hw.2.2
  have hp := depth_pos w
  have h := (((depth_first w).pow 84).mul ((second_first w).pow 4)).scale hc
  have even (a : 𝔽) (ha : a ≠ 0) (n : ℕ) : a^(2*n) = 1 := by rw [pow_mul,unit_sq ha,one_pow]
  rw [show (A w).coeff (depth w)^84 = 1 from even _ (depth_first w).2.2 42,
    show secondSign w^4 = 1 from even _ (second_first w).2.2 2,one_mul,mul_one] at h
  apply h.congr (m := 91*depth w) _ (by omega)
  apply (hw.window_one hi hc).rewrite_poly
  ring

theorem OppCross.one_cut (hw : OppCross w) (hi : i ≠ 0) (hc : c ≠ 0) :
    let r := returnOne w i c
    let t := 84*depth w+4*secondDepth w
    let q := lowSign w*discSign w
    (27*J w < 2*depth w → J r = 9*J w ∧ discSign r = c*(-q)) ∧
    (2*depth w < 27*J w → 3*J r = 2*depth w ∧ discSign r = c) ∧
    (27*J w = 2*depth w → (D r).coeff t = c*(1-q) ∧
      ((t : ℕ∞) < (D r).trailingDegree ↔ lowSign w = discSign w)) := by
  have hk := hw.1.2.2
  have ha : lowSign w ≠ 0 := (depth_first w).2.2
  obtain ⟨_,hd,_⟩ := hw.1.return_one hi hc
  have hf := hw.core.scale hc
  have hg := hw.1.extra hi hc
  obtain ⟨hl,hh,ht⟩ := hf.competition hg
  dsimp only
  refine ⟨fun h => ?_,fun h => ?_,fun h => ?_⟩
  · have hx := hl (by omega)
    rw [show 90*depth w+9*J w = 5*depth (returnOne w i c)+9*J w by omega] at hx
    exact hx.disc_read
  · have hx := hh (by omega)
    rw [show 84*depth w+4*secondDepth w =
      5*depth (returnOne w i c)+(secondDepth w-depth w) by omega] at hx
    obtain ⟨hj,hs⟩ := hx.disc_read
    exact ⟨by omega,hs⟩
  · have he : 90*depth w+9*J w = 84*depth w+4*secondDepth w := by omega
    have hv := (ht he).2
    rw [he] at hv hf
    have hx := hg.2.1
    rw [coeff_sub,hf.2.1,sub_eq_iff_eq_add] at hx
    refine ⟨hx.trans (by ring),hv.trans ?_⟩
    exact (by decide : ∀ a c u : 𝔽, a ≠ 0 → c ≠ 0 →
      (c * -(a*u) + c = 0 ↔ a = u)) _ _ _ ha hc

theorem OppCross.two_cut (hw : OppCross w) (hb : b ≠ 0) (hc : c ≠ 0)
    (hh : 9*J w < if c = -b then 6*depth w else 2*depth w) :
    J (returnTwo w b c) = 9*J w ∧ discSign (returnTwo w b c) = b*(lowSign w*discSign w) := by
  have hd := (hw.1.return_two hb hc).2.1
  have hf := (hw.core.scale (neg_ne_zero.mpr hb)).congr (hw.1.window_two hb hc)
    (by split_ifs at hh ⊢ <;> omega)
  rw [neg_mul_neg,show 90*depth w+9*J w = 5*depth (returnTwo w b c)+9*J w by omega] at hf
  exact hf.disc_read


def blocksOne : Finset (List 𝔽) :=
  {[1,0,1,1,0,-1],[1,0,-1,-1,0,1],[-1,0,1,1,0,-1],[-1,0,-1,-1,0,1]}

def blocksTwo : Finset (List 𝔽) :=
  {[0,1,1,0,-1,1],[0,1,1,0,-1,-1],[0,-1,-1,0,1,1],[0,-1,-1,0,1,-1]}

def eightBlocks := blocksOne ∪ blocksTwo

theorem block_one (hl : l ∈ blocksOne) :
    ∃ i c : 𝔽, i ≠ 0 ∧ c ≠ 0 ∧ l = [i,0,c,c,0,-c] := by
  simp only [blocksOne,Finset.mem_insert,Finset.mem_singleton] at hl
  rcases hl with rfl|rfl|rfl|rfl
  · exact ⟨1,1,by decide,by decide,rfl⟩
  · exact ⟨1,-1,by decide,by decide,by rw [neg_neg]⟩
  · exact ⟨-1,1,by decide,by decide,rfl⟩
  · exact ⟨-1,-1,by decide,by decide,by rw [neg_neg]⟩

theorem block_two (hl : l ∈ blocksTwo) :
    ∃ b c : 𝔽, b ≠ 0 ∧ c ≠ 0 ∧ l = [0,b,b,0,-b,c] := by
  simp only [blocksTwo,Finset.mem_insert,Finset.mem_singleton] at hl
  rcases hl with rfl|rfl|rfl|rfl
  · exact ⟨1,1,by decide,by decide,rfl⟩
  · exact ⟨1,-1,by decide,by decide,rfl⟩
  · exact ⟨-1,1,by decide,by decide,by rw [neg_neg]⟩
  · exact ⟨-1,-1,by decide,by decide,by rw [neg_neg]⟩

theorem OppCross.halve (hw : OppCross w) (hj : 27*J w < 2*depth w) (hl : l ∈ eightBlocks) :
    OppCross (w++l) ∧ depth (w++l) = 18*depth w ∧ J (w++l) = 9*J w ∧
    discSign (w++l) = -(lowSign (w++l)*lowSign w*discSign w) ∧
    27*J (w++l) < 2*depth (w++l) := by
  rcases Finset.mem_union.mp hl with h|h
  · obtain ⟨i,c,hi,hc,rfl⟩ := block_one h
    rw [show w++[i,0,c,c,0,-c] = returnOne w i c by
      simp [returnOne,turn,repeatAt,entryTwo,entryOne]]
    obtain ⟨hz,hd,ha⟩ := hw.1.return_one hi hc
    obtain ⟨he,hs⟩ := (hw.one_cut hi hc).1 hj
    exact ⟨hz,hd,he,by rw [ha,hs]; ring,by omega⟩
  · obtain ⟨b,c,hb,hc,rfl⟩ := block_two h
    rw [show w++[0,b,b,0,-b,c] = returnTwo w b c by
      simp [returnTwo,repeatAt,entryTwo,entryOne]]
    obtain ⟨hz,hd,ha⟩ := hw.1.return_two hb hc
    obtain ⟨he,hs⟩ := hw.two_cut hb hc (by split <;> omega)
    exact ⟨hz,hd,he,by rw [ha,hs]; ring,by omega⟩

end WittCarryAtlas.Ternary
