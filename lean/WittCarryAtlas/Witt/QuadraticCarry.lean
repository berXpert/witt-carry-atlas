import WittCarryAtlas.Witt.PrimeScalar

/-! # The last carry term, before and after reduction -/
noncomputable section
open Polynomial WittVector
namespace WittCarryAtlas.Witt

variable {p : ℕ} [hp : Fact p.Prime] {k r j n m : ℕ}

def quadraticLift (p : ℕ) (b : ℤ) (u : ℤ[X]) :=
  C (1-b^(p-1))*u-C (((p-1)/2 : ℕ) * b^(p-2))*u^2

theorem quadratic_scalar (h : 5 ≤ p) (b : ℤ) :
    AgreeThrough p 2 (carryF p 0 (C b) X - carryF p 1 (C b) X)
      (rational (quadraticLift p b X)) := by
  have ho := hp.out.odd_of_ne_two (by omega)
  have hq : (↑((p-1)/2 : ℕ) : ℚ)*2 = ↑(p-1 : ℕ) := by
    exact_mod_cast (show (p-1)/2*2 = p-1 by have := Nat.odd_iff.mp ho; omega)
  have hf : carryF p 0 (C b) X = X := by rw [carryF_scalar]; simp
  intro i hi
  suffices (carryF p 0 (C b) X - carryF p 1 (C b) X).coeff i =
      (rational (quadraticLift p b X)).coeff i by
    rw [this,sub_self]; exact (negligible p).zero_mem
  rw [hf,coeff_sub]
  simp only [quadraticLift,rational,coe_mapRingHom,Polynomial.map_sub,Polynomial.map_mul,
    Polynomial.map_pow,map_C,Polynomial.map_X,Int.coe_castRingHom,Int.cast_sub,Int.cast_one,
    Int.cast_mul,Int.cast_natCast,Int.cast_pow,coeff_sub,coeff_C_mul,coeff_X,coeff_X_pow]
  interval_cases i
  · rw [scalar_constant]; simp
  · rw [scalar_choose b (by decide)]; simp
  · rw [scalar_choose b (by decide),pow_one,show 2-1 = 1 by rfl,Nat.choose_one_right]
    norm_num
    rw [← hq]; ring

theorem quadratic_substitute (h : 5 ≤ p) (b : ℤ) {u : ℤ[X]}
    (hu : (m : ℕ∞) ≤ (reducePoly p u).trailingDegree) (hn : n < 3*m) :
    AgreeThrough p n (carryF p 0 (C b) u - carryF p 1 (C b) u)
      (rational (quadraticLift p b (zeroLift (reducePoly p u)))) := by
  have he := reduce_zeroLift (reducePoly p u)
  have ht := (quadratic_scalar h b).comp_zeroLift hu hn
  rw [sub_comp,carryF_comp,carryF_comp] at ht
  refine (((carryF_congr rfl he 0).sub (carryF_congr rfl he 1)).symm.agree n).trans ?_
  simpa only [quadraticLift,rational,coe_mapRingHom,Polynomial.map_pow,Polynomial.map_sub,
    Polynomial.map_mul,map_C,Polynomial.map_X,sub_comp,mul_comp,C_comp,X_comp,pow_comp] using ht

theorem two_unit (h : 5 ≤ p) : (2 : ZMod p) ≠ 0 := by
  have : ¬p ∣ 2 := fun he => by have := Nat.le_of_dvd (by decide) he; omega
  simpa using mt (ZMod.natCast_eq_zero_iff 2 p).mp this

theorem quadratic_reduce (h : 5 ≤ p) (b : ℤ) (u : ℤ[X]) :
    reducePoly p (quadraticLift p b u) =
      if (b : ZMod p) = 0 then reducePoly p u
      else C (1/(2*(b : ZMod p))) * (reducePoly p u)^2 := by
  have hr : reducePoly p (quadraticLift p b u) =
      C (1-(b : ZMod p)^(p-1))*reducePoly p u -
      C ((↑((p-1)/2 : ℕ) : ZMod p) * (b : ZMod p)^(p-2))*(reducePoly p u)^2 := by
    simp only [quadraticLift,reducePoly,coe_mapRingHom,Polynomial.map_mul,Polynomial.map_sub,
      Polynomial.map_pow,map_C,Int.coe_castRingHom,Int.cast_sub,Int.cast_one,Int.cast_mul,
      Int.cast_natCast,Int.cast_pow]
  rw [hr]
  split
  next hb => simp [hb,zero_pow (by omega : p-1 ≠ 0),zero_pow (by omega : p-2 ≠ 0)]
  next hb =>
    have ha := ZMod.pow_card_sub_one_eq_one hb
    have ho := hp.out.odd_of_ne_two (by omega)
    have hh : (↑((p-1)/2 : ℕ) : ZMod p)*2 = -1 := by
      have he : (p-1)/2*2+1 = p := by have := Nat.odd_iff.mp ho; omega
      have hh := congrArg (Nat.cast : ℕ → ZMod p) he
      push_cast at hh
      rw [ZMod.natCast_self] at hh
      exact eq_neg_of_add_eq_zero_left hh
    have hi : -(↑((p-1)/2 : ℕ) * (b : ZMod p)^(p-2)) = 1/(2*(b : ZMod p)) := by
      apply (eq_div_iff (mul_ne_zero (two_unit h) hb)).mpr
      rw [neg_mul,mul_mul_mul_comm,hh,← pow_succ,show p-2+1 = p-1 by omega,ha]
      simp
    rw [ha,sub_self,map_zero,zero_mul,zero_sub,← neg_mul,← map_neg,hi]

theorem AgreeThrough.reduced {x y : ℤ[X]} (h : AgreeThrough p n (rational x) (rational y))
    {i : ℕ} (hi : i ≤ n) : (reducePoly p x).coeff i = (reducePoly p y).coeff i := by
  have he := h i hi
  simp only [rational,coe_mapRingHom,coeff_map,Int.coe_castRingHom] at he
  rw [← Int.cast_sub,negligible_int,Int.cast_sub,sub_eq_zero] at he
  simpa only [reducePoly,coe_mapRingHom,coeff_map,Int.coe_castRingHom] using he

end WittCarryAtlas.Witt
