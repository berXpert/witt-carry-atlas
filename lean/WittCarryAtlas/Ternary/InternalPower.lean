import WittCarryAtlas.Ternary.RunLaw
import WittCarryAtlas.Witt.Nonvanishing

/-! # Displacement of the tracked second scalar term -/

noncomputable section
open Polynomial

namespace WittCarryAtlas.Ternary
open Witt

/-- In the update the second scalar term has positive sign. This window
uses the actual order of the input, including a rise above its weight. -/
theorem wordGhost_internal (v : List (ZMod 3)) {b : ZMod 3} (hb : b ≠ 0)
    (s : ℕ) (hs : 2 ≤ s) :
    let u := rational (zeroLift (A v))
    AgreeThrough 3 (3*3^s * (A v).natTrailingDegree) (wordGhost (v ++ [b]) (2*s))
      (wordGhost v (2*s+1) - C (digitLift b : ℚ) * u^(2*3^s) + u^(3*3^s)) := by
  dsimp only
  have hm := (d_bounds v).1
  rw [d_eq_natTrailingDegree, ← ENat.coe_one, ENat.coe_le_coe] at hm
  have hu : ((A v).natTrailingDegree : ℕ∞) ≤ (A v).trailingDegree :=
    (d_eq_natTrailingDegree v).symm.le
  have hc := (scalarD_even_sharp (digitLift_sign hb) s hs).comp_zeroLift hu
    (M := 3*3^s * (A v).natTrailingDegree) (Nat.mul_lt_mul_of_pos_right (Nat.lt_succ_self _) hm)
  simp only [sub_comp, mul_comp, C_comp, pow_comp, X_comp, map_neg, map_one,
    neg_one_mul, ← sub_eq_add_neg] at hc
  rw [sub_add]
  exact (wordGhost_append v b _ _).trans ((AgreeThrough.refl _ _ _).sub hc)

/-- The corresponding initial source enters with the same sign. -/
theorem wordGhost_initial (s : ℕ) (hs : 2 ≤ s) :
    AgreeThrough 3 (3*3^s) (wordGhost [] (2*s)) (-(X^(2*3^s)) + X^(3*3^s)) := by
  have h : AgreeThrough 3 (3*3^s) (scalarD (2*s) 0) 0 := by
    have hq : 3*3^s < 3^(2*s) := by
      rw [mul_comm, ← pow_succ]
      exact pow_lt_pow_right₀ (by decide) (by omega)
    intro i hi
    have hi' : i < 3^(2*s+1) := by rw [pow_succ]; omega
    simp [scalarD_zero_digit, (hi.trans_lt hq).ne, hi'.ne]
  rw [wordGhost_empty]
  simpa [sub_eq_add_neg, add_comm] using h.sub (scalarD_even_sharp (b := 1) (Or.inl rfl) s hs)

private theorem power_order (v : List (ZMod 3)) (k : ℕ) :
    HasOrder (A v ^ k) (k * (A v).natTrailingDegree) := by
  induction k with
  | zero => simp [HasOrder]
  | succ k ih =>
    rw [pow_succ, Nat.succ_mul]
    exact ih.mul (d_eq_natTrailingDegree v)

/-- The inequality works for *any* suffix of this length. The scalar
interpretation requires a unit at its start and s at least two. -/
theorem internal_power_bound (v u : List (ZMod 3)) (s : ℕ) (hu : u.length = 2*s+1) :
    HasOrder (A v ^ (3*3^s)) (3*3^s * (A v).natTrailingDegree) ∧
    3 * W (v ++ u) ≤ 2 * (3*3^s * (A v).natTrailingDegree) := by
  refine ⟨power_order _ _, ?_⟩
  have h := (W_suffix v u).1
  rw [hu, H_odd] at h
  have hd := (run_law v).1
  rw [d_eq_natTrailingDegree, ENat.coe_le_coe] at hd
  calc
    _ ≤ 3 * ((A v).natTrailingDegree * (2*3^s)) :=
      Nat.mul_le_mul_left _ (h.trans (Nat.mul_le_mul_right _ hd))
    _ = _ := by ring

theorem initial_power_bound (w : List (ZMod 3)) (s : ℕ) (hw : w.length = 2*s) :
    9 * W w ≤ 4 * (3*3^s) := by
  have h := (W_le_H w).1
  rw [hw] at h
  cases s with
  | zero => simp [H] at h; simp; omega
  | succ s =>
    rw [show 2*(s+1) = 2*s+2 by omega, H_even] at h
    rw [pow_succ]; omega

/-- In particular both displacement tests apply whenever every even run survives. -/
theorem displacement_of_no_cancel (w : List (ZMod 3))
    (h : ∀ R ∈ runs w, R.length%2 = 0 → R.headD 0 ≠ evenSum R) :
    2*d w < ↑(3*W w : ℕ) := by
  rw [(d_eq_W_iff w).mpr h, show (2 : ℕ∞) = ↑(2 : ℕ) by rfl, ← ENat.coe_mul,
    ENat.coe_lt_coe]
  have := W_pos w
  omega

theorem internal_power_displaced (v u : List (ZMod 3)) (s : ℕ) (hu : u.length = 2*s+1)
    (h : 2*d (v ++ u) < ↑(3*W (v ++ u) : ℕ)) :
    d (v ++ u) < (A v ^ (3*3^s)).trailingDegree := by
  obtain ⟨he,hm⟩ := internal_power_bound v u s hu
  rw [d_eq_natTrailingDegree, show (2 : ℕ∞) = ↑(2 : ℕ) by rfl, ← ENat.coe_mul, ENat.coe_lt_coe] at h
  unfold HasOrder at he
  rw [d_eq_natTrailingDegree, he, ENat.coe_lt_coe]
  omega

theorem initial_power_displaced (w : List (ZMod 3)) (s : ℕ) (hw : w.length = 2*s)
    (h : 2*d w < ↑(3*W w : ℕ)) : d w < ↑(3*3^s : ℕ) := by
  have := initial_power_bound w s hw
  rw [d_eq_natTrailingDegree, show (2 : ℕ∞) = ↑(2 : ℕ) by rfl, ← ENat.coe_mul, ENat.coe_lt_coe] at h
  rw [d_eq_natTrailingDegree, ENat.coe_lt_coe]
  omega

end WittCarryAtlas.Ternary
