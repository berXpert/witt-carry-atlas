import WittCarryAtlas.Ternary.TriplingStrip

/-! # Two endpoint shapes for the tripling error -/
noncomputable section
open Polynomial Finset

namespace WittCarryAtlas.Ternary
open Witt
local notation "R" => integralAt 3
local notation "Z" => negligible 3
variable {B D k j : ℕ} {b : ℤ}

private theorem drop_error (hB : ∃ a : ℕ, B = 3^a) (hk : 0 < k) (ht : k ≤ 3*B)
    (hD : 3 ∣ D) (h : B ∣ 3*D^2) (hs : k = 3*B → B ∣ D^2) :
    productDelta (D*B) k / k - (if 2*B < k then 8*(D : ℚ)^2/k else 0) ∈ Z := by
  obtain ⟨z,hz,he⟩ := productDelta_bound hB ht hD
  have hp : 0 < B := by omega
  have hh {c : ℕ} (hc : B ∣ c) (hn : ¬B ∣ k) : (c : ℚ)/k ∈ Z := by
    obtain ⟨a,rfl⟩ := hB
    obtain ⟨s,rfl⟩ := hc
    rw [Nat.cast_mul,mul_div_right_comm]
    exact negligible_mul_integralAt (pow_div_negligible hn) (natCast_mem _ _)
  have h3 : (3 : ℚ)*D^2/k ∈ Z ∨ ¬ (B < k ∧ k < 2*B) := by
    by_cases hl : B < k ∧ k < 2*B
    · left
      have hn : ¬B ∣ k := by
        rintro ⟨t,rfl⟩
        have : t < 2 := (Nat.mul_lt_mul_left hp).mp (by omega)
        interval_cases t <;> omega
      simpa using hh h hn
    exact .inr hl
  have h9 : (9 : ℚ)*D^2/k ∈ Z := by
    by_cases hl : k = 3*B
    · obtain ⟨t,he⟩ := hs hl
      have hh' : (D : ℚ)^2 = B*(t : ℚ) := by exact_mod_cast he
      rw [hl,hh']
      refine negligible_iff_multiple.mpr ⟨_,natCast_mem _ t,?_⟩
      push_cast; field_simp; ring
    have hn : ¬3*B ∣ k := fun h => hl (le_antisymm ht (Nat.le_of_dvd hk h))
    obtain ⟨a,rfl⟩ := hB
    obtain ⟨s,hs⟩ := h
    have hx : 9*D^2 = 3^(a+1)*s := by rw [pow_succ' 3 a,mul_assoc,← hs]; ring
    rw [← show (↑(9*D^2 : ℕ) : ℚ) = 9*D^2 by push_cast; rfl,hx,Nat.cast_mul,mul_div_right_comm]
    exact negligible_mul_integralAt (pow_div_negligible (by rw [pow_succ']; exact hn)) (natCast_mem _ _)
  rw [he]
  split_ifs with h1 h2
  · omega
  · convert negligible_mul_integralAt h9 hz using 1; ring
  · convert negligible_mul_integralAt (h3.resolve_right (by omega)) hz using 1; ring
  · convert negligible_mul_integralAt h9 hz using 1; ring

private theorem endpoint {K : ℕ} (hB : ∃ a : ℕ, B = 3^a) (hk : 0 < k)
    (hK : k ≤ K) (ht : K ≤ 3*B) (hD : 3 ∣ D) (h : B ∣ 3*D^2)
    (hs : k = 3*B → B ∣ D^2) (he : 2*B < K)
    (hn : 2*B < k → k < K → (D : ℚ)^2/k ∈ Z) :
    productDelta (D*B) k / k - (if k = K then 8*(D : ℚ)^2/K else 0) ∈ Z := by
  have hx := drop_error hB hk (hK.trans ht) hD h hs
  by_cases hh : k = K
  · subst k; rw [if_pos he] at hx; rwa [if_pos rfl]
  rw [if_neg hh,sub_zero]
  split at hx
  · rename_i hp
    have hl := negligible_mul_integralAt (hn hp (lt_of_le_of_ne hK hh)) (natCast_mem R 8)
    convert (Z).add_mem hx hl using 1
    push_cast; ring
  · simpa only [sub_zero] using hx

theorem productDelta_power {c : ℕ} (hB : ∃ a : ℕ, B = 3^a) (hk : 0 < k) (ht : k ≤ 3*B)
    (hD : 3 ∣ D) (he : D^2 = c*B) :
    productDelta (D*B) k / k - (if k = 3*B then 8*(c : ℚ)/3 else 0) ∈ Z := by
  have hp : 0 < B := by omega
  have hd : B ∣ D^2 := by rw [he]; exact dvd_mul_left _ _
  have hh : (D : ℚ)^2 = c*(B : ℚ) := by exact_mod_cast he
  rw [show 8*(c : ℚ)/3 = 8*(D : ℚ)^2/(↑(3*B : ℕ) : ℚ) by rw [hh]; push_cast; field_simp]
  apply endpoint hB hk ht le_rfl hD (dvd_mul_of_dvd_right hd _) (fun _ => hd) (by omega)
  intro h1 h2
  rw [hh,mul_comm,mul_div_right_comm]
  obtain ⟨a,rfl⟩ := hB
  apply negligible_mul_integralAt _ (natCast_mem _ _)
  apply pow_div_negligible
  rintro ⟨s,hs⟩
  have : s < 3 := (Nat.mul_lt_mul_left hp).mp (by omega)
  interval_cases s <;> omega

theorem productDelta_middle (hD : 3 ∣ D) (hd : ∃ t : ℕ, D = 3^t)
    (hk : 0 < k) (ht : k ≤ 7*D^2) :
    productDelta (D*(3*D^2)) k / k - (if k = 7*D^2 then 8/7 else 0) ∈ Z := by
  obtain ⟨t,rfl⟩ := hd
  have hp : 0 < (3^t)^2 := by positivity
  rw [show (8/7 : ℚ) = 8*((↑(3^t : ℕ) : ℚ)^2)/(↑(7*(3^t)^2 : ℕ) : ℚ) by push_cast; field_simp]
  apply endpoint ⟨2*t+1,by rw [pow_succ' 3 (2*t),mul_comm 2,pow_mul]⟩ hk ht (by omega)
    hD (dvd_refl _) (by intro; omega) (by omega)
  intro h1 h2
  rw [← Nat.cast_pow,← pow_mul]
  apply pow_div_negligible
  rw [pow_mul]
  rintro ⟨s,hs⟩
  have : s < 7 := (Nat.mul_lt_mul_left hp).mp (by omega)
  interval_cases s <;> omega

end WittCarryAtlas.Ternary
