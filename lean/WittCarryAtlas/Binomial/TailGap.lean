import WittCarryAtlas.Binomial.DividedCube

/-! # A fixed precision margin along any number of trailing zeros -/
noncomputable section
open Polynomial

namespace WittCarryAtlas.Binomial
open Witt Ternary
local notation "𝔽" => ZMod 3
local notation "𝒫" => Polynomial (ZMod 3)
variable {w : List 𝔽} {i c : 𝔽} {a b n h : ℕ}
open Ratios
variable {r : ℚ}
set_option maxHeartbeats 1000000
variable {x y : 𝒫} {m k j : ℕ} {α β : 𝔽}

def WideTail (w : List 𝔽) (h : ℕ) :=
  3*depth w ≤ secondDepth w ∧ h ≤ depth w ∧ Gap w h ∧ lateRows w (secondDepth w+h)

private theorem aux_late (ht : AtWeight (errorRow w 2) n 0)
    (hn : n < 3*secondDepth w) : Van (auxC w) n := by
  have hv : AtWeight (divided (B w)) n 0 := by
    intro j hj
    have hh : (secondDepth w : ℕ∞) ≤ (rational (zeroLift (B w))).trailingDegree := by
      apply le_order_iff.mpr
      intro k hk
      simp [rational,coeff_zeroLift,le_order_iff.mp (second_first w).1 k hk]
    rw [divided,scaled,map_pow,coeff_C_mul,le_order_iff.mp (order_pow_ge hh 3) _ (hj.trans_lt hn)]
    exact ⟨0,by simp,by simp⟩
  exact ((AtWeight.via (error_aux w n)).mp (ht.sub hv)).1

theorem WideTail.step (ht : WideTail w h) (hh : 0 < h) :
    depth (Z w) = depth w ∧ lowSign (Z w) = lowSign w ∧
    secondDepth (Z w) = secondDepth w+2*depth w ∧ secondSign (Z w) = -secondSign w ∧
    WideTail (Z w) h := by
  obtain ⟨he,hm,hg,hr⟩ := ht
  have hl : depth w < secondDepth w := by omega
  obtain ⟨ha,hb⟩ := hg.jets
  have hx : Jet (A (Z w)) (depth w) (lowSign w) h := by
    apply ha.transfer _ (by omega : depth w+h ≤ secondDepth w)
    rw [Z,A,U_append_zero,add_sub_cancel_left]
    exact hb.van
  have hc := aux_late (hr 2 le_rfl) (by norm_num; omega)
  have hv := (ha.mul hb).mul hx
  rw [show depth w+secondDepth w+depth w = secondDepth w+2*depth w by omega,
    mul_right_comm (lowSign w),← pow_two,unit_sq (low_ne w),one_mul] at hv
  have hj := (Jet.zero hc (show secondDepth w+2*depth w+h ≤ _ by norm_num; omega)).sub hv
  rw [zero_sub] at hj
  have hj' : Jet (B (Z w)) (secondDepth w+2*depth w) (-secondSign w) h := by
    rw [Z,B_append_zero,← show A (Z w) = A w+B w from U_append_zero _]
    exact hj
  obtain ⟨hd,hj'',hu,hy,hg'⟩ := jet_pair hx hj' (low_ne _) (neg_ne_zero.mpr (high_ne _)) hh
  refine ⟨hd,hu,hj'',hy,by omega,by omega,hg',?_⟩
  intro j hj
  rw [hd,hj'',show secondDepth w+2*depth w+h+2*(j-1)*depth w =
      secondDepth w+h+2*(j+1-1)*depth w by
        rw [Nat.add_sub_cancel_right,show 2*j = 2+2*(j-1) by omega,add_mul]; omega]
  have hb' := Nat.mul_le_mul_right (depth w)
    (show 2*(j+1-1)+2 ≤ 3^j-1 by have := triple_gap hj; omega)
  rw [add_mul] at hb'
  exact error_shift_low hl (by omega) (hr (j+1) (by omega))

theorem WideTail.iterate (ht : WideTail w h) (hh : 0 < h) (n : ℕ) :
    depth (gap w n) = depth w ∧ lowSign (gap w n) = lowSign w ∧
    secondDepth (gap w n) = secondDepth w+2*n*depth w ∧
    secondSign (gap w n) = (-1)^n*secondSign w ∧ WideTail (gap w n) h := by
  induction n with
  | zero => simp [gap,ht]
  | succ n ih =>
    obtain ⟨hd,ha,he,hb,hg⟩ := ih
    obtain ⟨hx,hy,hz,hs,hr⟩ := hg.step hh
    rw [gap]
    exact ⟨hx.trans hd,hy.trans ha,hz.trans (by rw [he,hd]; ring),
      hs.trans (by rw [hb]; ring),hr⟩

private theorem double_late (hu : unitEnd w) (hh : 0 < h)
    (hl : depth w+h ≤ secondDepth w) (hm : h ≤ depth w)
    (he : secondDepth (Z w) = 3*depth w)
    (ha : m ≤ 3*secondDepth w) (hb : m ≤ 5*depth w) :
    lateRows (twoZeros w) (m+h) := by
  have hp : depth w < secondDepth w := by omega
  have hd := (zero_keeps hp).1
  have h₁ : depth (w++[0]) < secondDepth (w++[0]) := by unfold Z at he; omega
  have hd' : depth (twoZeros w) = depth w := (zero_keeps h₁).1.trans hd
  intro j hj
  rw [hd']
  have ht : m+h+2*(j-1)*depth w < (2*j+1)*secondDepth w := by
    have hc := Nat.mul_le_mul_left (2*(j-1)) hl
    have hk := Nat.mul_lt_mul_of_pos_right (show 1 < 2*(j-1) by omega) hh
    rw [mul_add] at hc
    rw [one_mul] at hk
    rw [show 2*j+1 = 3+2*(j-1) by omega,add_mul]
    omega
  have hv : m+h+2*(j-1)*depth w < (2*j+5)*depth w := by
    rw [show 2*j+5 = 7+2*(j-1) by omega,add_mul]
    omega
  have h₂ := Nat.mul_le_mul_right (depth w) (show 2*j+5 ≤ (3^j-1)+1 by
    have := triple_gap hj; omega)
  have h₃ := Nat.mul_le_mul_right (depth w) (show 2*j+5 ≤ 3^(j+1)-1 by
    rw [pow_succ]; have := triple_gap hj; omega)
  rw [add_mul (3^j-1) 1,one_mul] at h₂
  unfold Z at he
  apply error_shift_low h₁ (by rw [hd]; omega)
  apply error_shift_low hp (by omega)
  rcases lt_or_ge (2*secondDepth w) (3*depth w) with hl'|hu'
  · exact low_rows hu hl' hj ht hv
  · exact hu.regular.higher_low hu' hj hv

/-- Select the term at m, or use a zero coefficient if it starts at least
h steps later. The crossing retains both contributions. -/
private theorem select_jet (hx : Jet x n α h)
    (he : n = m ∧ α = β ∨ m+h ≤ n ∧ β = 0) : Jet x m β h := by
  rcases he with ⟨rfl,rfl⟩|⟨hh,rfl⟩
  · exact hx
  · exact Jet.zero hx.van hh

theorem double_gap (hs : Safe w) (hu : unitEnd w) (hg : Gap w h)
    (hh : 0 < h) (hl : depth w+h ≤ secondDepth w) (hm : h ≤ depth w)
    (hi : 3*secondDepth w = m ∧ secondSign w = i ∨ m+h ≤ 3*secondDepth w ∧ i = 0)
    (hc : 5*depth w = m ∧ lowSign w = c ∨ m+h ≤ 5*depth w ∧ c = 0)
    (hne : i-c ≠ 0) :
    depth (twoZeros w) = depth w ∧ lowSign (twoZeros w) = lowSign w ∧
    secondDepth (twoZeros w) = m ∧ secondSign (twoZeros w) = i-c ∧
    WideTail (twoZeros w) h := by
  have ha : m ≤ 3*secondDepth w := by rcases hi with h|h <;> omega
  have hb : m ≤ 5*depth w := by rcases hc with h|h <;> omega
  have hp : 3*depth w ≤ m := by
    by_contra! hn
    have hi' : i = 0 := hi.resolve_left (by rintro ⟨a,_⟩; omega) |>.2
    have hc' : c = 0 := hc.resolve_left (by rintro ⟨a,_⟩; omega) |>.2
    exact hne (by rw [hi',hc',sub_zero])
  obtain ⟨hx,hj⟩ := zero_jets hs hu hg hl hh hm
  obtain ⟨_,_,he,_,hv⟩ := zero_windows hs hu (by omega)
  have hx' : Jet (A (twoZeros w)) (depth w) (lowSign w) h := by
    apply hx.transfer _ (by omega : depth w+h ≤ 3*depth w)
    rw [twoZeros,Z,A,U_append_zero,add_sub_cancel_left]
    exact hj.van
  have ht := (hx.mul hj).mul hx'
  rw [show depth w+3*depth w+depth w = 5*depth w by omega,← pow_two,
    unit_sq (low_ne w),one_mul] at ht
  have hv' := (select_jet hg.jets.2.third hi).transfer hv (by omega)
  have hy := hv'.sub (select_jet ht hc)
  have hy' : Jet (B (twoZeros w)) m (i-c) h := by
    rw [twoZeros,B_append_zero,← show A (twoZeros w) = A (w++[0])+B (w++[0]) from U_append_zero _]
    exact hy
  obtain ⟨hd,hb',hx'',hy'',hg'⟩ := jet_pair hx' hy' (low_ne _) hne hh
  exact ⟨hd,hx'',hb',hy'',by omega,by omega,hg',by rw [hb']; exact double_late hu hh hl hm he ha hb⟩

end WittCarryAtlas.Binomial
