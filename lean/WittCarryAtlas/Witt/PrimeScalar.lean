import WittCarryAtlas.Witt.DoublingBounds
import WittCarryAtlas.Witt.Substitution
import WittCarryAtlas.Ternary.Scalar

/-! # Normalized binomial coefficients at every prime at least five -/
noncomputable section
open Polynomial WittVector
namespace WittCarryAtlas.Witt

variable {p : ℕ} [hp : Fact p.Prime] {k r j n m : ℕ}

open Ternary

omit hp in
theorem carryF_scalar (p r : ℕ) (b : ℤ) :
    carryF p r (C b) X = C ((p : ℚ)^r)⁻¹ *
      ((X+C (b : ℚ))^(p^r)-C ((b : ℚ)^(p^r))) := by
  simp only [carryF,scaled,rational,coe_mapRingHom,Polynomial.map_sub,Polynomial.map_pow,
    Polynomial.map_add,Polynomial.map_X,map_C,Int.coe_castRingHom,map_pow]
  rw [add_comm]

omit hp in
theorem scalar_constant (p r : ℕ) (b : ℤ) : (carryF p r (C b) X).coeff 0 = 0 := by
  change constantCoeff (carryF p r (C b) X) = 0
  rw [carryF_scalar]; simp only [map_mul,map_sub,map_pow,map_add,show Polynomial.constantCoeff (X : ℚ[X]) = 0 by simp,zero_add,sub_self,mul_zero]

theorem scalar_choose (b : ℤ) (hk : 0 < k) :
    (carryF p r (C b) X).coeff k =
      (b : ℚ)^(p^r-k) / k * (↑((p^r-1).choose (k-1)) : ℚ) := by
  have hN := pow_pos hp.out.pos r
  have hc := Nat.add_one_mul_choose_eq (p^r-1) (k-1)
  rw [Nat.sub_add_cancel hN,Nat.sub_add_cancel hk] at hc
  have he := congrArg (Nat.cast : ℕ → ℚ) hc
  push_cast at he
  rw [carryF_scalar,coeff_C_mul,coeff_sub,coeff_X_add_C_pow,coeff_C,if_neg hk.ne',sub_zero]
  have : 0 < p := hp.out.pos
  field_simp
  linear_combination -((b : ℚ)^(p^r-k))*he

theorem unit_power_gap {b : ℤ} (hb : (b : ZMod p) ≠ 0) (ht : k ≤ p^r) :
    (p : ℤ)^(r+1) ∣ b^(p^(r+1)-k)-b^(p^r-k) := by
  have hf : (p : ℤ) ∣ b^p-b := by
    rw [← ZMod.intCast_zmod_eq_zero_iff_dvd]
    simp [ZMod.pow_card]
  have hd := pow_lift_dvd hf r
  rw [← pow_mul,← pow_succ'] at hd
  have hc : IsCoprime (p : ℤ) b :=
    (Nat.prime_iff_prime_int.mp hp.out).irreducible.coprime_iff_not_dvd.mpr
      (by rwa [← ZMod.intCast_zmod_eq_zero_iff_dvd])
  have ht' := ht.trans (Nat.pow_le_pow_right hp.out.pos (Nat.le_succ r))
  apply (hc.pow_left.pow_right (n := k)).dvd_of_dvd_mul_left
  rwa [mul_sub,← pow_add,← pow_add,Nat.add_sub_of_le ht',Nat.add_sub_of_le ht]

theorem product_precision (h : 5 ≤ p) (hr : 0 < r) (ht : k ≤ 2^(r+1))
    (hj : r ≤ j) :
    ∃ z ∈ integralAt p, scalarProduct (p^j) k = 1 + (p : ℚ)*k*z := by
  apply prod_precision _ ((integralAt p).mul_mem (natCast_mem _ p) (natCast_mem _ k))
  intro i hi
  obtain ⟨hi,hik⟩ := Finset.mem_Ico.mp hi
  have hd : ¬p^j ∣ i*k := fun he => product_not_dvd h hr ht hi hik ((pow_dvd_pow p hj).trans he)
  obtain ⟨u,hu,he⟩ := negligible_iff_multiple.mp (pow_div_negligible hd)
  refine ⟨-u,(integralAt p).neg_mem hu,?_⟩
  have hk : 0 < k := by omega
  rw [Nat.cast_mul] at he
  have hpos : 0 < i := hi
  field_simp at he ⊢
  linear_combination -he

theorem scalar_approx (b : ℤ) (h : 5 ≤ p) (hr : 0 < r) (hk : 0 < k)
    (ht : k ≤ 2^(r+1)) (hj : r ≤ j) :
    (carryF p j (C b) X).coeff k -
      (b : ℚ)^(p^j-k)*(-1)^(k-1)/k ∈ negligible p := by
  have hn := pow_pos hp.out.pos j
  obtain ⟨z,hz,he⟩ := product_precision h hr ht hj
  have hs : (-1 : ℚ)^(k-1)*(-1)^(k-1) = 1 := by
    rw [← mul_pow]; norm_num
  have hc : (↑((p^j-1).choose (k-1)) : ℚ) = (-1)^(k-1)*(1+p*k*z) := by
    rw [← he,scalarProduct_eq hn hk,← mul_assoc,hs,one_mul]
  rw [scalar_choose b hk,hc]
  let S := integralAt p
  refine negligible_iff_multiple.mpr ⟨_,S.mul_mem (S.mul_mem
    (S.pow_mem (intCast_mem S b) (p^j-k)) (S.pow_mem (S.neg_mem S.one_mem) (k-1))) hz,?_⟩
  field_simp
  ring


theorem scalar_unit {b : ℤ} (hb : (b : ZMod p) ≠ 0) (h : 5 ≤ p) (hr : 0 < r)
    (hk : 0 < k) (ht : k ≤ 2^(r+1)) :
    (carryF p (r+1) (C b) X).coeff k - (carryF p r (C b) X).coeff k ∈ negligible p := by
  have hl := ht.trans_lt (doubling_gap h hr)
  obtain ⟨z,hz⟩ := unit_power_gap hb hl.le
  have hz' := congrArg (Int.castRingHom ℚ) hz
  simp only [map_sub,map_pow,map_mul,Int.coe_castRingHom,Int.cast_natCast] at hz'
  have hn := pow_div_negligible (p := p) (s := r) (k := k)
    (fun he => (Nat.not_le_of_lt hl) (Nat.le_of_dvd hk he))
  have hi := negligible_mul_integralAt hn ((integralAt p).mul_mem
    ((integralAt p).mul_mem (natCast_mem _ p) (intCast_mem _ z))
    ((integralAt p).pow_mem ((integralAt p).neg_mem (integralAt p).one_mem) (k-1)))
  have hx := (negligible p).sub_mem (scalar_approx b h hr hk ht (Nat.le_succ r))
    (scalar_approx b h hr hk ht le_rfl)
  convert (negligible p).add_mem hx hi using 1
  rw [Nat.cast_pow]
  linear_combination ((-1 : ℚ)^(k-1)/k)*hz'

theorem scalar_zero (h : 5 ≤ p) (hr : 0 < r) (ht : k ≤ 2^(r+1)) :
    (carryF p r (C 0) X).coeff k = 0 := by
  have hl := ht.trans_lt (doubling_gap h hr)
  have hn := pow_pos hp.out.pos r
  rw [carryF_scalar]
  simp [zero_pow hn.ne',coeff_X_pow,hl.ne]

theorem scalar_window (h : 5 ≤ p) (hr : 0 < r) (b : ℤ) :
    AgreeThrough p (2^(r+1)) (carryF p (r+1) (C b) X) (carryF p r (C b) X) := by
  by_cases hb : (b : ZMod p) = 0
  · have hc : reducePoly p (C b) = reducePoly p (C (0 : ℤ)) := by simp only [reducePoly,coe_mapRingHom,map_C,Int.coe_castRingHom,hb,Int.cast_zero]
    refine ((carryF_congr hc (rfl : reducePoly p X = _) (r+1)).agree _).trans
      (AgreeThrough.trans ?_ ((carryF_congr hc rfl r).symm.agree _))
    intro i hi
    rw [scalar_zero h hr hi,scalar_zero h (Nat.succ_pos r)
      (hi.trans (Nat.pow_le_pow_right (by decide) (by omega))),sub_zero]
    exact (negligible p).zero_mem
  intro i hi
  rcases Nat.eq_zero_or_pos i with rfl|hp'
  · rw [scalar_constant,scalar_constant,sub_zero]; exact (negligible p).zero_mem
  exact scalar_unit hb h hr hp' hi

theorem scalar_substitute (h : 5 ≤ p) (hr : 0 < r) (b : ℤ) {u : ℤ[X]}
    (hu : (m : ℕ∞) ≤ (reducePoly p u).trailingDegree) (hn : n < (2^(r+1)+1)*m) :
    AgreeThrough p n (carryF p (r+1) (C b) u) (carryF p r (C b) u) := by
  have he := reduce_zeroLift (reducePoly p u)
  have ha := (scalar_window h hr b).comp_zeroLift hu hn
  rw [carryF_comp,carryF_comp] at ha
  exact ((carryF_congr rfl he (r+1)).symm.agree n).trans
    (ha.trans ((carryF_congr rfl he r).agree n))

end WittCarryAtlas.Witt
