import WittCarryAtlas.Witt.QuadraticCarry

/-! # A simultaneous precision invariant for the older carries -/
noncomputable section
open Polynomial WittVector
namespace WittCarryAtlas.Witt

variable {p : ℕ} [hp : Fact p.Prime] {k r j n m : ℕ}

variable {x : WittVector p ℤ[X]} {b : ℤ}

def digitRow (x : WittVector p ℤ[X]) (n j : ℕ) :=
  carryRow p n x.coeff (response x X) j

def reducedResponse (x : WittVector p ℤ[X]) (n : ℕ) :=
  reducePoly p (response x X n)

def HighRows (x : WittVector p ℤ[X]) (n m : ℕ) :=
  ∀ r, 0 < r → AgreeThrough p (2^r*m) (digitRow x n r) 0

theorem digitRow_zero (x : WittVector p ℤ[X]) (n : ℕ) :
    digitRow x n 0 = rational (response x X n) := residual_head x n

theorem digitRow_next (x : WittVector p ℤ[X]) (n j : ℕ) :
    digitRow x (n+1) j = digitRow x n (j+1) +
      (carryF p j (x.coeff n) (response x X n) -
       carryF p (j+1) (x.coeff n) (response x X n)) := by
  unfold digitRow
  rw [carryRow_error,residual_head,sub_self,ite_self]
  abel

theorem HighRows.initial (h : 5 ≤ p) (hb : x.coeff 0 = C b) : HighRows x 1 1 := by
  intro r hr
  have hu (j : ℕ) (hj : r ≤ j) :
      AgreeThrough p (2^r*1) (scaled p j (X^(p^j))) 0 := by
    intro i hi
    have he : i < p^j := lt_of_le_of_lt (by simpa using hi : i ≤ 2^r)
      (lt_of_le_of_lt (Nat.pow_le_pow_right (by decide : 0 < 2) (Nat.le_succ r))
        ((doubling_gap h hr).trans_le (Nat.pow_le_pow_right hp.out.pos hj)))
    simp [scaled,rational,coeff_X_pow,he.ne]
  have ht : AgreeThrough p (2^r*1) (digitRow x 0 (r+1)) 0 := by
    have hh := (hu (r+1) (by omega)).sub (hu r le_rfl)
    simpa [digitRow,carryRow,residual,Nat.zero_add] using hh
  have ha := (scalar_window h hr b).symm.mono
    (show 2^r*1 ≤ 2^(r+1) by rw [mul_one]; exact Nat.pow_le_pow_right (by decide) (by omega))
  rw [digitRow_next,hb,response_at_zero]
  simpa only [sub_self,add_zero] using ht.add (ha.sub (AgreeThrough.refl p _ (carryF p (r+1) (C b) X)))

theorem HighRows.next (h : 5 ≤ p) (hs : HighRows x n m) (hb : x.coeff n = C b)
    (hu : HasOrder (reducedResponse x n) m) (hm : 0 < m) (hj : j ≤ 2*m) :
    HighRows x (n+1) j := by
  intro r hr
  have hl : 2^r*j ≤ 2^(r+1)*m := by
    rw [pow_succ,mul_assoc]
    exact Nat.mul_le_mul_left _ hj
  have ha := (scalar_substitute h hr b (u := response x X n) hu.ge
    (hl.trans_lt (by rw [Nat.add_mul,one_mul]; omega))).symm
  rw [digitRow_next,hb]
  have ht := (hs (r+1) (by omega)).mono hl
  simpa only [sub_self,add_zero] using ht.add
    (ha.sub (AgreeThrough.refl p _ (carryF p (r+1) (C b) (response x X n))))

theorem HighRows.quadratic (h : 5 ≤ p) (hs : HighRows x n m) (hb : x.coeff n = C b)
    (hu : HasOrder (reducedResponse x n) m) (hm : 0 < m) :
    ∀ i ≤ 2*m, (reducedResponse x (n+1)).coeff i =
      (if (b : ZMod p) = 0 then reducedResponse x n
       else C (1/(2*(b : ZMod p)))*(reducedResponse x n)^2).coeff i := by
  have ha := quadratic_substitute h b (u := response x X n) hu.ge (show 2*m < 3*m by omega)
  have ht := (hs 1 (by decide)).add ha
  rw [zero_add,← hb,← digitRow_next,digitRow_zero] at ht
  intro i hi
  have he := ht.reduced hi
  rw [quadratic_reduce h,reduce_zeroLift] at he
  exact he

theorem initial_response (h : 5 ≤ p) (hb : x.coeff 0 = C b) (ha : (b : ZMod p) ≠ 0) :
    HasOrder (reducedResponse x 1) 1 ∧ (reducedResponse x 1).coeff 1 = -1 := by
  have he : rational (response x X 1) = carryF p 1 (C 0) X - carryF p 1 (C b) X := by
    rw [← residual_head,residual,Finset.sum_range_one,response_at_zero,hb]
    simp [carryF,zero_pow hp.out.ne_zero]
  have hz : (response x X 1).coeff 0 = 0 := by
    have hu := congrArg (fun f : ℚ[X] => f.coeff 0) he
    dsimp only at hu
    rw [coeff_sub,scalar_constant,scalar_constant,sub_self,rational,coe_mapRingHom,
      coeff_map,Int.coe_castRingHom] at hu
    exact Int.cast_eq_zero.mp hu
  have ht : (response x X 1).coeff 1 = -b^(p-1) := by
    have hu := congrArg (fun f : ℚ[X] => f.coeff 1) he
    dsimp only at hu
    rw [coeff_sub,scalar_choose 0 (by decide),scalar_choose b (by decide),
      rational,coe_mapRingHom,coeff_map,Int.coe_castRingHom] at hu
    simp [zero_pow (by omega : p-1 ≠ 0)] at hu
    exact_mod_cast hu
  have hi : (reducedResponse x 1).coeff 1 = -1 := by
    simp only [reducedResponse,reducePoly,coe_mapRingHom,coeff_map,Int.coe_castRingHom,ht,
      Int.cast_neg,Int.cast_pow,ZMod.pow_card_sub_one_eq_one ha]
  refine ⟨hasOrder_iff.mpr ⟨?_,hi.trans_ne (neg_ne_zero.mpr one_ne_zero)⟩,hi⟩
  intro j hj
  rw [show j = 0 by omega]
  simp [reducedResponse,reducePoly,hz]

def digitFactor (b : ZMod p) : ℕ := if b = 0 then 1 else 2
def nextLow (a b : ZMod p) := if b = 0 then a else a^2/(2*b)

theorem HighRows.propagate (h : 5 ≤ p) (hs : HighRows x n m) (hb : x.coeff n = C b)
    (hu : HasOrder (reducedResponse x n) m) (hm : 0 < m) :
    let j := m * digitFactor (b : ZMod p)
    HasOrder (reducedResponse x (n+1)) j ∧
    (reducedResponse x (n+1)).coeff j = nextLow ((reducedResponse x n).coeff m) (b : ZMod p) ∧
    HighRows x (n+1) j := by
  have ht := hs.quadratic h hb hu hm
  have hn := (hasOrder_iff.mp hu).2
  dsimp only [digitFactor,nextLow]
  split
  next he =>
    simp only [he,if_true] at ht
    rw [mul_one]
    exact ⟨hasOrder_iff.mpr ⟨fun i hi => (ht i (by omega)).trans ((hasOrder_iff.mp hu).1 i hi),
      (ht m (by omega)).trans_ne hn⟩,ht m (by omega),hs.next h hb hu hm (by omega)⟩
  next he =>
    simp only [if_neg he,coeff_C_mul] at ht
    rw [Nat.mul_comm m]
    have hc := ht (2*m) le_rfl
    rw [two_mul m,sq,coeff_mul_of_order_ge hu.ge hu.ge,← sq,one_div,inv_mul_eq_div] at hc
    rw [← two_mul m] at hc
    refine ⟨hasOrder_iff.mpr ⟨?_,hc.trans_ne
      (div_ne_zero (pow_ne_zero _ hn) (mul_ne_zero (two_unit h) he))⟩,
      hc,hs.next h hb hu hm le_rfl⟩
    intro i hi
    rw [ht _ hi.le,le_order_iff.mp (order_pow_ge hu.ge 2) i hi,mul_zero]

end WittCarryAtlas.Witt
