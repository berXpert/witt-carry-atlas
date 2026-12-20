import WittCarryAtlas.Ternary.OpposedRatio

/-! # The strict gap forced by a positive power of three -/
noncomputable section
open Polynomial

namespace WittCarryAtlas.Ternary
open Witt
local notation "𝔽" => ZMod 3
local notation "𝒫" => Polynomial (ZMod 3)

theorem power_strict_gap (w : List 𝔽) (k : ℕ) (hk : 1 ≤ k)
    (hd : d w = ↑(3^k : ℕ)) : ↑(7*W w : ℕ) < 6*d w := by
  have ho : ¬2 ∣ 3^k := fun h => (by decide : ¬ 2 ∣ 3) (Nat.prime_two.dvd_of_dvd_pow h)
  have hr : ↑(W w) < d w := by
    apply lt_of_le_of_ne (run_law w).1
    rw [hd,ne_eq,ENat.coe_inj]
    intro he
    obtain ⟨a,u,_,hw,ha⟩ := weight_count w
    cases a with
    | zero =>
      rw [ha rfl] at hw
      have : 1 < 3^k := one_lt_pow₀ (by decide) (by omega)
      simp at hw
      omega
    | succ a =>
      apply ho
      rw [← he,hw,pow_succ]
      exact dvd_mul_of_dvd_left (dvd_mul_left _ _) _
  have hl : ↑(9*W w : ℕ) < 8*d w := by
    apply lt_of_le_of_ne (d_gap w hr)
    intro he
    have := (boundary_divisibility w he.symm).1
    rw [hd,show (8 : ℕ∞) = ↑(8 : ℕ) by rfl,← ENat.coe_mul,ENat.coe_inj] at he
    omega
  have hu : ↑(7*W w : ℕ) ≤ 6*d w := by
    by_contra! h
    exact narrow_no_power (w := w) ⟨hl,h⟩ k (by simpa using hd)
  apply lt_of_le_of_ne hu
  rw [hd,show (6 : ℕ∞) = ↑(6 : ℕ) by rfl,← ENat.coe_mul,ne_eq,ENat.coe_inj]
  intro he
  have hp : Nat.Prime 7 := by decide
  have h : 7 ∣ 6*3^k := he ▸ dvd_mul_right 7 (W w)
  exact (by decide : ¬7 ∣ 3) (hp.dvd_of_dvd_pow
    ((hp.dvd_mul.mp h).resolve_left (by decide)))

end WittCarryAtlas.Ternary
