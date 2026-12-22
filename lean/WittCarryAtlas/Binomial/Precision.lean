import WittCarryAtlas.Binomial.Normalize
import Mathlib.NumberTheory.Padics.PadicVal.Basic

/-! # Frobenius gain and error cutoffs for normalized polynomial powers -/
noncomputable section
open Polynomial

namespace WittCarryAtlas.Binomial
open Ternary
local notation "𝔽" => ZMod 3
local notation "𝒫" => Polynomial (ZMod 3)
variable {x y u v : 𝒫} {α β s : 𝔽} {a b d e h j : ℕ}

variable {g L : ℕ}

private theorem order_power (x : 𝒫) (n : ℕ) :
    (x^n).trailingDegree = (n : ℕ∞) * x.trailingDegree := by
  induction n with
  | zero => simp
  | succ n ih => rw [pow_succ, trailingDegree_mul, ih, Nat.cast_succ, add_mul, one_mul]

private theorem prime_to_three (hu : u.coeff 0 = 1) (hv : v.coeff 0 = 1)
    (hg : ¬3 ∣ g) : (v^g-u^g).trailingDegree = (v-u).trailingDegree := by
  rw [← geom_sum₂_mul, trailingDegree_mul]
  suffices (∑ i ∈ Finset.range g, v^i * u^(g-1-i)).trailingDegree = 0 by
    rw [this, zero_add]
  rw [trailingDegree_eq_zero, coeff_zero_eq_eval_zero]
  rw [coeff_zero_eq_eval_zero] at hu hv
  simpa [eval_finsetSum, hu, hv] using mt (ZMod.natCast_eq_zero_iff g 3).mp hg

/-- Only the factor of three in a common exponent changes the order.
For g = 18 the geometric sum after stripping the ninth power is v + u. -/
theorem power_gain (hu : u.coeff 0 = 1) (hv : v.coeff 0 = 1) (hg : 0 < g) :
    (v^g-u^g).trailingDegree = (3 : ℕ∞)^padicValNat 3 g * (v-u).trailingDegree := by
  obtain ⟨m,hm⟩ := (padicValNat_dvd_iff_le (p := 3) hg.ne').mpr (le_refl _)
  have h : ¬3 ∣ m := by
    intro hd
    apply pow_succ_padicValNat_not_dvd (p := 3) hg.ne'
    rw [pow_succ]
    exact (mul_dvd_mul_left (3^padicValNat 3 g) hd).trans (dvd_of_eq hm.symm)
  rw [Nat.mul_comm] at hm
  calc
    _ = ((v^m-u^m)^(3^padicValNat 3 g)).trailingDegree := by
      rw [sub_pow_char_pow, ← pow_mul, ← pow_mul, ← hm]
    _ = _ := by rw [order_power, prime_to_three hu hv h, Nat.cast_pow]; norm_num

theorem scale_excess (hu : u.coeff 0 = 1) (hv : v.coeff 0 = 1) (hg : 0 < g) :
    excess u v (g*a) (g*b) = (3 : ℕ∞)^padicValNat 3 g * excess u v a b := by
  rw [excess, Nat.mul_comm g a, Nat.mul_comm g b, pow_mul, pow_mul]
  rw [coeff_zero_eq_eval_zero] at hu hv
  exact power_gain (by simp [coeff_zero_eq_eval_zero, hu]) (by simp [coeff_zero_eq_eval_zero, hv]) hg

theorem scale_residual (hx : First x d α) (hy : First y e β)
    (ht : b*e = a*d) (hs : s * α^a = β^b) (hg : 0 < g) :
    (residual x y (g*a) (g*b) (s^g)).trailingDegree =
      ↑(g*a*d) + (3 : ℕ∞)^padicValNat 3 g * excess (unitPart x d α) (unitPart y e β) a b := by
  have ht' : g*b*e = g*a*d := by rw [mul_assoc, ht, mul_assoc]
  have hs' : s^g * α^(g*a) = β^(g*b) := by
    rw [Nat.mul_comm g a, Nat.mul_comm g b, pow_mul, pow_mul, ← mul_pow, hs]
  rw [order_normalized hx hy ht' hs', scale_excess (normalize hx).2 (normalize hy).2 hg]

theorem eighteen (hu : u.coeff 0 = 1) (hv : v.coeff 0 = 1) :
    excess (u^18) (v^18) a b = 9 * excess u v a b := by
  have he : padicValNat 3 18 = 2 :=
    le_antisymm (Nat.le_of_not_gt fun h =>
      (by decide : ¬(3:ℕ)^3 ∣ 18) ((padicValNat_dvd_iff_le (by decide : 18 ≠ 0)).mpr h))
      ((padicValNat_dvd_iff_le (by decide : 18 ≠ 0)).mp (by decide))
  have hh := scale_excess (a := a) (b := b) hu hv (by decide : 0 < 18)
  rw [he, show (3 : ℕ∞)^2 = 9 by norm_num] at hh
  simpa only [excess, pow_mul] using hh

private theorem pow_agree (h : Van (x-y) L) (n : ℕ) : Van (x^n-y^n) L := by
  rw [← geom_sum₂_mul]
  exact h.left _

/-- At the boundary both orders may be high and different. -/
theorem transfer (hu : u.coeff 0 = 1) (hv : v.coeff 0 = 1)
    (hx : Van (x-u^18) L) (hy : Van (y-v^18) L) :
    min (9 * excess u v a b) (L : ℕ∞) ≤ excess x y a b ∧
    (9 * excess u v a b < (L : ℕ∞) → excess x y a b = 9 * excess u v a b) := by
  rw [← eighteen hu hv, excess, excess]
  have h : Van ((y^b-x^a)-((v^18)^b-(u^18)^a)) L := by
    rw [sub_sub_sub_comm]
    exact (pow_agree hy b).sub (pow_agree hx a)
  by_cases he : (y^b-x^a).trailingDegree = ((v^18)^b-(u^18)^a).trailingDegree
  · rw [he]
    exact ⟨min_le_left _ _, fun _ => rfl⟩
  rw [Van, order_sub_of_ne he, le_min_iff] at h
  exact ⟨(min_le_right _ _).trans h.1, fun hl => (hl.not_ge h.2).elim⟩

theorem common_gap (hu : Van (u-1) h) (hv : Van (v-1) h)
    (hx : Van (x-u^18) L) (hy : Van (y-v^18) L) :
    Van (x-1) (min (9*h) L) ∧ Van (y-1) (min (9*h) L) := by
  have step {p q : 𝒫} (hp : Van (p-1) h) (hq : Van (q-p^18) L) :
      Van (q-1) (min (9*h) L) := by
    have ht : Van (p^18-1) (9*h) := by
      simpa only [one_pow, ← pow_mul] using (pow_agree hp 2).frob 2
    exact (hq.cut (min_le_right _ _)).trans (ht.cut (min_le_left _ _))
  exact ⟨step hu hx, step hv hy⟩

/-- Equality at the cutoff permits total cancellation, even for units.
Here u = x = y = 1, v = 1 + X and a = b = 1. -/
theorem boundary :
    9 * excess 1 (1+X) 1 1 = 9 ∧
    Van (1 - (1+X)^18) 9 ∧ excess 1 1 1 1 = ⊤ := by
  have hv : Van ((1 : 𝒫) - (1+X)) 1 := by simp [Van]
  have hm := (pow_agree hv 2).frob 2
  refine ⟨?_, ?_, by simp [excess]⟩
  · simp [excess]
  · simpa only [one_pow, ← pow_mul] using hm

end WittCarryAtlas.Binomial
