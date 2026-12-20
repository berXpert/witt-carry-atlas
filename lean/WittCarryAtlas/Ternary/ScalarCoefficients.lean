import WittCarryAtlas.Ternary.ScalarPrecision

/-! # Ordinary coefficients and the small multiples of q -/

noncomputable section

namespace WittCarryAtlas.Ternary

open Witt

local notation "R" => integralAt 3

variable {b : ℤ} {r q L k : ℕ}

private theorem neg_pow_mem (b : ℤ) (i : ℕ) : (-(b : ℚ)) ^ i ∈ R :=
  (R).pow_mem ((R).neg_mem (intCast_mem R b)) _

/-- The q gained in the numerator pays for division by any k not divisible by q. -/
theorem scalarD_ordinary (hb : b = 1 ∨ b = -1) (hq : ∃ s : ℕ, q = 3^s)
    (hL : ∃ t : ℕ, L = 3^t) (hn : 3^r = q*L) (hk : 0 < k)
    (hlt : k ≤ 3*L) (hnd : ¬q ∣ k) :
    (scalarD r b).coeff k ∈ negligible 3 := by
  obtain ⟨x,hx,ex⟩ := scalarProduct_basic hL hlt 3 q
  obtain ⟨y,hy,ey⟩ := scalarProduct_basic hL hlt 1 q
  rw [one_mul] at ey
  rw [scalarD_coeff_product hb r hk, pow_succ', hn, ← Nat.mul_assoc, ex, ey]
  have hdiv : (q : ℚ)/k ∈ negligible 3 := by
    obtain ⟨s,rfl⟩ := hq
    exact pow_div_negligible hnd
  convert negligible_mul_integralAt hdiv
    ((R).mul_mem (neg_pow_mem b (k-1)) ((R).sub_mem hx hy)) using 1
  ring

/-- At k=cq with c prime to three, isolate the contribution of j=L. -/
theorem scalarD_multiple (hb : b = 1 ∨ b = -1) (hq : 0 < q)
    (hL : ∃ t : ℕ, L = 3^t) (hn : 3^r = q*L)
    {c : ℕ} (hc : ¬3 ∣ c) (hlt : c*q ≤ 2*L) :
    (scalarD r b).coeff (c*q) -
      (if L < c*q then (-(b : ℚ)) ^ (c*q-1) * (-2) / c else 0) ∈ negligible 3 := by
  have hc0 : 0 < c := Nat.pos_of_ne_zero (fun he => hc (he.symm ▸ dvd_zero _))
  obtain ⟨x,hx,ex⟩ := scalarProduct_single hL hlt 3 q
  obtain ⟨y,hy,ey⟩ := scalarProduct_single hL hlt 1 q
  rw [one_mul] at ey
  rw [scalarD_coeff_product hb r (by positivity), pow_succ', hn, ← Nat.mul_assoc, ex, ey]
  refine negligible_iff_multiple.mpr ⟨_, (R).mul_mem
    ((R).mul_mem (neg_pow_mem b (c*q-1)) ((R).sub_mem hx hy)) (integralAt_inv hc), ?_⟩
  simp only [Nat.cast_mul, Nat.cast_ofNat, Nat.cast_one]
  split <;> field_simp <;> ring

private theorem even_power (hb : b = 1 ∨ b = -1) {k : ℕ} (h : Odd k) :
    (-(b : ℚ)) ^ (k-1) = 1 := by
  have he : Even (k-1) := Nat.even_iff.mpr (by have := Nat.odd_iff.mp h; omega)
  rcases hb with rfl | rfl
  · rw [Int.cast_one, he.neg_one_pow]
  · simp

private theorem odd_power (hb : b = 1 ∨ b = -1) {k : ℕ} (h : Even k) (hp : 0 < k) :
    (-(b : ℚ)) ^ (k-1) = -(b : ℚ) := by
  have ho : Odd (k-1) := Nat.odd_iff.mpr (by have := Nat.even_iff.mp h; omega)
  rcases hb with rfl | rfl
  · rw [Int.cast_one, ho.neg_one_pow]
  · simp

/-- The shared boundary. Division by 3q consumes the extra factor of three. -/
theorem scalarD_boundary (hb : b = 1 ∨ b = -1) (hq : ∃ s : ℕ, q = 3^s)
    {t : ℕ} (hn : 3^r = t*q*q) :
    (scalarD r b).coeff (3*q) - (-(t : ℚ) + 4*t^2*q/3) ∈ negligible 3 := by
  have hp : 0 < q := by obtain ⟨s,rfl⟩ := hq; positivity
  have ho : Odd (3*q) := by
    obtain ⟨s,rfl⟩ := hq
    exact (show Odd (3 : ℕ) by decide).mul (show Odd (3 : ℕ) by decide).pow
  obtain ⟨x,hx,ex⟩ := scalarProduct_pair hq (3*t)
  obtain ⟨y,hy,ey⟩ := scalarProduct_pair hq t
  rw [scalarD_coeff_product hb r (by positivity), even_power hb ho,
    pow_succ', hn, ← Nat.mul_assoc, ← Nat.mul_assoc, ex, ey]
  refine negligible_iff_multiple.mpr ⟨x-y, (R).sub_mem hx hy, ?_⟩
  push_cast
  field_simp
  ring

private theorem adjust {x y z : ℚ} (h : x - y ∈ negligible 3)
    (e : y - z ∈ negligible 3) : x - z ∈ negligible 3 := by
  simpa only [sub_add_sub_cancel] using (negligible 3).add_mem h e

/-- The two linear contributions cancel at 3q for every odd row, even s=0. -/
theorem scalarD_odd_three (hb : b = 1 ∨ b = -1) (s : ℕ) :
    (scalarD (2*s+1) b).coeff (3*3^s) ∈ negligible 3 := by
  have h := scalarD_boundary (r := 2*s+1) hb ⟨s,rfl⟩ (t := 3)
    (by rw [pow_succ', two_mul, pow_add, Nat.mul_assoc])
  rw [← sub_zero ((scalarD _ b).coeff _)]
  apply adjust h
  refine negligible_iff_multiple.mpr ⟨_, (R).sub_mem
    ((R).mul_mem (natCast_mem R 4) (natCast_mem R (3^s))) (R).one_mem, ?_⟩
  push_cast
  ring

theorem scalarD_even_three (hb : b = 1 ∨ b = -1) (s : ℕ) (hs : 2 ≤ s) :
    (scalarD (2*s) b).coeff (3*3^s) - (-1) ∈ negligible 3 := by
  apply adjust (scalarD_boundary hb ⟨s,rfl⟩ (t := 1) (by rw [one_mul, two_mul, pow_add]))
  obtain ⟨m, rfl⟩ := Nat.exists_eq_add_of_le hs
  refine negligible_iff_multiple.mpr ⟨_, (R).mul_mem (natCast_mem R 4)
    (natCast_mem R (3^m)), ?_⟩
  push_cast
  rw [pow_add]
  ring

theorem scalarD_two_nine (hb : b = 1 ∨ b = -1) :
    (scalarD 2 b).coeff 9 ∈ negligible 3 := by
  have h := scalarD_boundary (r := 2) (q := 3) hb ⟨1,rfl⟩ (t := 1) (by decide)
  rw [← sub_zero ((scalarD _ b).coeff _)]
  apply adjust h
  exact negligible_iff_multiple.mpr ⟨1, (R).one_mem, by norm_num⟩

/-- Cancellation at degree nine is a congruence. Its rational coefficient is nonzero. -/
theorem scalarD_two_exact (hb : b = 1 ∨ b = -1) :
    (scalarD 2 b).coeff 9 = 173586 ∧ (scalarD 2 b).coeff 10 = 312455 * (b : ℚ) := by
  have hc : Nat.choose 26 9 = 3124550 := by
    rw [Nat.choose_eq_factorial_div_factorial (by decide)]
    decide
  have hd : Nat.choose 26 8 = 1562275 := by
    rw [Nat.choose_eq_factorial_div_factorial (by decide)]
    decide
  rw [scalarD_coeff_choose hb _ (by decide : 0 < 9),
    scalarD_coeff_choose hb _ (by decide : 0 < 10)]
  change (b : ℚ)^8 / 9 * ((Nat.choose 26 8 : ℚ) - Nat.choose 8 8) = _ ∧
    (b : ℚ)^9 / 10 * ((Nat.choose 26 9 : ℚ) - Nat.choose 8 9) = _
  rw [hc, hd, Nat.choose_self, Nat.choose_eq_zero_of_lt (by decide : 8 < 9)]
  rcases hb with rfl | rfl <;> norm_num

theorem scalarD_two_ten (hb : b = 1 ∨ b = -1) :
    (scalarD 2 b).coeff 10 - (-(b : ℚ)) ∈ negligible 3 := by
  rw [(scalarD_two_exact hb).2]
  exact ⟨1, by decide, 104152*b, by push_cast; ring⟩

/-- Before the exceptional denominator L, neither product contributes
at any small multiple c q with c prime to three. -/
theorem scalarD_early (hb : b = 1 ∨ b = -1) (hq : 0 < q)
    (hL : ∃ t : ℕ, L = 3^t) (hn : 3^r = q*L)
    {c : ℕ} (hc : ¬3 ∣ c) (hlt : c*q ≤ L) :
    (scalarD r b).coeff (c*q) ∈ negligible 3 := by
  have h := scalarD_multiple hb hq hL hn hc (by omega)
  rwa [if_neg (not_lt.mpr hlt), sub_zero] at h

theorem scalarD_even_two (hb : b = 1 ∨ b = -1) (s : ℕ) :
    (scalarD (2*s) b).coeff (2*3^s) - (b : ℚ) ∈ negligible 3 := by
  have hq : 0 < 3^s := by positivity
  have h := scalarD_multiple (r := 2*s) (q := 3^s) (L := 3^s) (c := 2) hb hq
    ⟨s,rfl⟩ (by rw [two_mul, pow_add]) (by decide) le_rfl
  rw [if_pos (by omega : 3^s < 2*3^s), odd_power hb (even_two_mul _) (by omega)] at h
  convert h using 2
  ring

theorem scalarD_odd_four (hb : b = 1 ∨ b = -1) (s : ℕ) :
    (scalarD (2*s+1) b).coeff (4*3^s) - (-(b : ℚ)) ∈ negligible 3 := by
  have hq : 0 < 3^s := by positivity
  have h := scalarD_multiple (r := 2*s+1) (q := 3^s) (L := 3*3^s) (c := 4) hb hq
    ⟨s+1,(pow_succ' _ _).symm⟩ (by rw [pow_succ', two_mul, pow_add]; ring)
    (by decide) (by omega)
  rw [if_pos (by omega : 3*3^s < 4*3^s),
    odd_power hb ((show Even (4 : ℕ) by decide).mul_right _) (by omega)] at h
  apply adjust h
  exact ⟨2, by decide, b, by push_cast; ring⟩

theorem scalarD_odd_five (hb : b = 1 ∨ b = -1) (s : ℕ) :
    (scalarD (2*s+1) b).coeff (5*3^s) - (-1) ∈ negligible 3 := by
  have hq : 0 < 3^s := by positivity
  have h := scalarD_multiple (r := 2*s+1) (q := 3^s) (L := 3*3^s) (c := 5) hb hq
    ⟨s+1,(pow_succ' _ _).symm⟩ (by rw [pow_succ', two_mul, pow_add]; ring)
    (by decide) (by omega)
  have ho : Odd (5*3^s) := (show Odd (5 : ℕ) by decide).mul (show Odd (3 : ℕ) by decide).pow
  rw [if_pos (by omega : 3*3^s < 5*3^s), even_power hb ho] at h
  apply adjust h
  exact ⟨5, by decide, 1, by norm_num⟩

end WittCarryAtlas.Ternary
