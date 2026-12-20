import WittCarryAtlas.Ternary.GapOpen

/-! # Divided-power differences, all-degree second response and zero tails -/
noncomputable section
open Polynomial

namespace WittCarryAtlas.Ternary
open Witt
local notation "𝔽" => ZMod 3
local notation "𝒫" => Polynomial (ZMod 3)
variable {w : List 𝔽} {a b c u v : 𝔽} {s n h : ℕ}
variable {j i m k : ℕ}

/-- The positive error rows remove the full head contribution. -/
def headPower (w : List 𝔽) (j : ℕ) :=
  scaled 3 j (zeroLift (A w) ^ (3^j))

def errorRow (w : List 𝔽) (j : ℕ) := wordGhost w j - headPower w j

/-- This correction is subtracted on a zero step. -/
def zeroChange (w : List 𝔽) (j : ℕ) :=
  carryF 3 j (zeroLift (A w)) (zeroLift (B w))

theorem error_one (w : List 𝔽) (n : ℕ) : Through n (errorRow w 1) (B w) := by
  let r := row (integralSuffix 3 (w.map digitLift))
  have ht (j : ℕ) : reducePoly 3 (r.coeff j) = (differenceRow w).coeff j := by
    rw [← WittVector.map_coeff,show r = row (integralSuffix 3 (w.map digitLift)) from rfl,reduce_row,List.map_map,
      show (Int.castRingHom 𝔽) ∘ digitLift = id from funext cast_digitLift,List.map_id]
  have hc := scaled_pow_congr ((ht 0).trans
    ((differenceRow_head w).1.trans (reduce_zeroLift _).symm)) 1
  have he := (AgreeThrough.refl 3 n (normalized r 1)).sub (hc.agree n)
  have h := normalized_shift r 0
  rw [normalized_zero,WittVector.shift_coeff,Nat.add_zero] at h
  rw [← h] at he
  have hz := (through_int _ _).transfer he.symm
  rw [ht,(differenceRow_head w).2] at hz
  exact hz

theorem error_zero (w : List 𝔽) (j n : ℕ) :
    AgreeThrough 3 n (errorRow (w++[0]) j) (errorRow w (j+1) - zeroChange w j) := by
  have he : reducePoly 3 (zeroLift (A (w++[0]))) =
      reducePoly 3 (zeroLift (A w) + zeroLift (B w)) := by
    rw [map_add,reduce_zeroLift,reduce_zeroLift,reduce_zeroLift]
    exact U_append_zero w
  have h := (wordGhost_append w 0 j n).sub ((scaled_pow_congr he j).agree n)
  rw [scalarD_comp,show digitLift 0 = 0 by rfl,map_zero] at h
  unfold errorRow headPower zeroChange
  convert h using 1
  simp only [carryF,zero_add,zero_pow (by positivity : 3^(j+1) ≠ (0:ℕ)),
    zero_pow (by positivity : 3^j ≠ (0:ℕ)),sub_zero,scaled_sub]
  ring

private theorem lift_van {x : 𝒫} (h : Van x m) :
    (m : ℕ∞) ≤ (rational (zeroLift x)).trailingDegree := by
  apply le_order_iff.mpr
  intro i hi
  simp [rational,coeff_zeroLift,le_order_iff.mp h i hi]

theorem headPower_late (hi : i < 3^j*depth w) : AtWeight (headPower w j) i 0 := by
  intro k hk
  refine ⟨0,?_,by simp⟩
  rw [headPower,scaled,map_pow,coeff_C_mul,le_order_iff.mp
    (order_pow_ge (lift_van (depth_first w).1) _) _ (hk.trans_lt hi)]
  simp

private theorem pow_at {x : ℚ[X]} (hx : (m : ℕ∞) ≤ x.trailingDegree) (k : ℕ) :
    (x^k).coeff (k*m) = (x.coeff m)^k := by
  induction k with
  | zero => simp
  | succ k ih =>
    rw [pow_succ,Nat.succ_mul,coeff_mul_of_order_ge (order_pow_ge hx _) hx,ih,pow_succ]

/-- The linear binomial term at any exponent, including when the
coefficients at the specified lower bounds vanish. -/
theorem power_change {x y : ℚ[X]} (hx : (m : ℕ∞) ≤ x.trailingDegree)
    (hy : (n : ℕ∞) ≤ y.trailingDegree) (hm : m < n) (k : ℕ) :
    let f := (x+y)^(k+1) - x^(k+1)
    (↑(n+k*m : ℕ) : ℕ∞) ≤ f.trailingDegree ∧
      f.coeff (n+k*m) = (k+1 : ℚ) * y.coeff n * x.coeff m ^ k := by
  induction k with
  | zero => simp [hy]
  | succ k ih =>
    dsimp only at ih ⊢
    have hz := order_add_ge hx (le_trans (ENat.coe_le_coe.mpr hm.le) hy)
    have he : (x+y)^(k+1+1) - x^(k+1+1) =
        ((x+y)^(k+1)-x^(k+1))*(x+y) + y*x^(k+1) := by
      rw [pow_succ _ (k+1),pow_succ x (k+1)]; ring
    rw [he]
    constructor
    · apply order_add_ge
      · rw [Nat.succ_mul,← add_assoc]
        exact order_mul_ge ih.1 hz
      · exact order_mul_ge hy (order_pow_ge hx _)
    · rw [coeff_add,coeff_mul_of_order_ge hy (order_pow_ge hx _),pow_at hx,
        Nat.succ_mul,← add_assoc,coeff_mul_of_order_ge ih.1 hz,ih.2,coeff_add,
        le_order_iff.mp hy _ hm,pow_succ]
      push_cast
      ring


theorem zeroChange_first (he : depth w < secondDepth w) (j : ℕ) :
    AtWeight (zeroChange w j) (secondDepth w + (3^j-1)*depth w) (secondSign w) := by
  have hp : 0 < 3^j := by positivity
  obtain ⟨hl,hc⟩ := power_change (lift_van (depth_first w).1)
    (lift_van (second_first w).1) he (3^j-1)
  rw [Nat.sub_add_cancel hp] at hl
  rw [Nat.sub_add_cancel hp,← Nat.cast_succ,Nat.succ_eq_add_one,Nat.sub_add_cancel hp] at hc
  intro i hi
  rw [zeroChange,carryF,scaled,coeff_C_mul,map_sub,map_pow,map_pow,map_add]
  split
  · rename_i hx
    subst i
    refine ⟨((B w).coeff (secondDepth w)).val *
      (((A w).coeff (depth w)).val : ℤ)^(3^j-1),?_,?_⟩
    · rw [hc,← mul_assoc,← mul_assoc]
      push_cast
      rw [inv_mul_cancel₀ (by positivity),one_mul]
      simp [rational,coeff_zeroLift]
    · have ha : lowSign w ^ (3^j-1) = 1 := by
        obtain ⟨k,hk⟩ := (by decide : Odd (3:ℕ)).pow (n := j)
        rw [hk,Nat.add_sub_cancel_right,pow_mul,
          unit_sq (show lowSign w ≠ 0 from (depth_first w).2.2),one_pow]
      simp only [Int.cast_mul,Int.cast_natCast,ZMod.natCast_zmod_val,Int.cast_pow]
      change secondSign w * lowSign w ^ (3^j-1) = _
      rw [ha,mul_one]
  · rw [le_order_iff.mp hl _ (by omega)]
    exact ⟨0,by simp,by simp⟩

theorem error_read (ht : AtWeight (errorRow w 1) n a) :
    Van (B w) n ∧ (B w).coeff n = a :=
  (AtWeight.via (error_one w n)).mp ht

theorem error_first (ht : AtWeight (errorRow w 1) n a) (ha : a ≠ 0) :
    secondDepth w = n ∧ secondSign w = a :=
  (show First (B w) n a from ⟨(error_read ht).1,(error_read ht).2,ha⟩).second_sign

theorem zero_keeps (he : depth w < secondDepth w) :
    depth (w++[0]) = depth w ∧ lowSign (w++[0]) = lowSign w := by
  apply First.depth_sign
  apply (depth_first w).congr _ he
  rw [show A (w++[0]) = A w + B w from U_append_zero _,add_sub_cancel_left]
  exact (second_first w).1

theorem triple_gap (hj : 2 ≤ j) : 2*j+5 ≤ 3^j := by
  induction j, hj using Nat.le_induction with
  | base => decide
  | succ j hj ih => rw [pow_succ]; omega

/-- Strictly late higher rows relative to a proposed second order. -/
def lateRows (w : List 𝔽) (s : ℕ) :=
  ∀ j ≥ 2, AtWeight (errorRow w j) (s+2*(j-1)*depth w) 0

theorem lateRows.cut (ht : lateRows w s) (hn : n ≤ s) : lateRows w n := by
  intro j hj
  rcases hn.eq_or_lt with rfl|hl
  · exact ht j hj
  · exact (ht j hj).lower (by omega)

def zeroTail (w : List 𝔽) := depth w < secondDepth w ∧ lateRows w (secondDepth w)

theorem zeroTail.step (ht : zeroTail w) :
    secondDepth (w++[0]) = secondDepth w+2*depth w ∧
    secondSign (w++[0]) = -secondSign w ∧ zeroTail (w++[0]) := by
  have hp := depth_pos w
  have hd := (zero_keeps ht.1).1
  have h := ((ht.2 2 le_rfl).sub (zeroChange_first ht.1 1)).congr (error_zero w 1 _)
  rw [zero_sub] at h
  obtain ⟨he,hs⟩ := error_first h (neg_ne_zero.mpr (second_first w).2.2)
  change secondDepth (w++[0]) = secondDepth w+2*depth w at he
  refine ⟨he,hs,by omega,?_⟩
  intro j hj
  rw [he,hd,show secondDepth w+2*depth w+2*(j-1)*depth w =
    secondDepth w+2*(j+1-1)*depth w by rw [Nat.add_sub_cancel_right,
      show 2*j = 2+2*(j-1) by omega,add_mul]; omega]
  have hh := Nat.mul_lt_mul_of_pos_right (show 2*(j+1-1) < 3^j-1 by
    have := triple_gap hj; omega) hp
  simpa only [sub_zero] using ((ht.2 (j+1) (by omega)).sub
    ((zeroChange_first ht.1 j).lower (by omega))).congr (error_zero w j _)

theorem zeroTail.iterate (ht : zeroTail w) (g : ℕ) :
    depth (gap w g) = depth w ∧ lowSign (gap w g) = lowSign w ∧
    secondDepth (gap w g) = secondDepth w+2*g*depth w ∧
    secondSign (gap w g) = (-1)^g * secondSign w ∧ zeroTail (gap w g) := by
  induction g with
  | zero => simp [gap,ht]
  | succ g ih =>
    obtain ⟨hd,ha,he,hb,hg⟩ := ih
    obtain ⟨hx,hy⟩ := zero_keeps hg.1
    obtain ⟨hz,hs,hr⟩ := hg.step
    rw [gap,hx,hy,hd,ha,hz,hs,hb,he,hd]
    exact ⟨rfl,rfl,by ring,by ring,hr⟩


theorem error_from_ghost (ht : AtWeight (wordGhost w j) i a) (hi : i < 3^j*depth w) :
    AtWeight (errorRow w j) i a := by
  simpa only [sub_zero] using ht.sub (headPower_late hi)

theorem error_shift_low (he : depth w < secondDepth w)
    (hi : i < secondDepth w + (3^j-1)*depth w)
    (ht : AtWeight (errorRow w (j+1)) i a) : AtWeight (errorRow (w++[0]) j) i a := by
  simpa only [sub_zero] using (ht.sub ((zeroChange_first he j).lower hi)).congr
    (error_zero w j _)

theorem gap_add (w : List 𝔽) (n k : ℕ) : gap w (n+k) = gap (gap w n) k := by
  induction k with
  | zero => rfl
  | succ k ih => rw [← Nat.add_assoc,gap,ih,gap]

end WittCarryAtlas.Ternary
