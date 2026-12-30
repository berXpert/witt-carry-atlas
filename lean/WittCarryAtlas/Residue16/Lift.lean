import WittCarryAtlas.Residue16.Scalar

noncomputable section
open Polynomial
namespace WittCarryAtlas.Transport
open Witt Ternary

abbrev rep (u : P) := rational (zeroLift u)

theorem rep_van {d : ℕ} {u : P} (h : Van d u) :
    (d : ℕ∞) ≤ (rep u).trailingDegree := by
  apply le_order_iff.mpr
  intro i hi
  simp [rep, rational, coeff_zeroLift, le_order_iff.mp h i hi]

theorem ninth_change_at {d h N : ℕ} {a b : P} (ha : Van d a) (hb : Van h b) (hh : d ≤ h)
    (hn : N < 6*d+3*h) :
    AgreeThrough 3 N (ninth.comp (rep (a+b))) (ninth.comp (rep a)) := by
  have he : reducePoly 3 ((zeroLift (a+b))^3) =
      reducePoly 3 ((zeroLift a)^3+(zeroLift b)^3) := by
    rw [map_add, map_pow, map_pow, map_pow, reduce_zeroLift, reduce_zeroLift,
      reduce_zeroLift, add_pow_char]
  have hc := (scaled_pow_congr he 1).agree N
  simp only [scaled, map_pow, map_add, pow_one, Nat.cast_ofNat] at hc
  rw [ninth, mul_comp, C_comp, pow_comp, X_comp, mul_comp, C_comp, pow_comp, X_comp,
      show (rep (a+b))^9 = ((rep (a+b))^3)^3 by ring]
  apply hc.trans
  let x := (rep a)^3
  let y := (rep b)^3
  have vx : ((3*d : ℕ) : ℕ∞) ≤ x.trailingDegree := order_pow_ge (rep_van ha) 3
  have vy : ((3*h : ℕ) : ℕ∞) ≤ y.trailingDegree := order_pow_ge (rep_van hb) 3
  have vs : ((3*d : ℕ) : ℕ∞) ≤ (x+y).trailingDegree :=
    order_add_ge vx ((ENat.coe_le_coe.mpr (by omega : 3*d ≤ 3*h)).trans vy)
  have vv : ((6*d : ℕ) : ℕ∞) ≤ ((x+y)^2 + (x+y)*x + x^2).trailingDegree := by
    rw [show 6*d = 2*(3*d) by omega]
    exact order_add_ge (order_add_ge (order_pow_ge vs 2)
      (by rw [two_mul]; exact order_mul_ge vs vx)) (order_pow_ge vx 2)
  intro i hi
  change (C (3:ℚ)⁻¹ * (x+y)^3).coeff i - (C (3:ℚ)⁻¹ * (rep a)^9).coeff i ∈ _
  rw [coeff_C_mul, coeff_C_mul, ← mul_sub, ← coeff_sub,
    show (rep a)^9 = x^3 by unfold x; ring,
    show (x+y)^3-x^3 = y*((x+y)^2+(x+y)*x+x^2) by ring,
    le_order_iff.mp (order_mul_ge vy vv) i (by omega), mul_zero]
  exact (negligible 3).zero_mem

theorem ninth_change {d N : ℕ} {a b : P} (ha : Van d a) (hb : Van (2*d) b)
    (hn : N < 12*d) :
    AgreeThrough 3 N (ninth.comp (rep (a+b))) (ninth.comp (rep a)) :=
  ninth_change_at ha hb (by omega) (by omega)

end WittCarryAtlas.Transport
