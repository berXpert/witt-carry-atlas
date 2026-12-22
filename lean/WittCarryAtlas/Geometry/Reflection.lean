import WittCarryAtlas.Witt.Residual
import Mathlib.Algebra.Polynomial.Taylor

/-! # Reflection of positive Witt coordinates at odd primes

The reflection center depends only on the initial coordinate. Clearing
the head of a sum leaves its positive coordinates unchanged. The two
perturbations then occur symmetrically. No shift is treated as additive.
-/
noncomputable section
open Polynomial WittVector

namespace WittCarryAtlas.Geometry
open Witt

variable {p : ℕ} [Fact p.Prime] {R : Type*} [CommRing R]

/-- Prove the sign first over the integers via rational ghosts. Then
specialize it along the integer map, even in the presence of torsion. -/
theorem teichmuller_neg (hp : Odd p) (t : R) :
    teichmuller p (-t) = -teichmuller p t := by
  have hz : teichmuller p (-1 : ℤ) = -1 := by
    apply WittVector.map_injective (Int.castRingHom ℚ) Int.cast_injective
    rw [map_teichmuller, map_neg, map_one, map_neg (WittVector.map _), map_one]
    apply (ghostMap.bijective_of_invertible p ℚ).1
    funext i
    rw [ghostMap_apply, ghostComponent_teichmuller, (hp.pow (n := i)).neg_one_pow,
      ghostMap_apply, map_neg, map_one]
  have h := congrArg (WittVector.map (Int.castRingHom R)) hz
  rw [map_teichmuller, map_neg, map_one, map_neg (WittVector.map _), map_one] at h
  rw [← neg_one_mul t, map_mul, h, neg_one_mul]

private theorem clear_head (hp : Odd p) (y : WittVector p R) {n : ℕ} (hn : 0 < n) :
    (y + teichmuller p (-y.coeff 0)).coeff n = y.coeff n := by
  let z := y + teichmuller p (-y.coeff 0)
  have h0 : z.coeff 0 = 0 := by
    dsimp only [z]
    rw [add_coeff_zero, teichmuller_coeff_zero, add_neg_cancel]
  have he : z + teichmuller p (y.coeff 0) = y := by
    dsimp [z]
    rw [teichmuller_neg hp, add_assoc, neg_add_cancel, add_zero]
  have hd : ∀ i, z.coeff i = 0 ∨ (teichmuller p (y.coeff 0)).coeff i = 0 := by
    rintro (_ | i)
    · exact Or.inl h0
    · exact Or.inr (teichmuller_coeff_pos _ _ _ (Nat.succ_pos i))
  exact (show (z + teichmuller p (y.coeff 0)).coeff n = z.coeff n by
    rw [coeff_add_of_disjoint n z _ hd, teichmuller_coeff_pos _ _ _ hn, add_zero]).symm.trans
      (congrArg (fun v : WittVector p R => v.coeff n) he)

/-- No normalization, padding or restriction on the positive input digits. -/
theorem sum_reflect (hp : Odd p) (x : WittVector p R) (t : R) {n : ℕ} (hn : 0 < n) :
    (x + teichmuller p (-x.coeff 0 - t)).coeff n = (x + teichmuller p t).coeff n := by
  rw [← clear_head hp _ hn, ← clear_head hp (x + teichmuller p t) hn,
    add_coeff_zero, add_coeff_zero, teichmuller_coeff_zero, teichmuller_coeff_zero,
    show -(x.coeff 0 + (-x.coeff 0 - t)) = t by abel,
    show -(x.coeff 0 + t) = -x.coeff 0 - t by abel, add_right_comm]

theorem response_reflect (hp : Odd p) (x : WittVector p R) (t : R) {n : ℕ} (hn : 0 < n) :
    response x (-x.coeff 0 - t) n = response x t n := by
  rw [response, response, sum_reflect hp x t hn]

variable (w : List (ZMod p))

theorem coordinate_reflect (hp : Odd p) {n : ℕ} (hn : 0 < n) :
    ((input w + teichmuller p X).coeff n).comp (-1-X) =
      (input w + teichmuller p X).coeff n := by
  have hi : WittVector.map (compRingHom (-1-X)) (input w) = input w := by
    apply WittVector.ext
    rintro (_ | i)
    · rw [WittVector.map_coeff, input_zero, map_one]
    · rw [WittVector.map_coeff, coe_compRingHom_apply]
      exact C_comp
  rw [← coe_compRingHom_apply, ← WittVector.map_coeff, map_add, hi,
    map_teichmuller, coe_compRingHom_apply, X_comp]
  simpa only [input_zero] using sum_reflect hp (input w) X hn

theorem A_reflect (hp : Odd p) : (A w).comp (-1-X) = A w := by
  rw [A, U_eq_coeff, coordinate_reflect w hp (Nat.succ_pos _)]

theorem B_reflect (hp : Odd p) : (B w).comp (-1-X) = B w := by
  rw [B_eq_sub_coeff, sub_comp, coordinate_reflect w hp (Nat.succ_pos _),
    coordinate_reflect w hp (Nat.succ_pos _)]

/-- Functoriality applies after taking the whole suffix. -/
theorem wordRow_reflect (hp : Odd p) :
    WittVector.map (compRingHom (-1-X)) (wordRow w) = wordRow w := by
  let y := (input w + teichmuller p X).shift (w.length+1)
  have hy : WittVector.map (compRingHom (-1-X)) y = y := by
    apply WittVector.ext
    intro j
    rw [WittVector.map_coeff, coe_compRingHom_apply]
    dsimp only [y]
    rw [shift_coeff, coordinate_reflect w hp (by omega)]
  change WittVector.map _ (row y) = row y
  rw [row, map_sub, map_verschiebung, hy]

theorem row_coeff_reflect (hp : Odd p) (j : ℕ) :
    ((wordRow w).coeff j).comp (-1-X) = (wordRow w).coeff j := by
  rw [← coe_compRingHom_apply, ← WittVector.map_coeff, wordRow_reflect w hp]

/-- The local order includes infinity for the zero polynomial. -/
def orderAt (a : R) (f : R[X]) : ℕ∞ := (taylor a f).trailingDegree

private theorem coeff_neg_var (g : R[X]) (i : ℕ) :
    (g.comp (-X)).coeff i = (-1)^i * g.coeff i := by
  induction g using Polynomial.induction_on' with
  | add g h hg hh => rw [add_comp, coeff_add, hg, hh, coeff_add, mul_add]
  | monomial k c =>
    have h : (-X : R[X])^k = C ((-1 : R)^k) * X^k := by
      rw [map_pow, map_neg, map_one, ← mul_pow, neg_one_mul]
    rw [← C_mul_X_pow_eq_monomial, mul_comp, C_comp, pow_comp, X_comp,
      h, ← mul_assoc, ← map_mul, coeff_C_mul_X_pow, coeff_C_mul_X_pow]
    by_cases hi : i = k
    · rw [hi, if_pos rfl, if_pos rfl, mul_comm]
    · rw [if_neg hi, if_neg hi, mul_zero]

/-- Translate first, then reverse the local variable. -/
theorem taylor_reflect {f : R[X]} (hf : f.comp (-1-X) = f) (a : R) :
    taylor (-1-a) f = (taylor a f).comp (-X) := by
  rw [taylor_apply, taylor_apply, comp_assoc, add_comp, X_comp, C_comp]
  calc
    _ = (f.comp (-1-X)).comp (X + C (-1-a)) := by rw [hf]
    _ = _ := by
      rw [comp_assoc, sub_comp, neg_comp, one_comp, X_comp, map_sub, map_neg, map_one]
      congr 1
      ring

/-- The sign at *each* degree is determined, including after cancellations. -/
theorem coeff_reflect {f : R[X]} (hf : f.comp (-1-X) = f) (a : R) (i : ℕ) :
    (taylor (-1-a) f).coeff i = (-1)^i * (taylor a f).coeff i := by
  rw [taylor_reflect hf, coeff_neg_var]

theorem orderAt_reflect {f : R[X]} (hf : f.comp (-1-X) = f) (a : R) :
    orderAt (-1-a) f = orderAt a f := by
  have he : (taylor (-1-a) f).support = (taylor a f).support := by
    ext i
    rw [mem_support_iff, mem_support_iff, coeff_reflect hf]
    exact not_congr ((isUnit_one.neg.pow i).mul_right_eq_zero)
  rw [orderAt, orderAt, trailingDegree, trailingDegree, he]

theorem orders_reflect (hp : Odd p) (a : ZMod p) :
    orderAt (-1-a) (A w) = orderAt a (A w) ∧ orderAt (-1-a) (B w) = orderAt a (B w) ∧
      ∀ j, orderAt (-1-a) ((wordRow w).coeff j) = orderAt a ((wordRow w).coeff j) :=
  ⟨orderAt_reflect (A_reflect w hp) a, orderAt_reflect (B_reflect w hp) a,
    fun j => orderAt_reflect (row_coeff_reflect w hp j) a⟩

theorem orders_neg_one (hp : Odd p) :
    orderAt (-1) (A w) = d w ∧ orderAt (-1) (B w) = e w := by
  obtain ⟨ha,hb,_⟩ := orders_reflect w hp 0
  simpa only [orderAt, sub_zero, taylor_zero, d, e] using And.intro ha hb

end WittCarryAtlas.Geometry
