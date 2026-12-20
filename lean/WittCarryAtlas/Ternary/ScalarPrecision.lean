import WittCarryAtlas.Ternary.Scalar
import WittCarryAtlas.Witt.LocalRationals

/-! # Local precision of the binomial products

For N = qL, with q and L powers of three, the ordinary precision is q.
Isolating j = L buys a further factor of three for k ≤ 2L. Pairing
j with 3q-j gives precision 9q at the boundary shared by both parities.
-/

noncomputable section

open Finset

namespace WittCarryAtlas.Ternary

open Witt

local notation "R" => integralAt 3

private theorem ratio {L j : ℕ} (hL : ∃ t : ℕ, L = 3^t) (h : ¬L ∣ j) :
    ∃ a ∈ R, (L : ℚ) / j = 3*a := by
  obtain ⟨t,rfl⟩ := hL
  simpa only [Nat.cast_ofNat] using negligible_iff_multiple.mp (pow_div_negligible h)

private theorem three_mem : (3 : ℚ) ∈ R := natCast_mem R 3

private theorem ratio_mem {L j : ℕ} (hL : ∃ t : ℕ, L = 3^t)
    (hj : 0 < j) (hlt : j < 3*L) : (L : ℚ) / j ∈ R := by
  by_cases h : L ∣ j
  · obtain ⟨d,rfl⟩ := h
    have hl : 0 < L := Nat.pos_of_dvd_of_pos (dvd_mul_right L d) hj
    have hd : d < 3 := (Nat.mul_lt_mul_left hl).mp (by omega)
    have h0 : d ≠ 0 := fun he => by simp [he] at hj
    rw [Nat.cast_mul, show (L : ℚ) / (L*d) = (d : ℚ)⁻¹ by field_simp]
    exact integralAt_inv (by omega)
  obtain ⟨a,ha,ea⟩ := ratio hL h
  rw [ea]
  exact (R).mul_mem three_mem ha

/-- The ordinary estimate before dividing by k. -/
theorem scalarProduct_basic {L k : ℕ} (hL : ∃ t : ℕ, L = 3^t)
    (hk : k ≤ 3*L) (a q : ℕ) :
    ∃ z ∈ R, scalarProduct (a*q*L) k = 1 + (q : ℚ)*z := by
  apply prod_precision _ (natCast_mem R q)
  intro j hj
  obtain ⟨hj,hjk⟩ := mem_Ico.mp hj
  refine ⟨-(a*(L/(j : ℚ))), (R).neg_mem ((R).mul_mem (natCast_mem R a)
    (ratio_mem hL hj (hjk.trans_le hk))), ?_⟩
  push_cast
  ring

private theorem single_multiple {j L : ℕ} (hj : 0 < j) (hlt : j < 2*L) (hne : j ≠ L) :
    ¬L ∣ j := by
  rintro ⟨d,rfl⟩
  have hd : d < 2 := (Nat.mul_lt_mul_left (show 0 < L by omega)).mp (by omega)
  rcases (by omega : d = 0 ∨ d = 1) with rfl | rfl <;> simp_all

private theorem prod_except {ι : Type*} [DecidableEq ι] (s : Finset ι) (i : ι)
    (f : ι → ℚ) {d : ℚ} (hd : d ∈ R)
    (hi : i ∈ s → f i ∈ R)
    (h : ∀ j ∈ s, j ≠ i → ∃ z ∈ R, f j = 1 + d*z) :
    ∃ z ∈ R, (∏ j ∈ s, f j) = (if i ∈ s then f i else 1) + d*z := by
  by_cases hm : i ∈ s
  · obtain ⟨z,hz,ez⟩ := prod_precision (s.erase i) hd f fun j hj =>
      h j (mem_erase.mp hj).2 (mem_erase.mp hj).1
    refine ⟨z*f i, (R).mul_mem hz (hi hm), ?_⟩
    rw [if_pos hm, ← prod_erase_mul s f hm, ez]
    ring
  rw [if_neg hm]
  exact prod_precision s hd f fun j hj => h j hj (by rintro rfl; contradiction)

/-- Only j=L contributes at precision 3q in this range. -/
theorem scalarProduct_single {L k : ℕ} (hL : ∃ t : ℕ, L = 3^t)
    (hk : k ≤ 2*L) (a q : ℕ) :
    ∃ z ∈ R, scalarProduct (a*q*L) k =
      (if L < k then 1 - (a : ℚ)*q else 1) + 3*q*z := by
  have hl : 0 < L := by obtain ⟨t,rfl⟩ := hL; positivity
  have he : 1 - (↑(a*q*L : ℕ) : ℚ) / L = 1 - (a : ℚ)*q := by
    push_cast
    field_simp
  unfold scalarProduct
  have hm : L ∈ Ico 1 k ↔ L < k := by simp [show 1 ≤ L from hl]
  simp only [← hm, ← he]
  apply prod_except _ L _ ((R).mul_mem three_mem (natCast_mem R q))
  · intro _
    rw [he]
    exact (R).sub_mem (R).one_mem ((R).mul_mem (natCast_mem R a) (natCast_mem R q))
  intro j hj hne
  obtain ⟨hj,hjk⟩ := mem_Ico.mp hj
  obtain ⟨z,hz,ez⟩ := ratio hL (single_multiple hj (hjk.trans_le hk) hne)
  refine ⟨-(a*z), (R).neg_mem ((R).mul_mem (natCast_mem R a) hz), ?_⟩
  push_cast
  linear_combination -(a : ℚ)*q * ez

private theorem reflected (f : ℕ → ℚ) {q m : ℕ} (h : 3*q = 2*m+1) :
    ∏ j ∈ Ico 1 (3*q), f j =
      ∏ j ∈ Ico 1 (m+1), (f j * f (3*q-j)) := by
  rw [prod_mul_distrib, prod_Ico_reflect f 1 (by omega : m+1 ≤ 3*q+1),
    show 3*q+1-(m+1) = m+1 by omega, Nat.add_sub_cancel,
    prod_Ico_consecutive _ (by omega) (by omega)]

/-- At k=3q both parities require precision 9q. Only the pair q,2q
survives the reflection, even if a factor is exactly zero. -/
theorem scalarProduct_pair {q : ℕ} (hq : ∃ s : ℕ, q = 3^s) (a : ℕ) :
    ∃ z ∈ R, scalarProduct (a*q*q) (3*q) =
      (1 - (a : ℚ)*q)*(1 - (a : ℚ)*q/2) + 9*q*z := by
  have hpos : 0 < q := by obtain ⟨s,rfl⟩ := hq; positivity
  have ho : Odd (3*q) := by
    obtain ⟨s,rfl⟩ := hq
    exact (show Odd (3 : ℕ) by decide).mul (show Odd (3 : ℕ) by decide).pow
  obtain ⟨m,hm⟩ := ho
  let f := fun j : ℕ => 1 - (↑(a*q*q : ℕ) : ℚ) / j
  have he : f q * f (3*q-q) = (1 - (a : ℚ)*q)*(1 - (a : ℚ)*q/2) := by
    unfold f
    rw [show 3*q-q = 2*q by omega]
    push_cast
    field_simp
  have hf : f q * f (3*q-q) ∈ R := by
    rw [he, div_eq_mul_inv]
    have ha := (R).mul_mem (natCast_mem R a) (natCast_mem R q)
    have hi : (2 : ℚ)⁻¹ ∈ R := by
      simpa only [Nat.cast_ofNat] using integralAt_inv (p := 3) (d := 2) (by decide)
    exact (R).mul_mem ((R).sub_mem (R).one_mem ha)
      ((R).sub_mem (R).one_mem ((R).mul_mem ha hi))
  have hn : (9 : ℚ) ∈ R := natCast_mem R 9
  have hm' : q ∈ Ico 1 (m+1) := mem_Ico.mpr ⟨hpos,by omega⟩
  change ∃ z ∈ R, ∏ j ∈ Ico 1 (3*q), f j = _
  rw [reflected f hm, ← he]
  suffices ∃ z ∈ R, (∏ j ∈ Ico 1 (m+1), (f j * f (3*q-j))) =
      (if q ∈ Ico 1 (m+1) then f q * f (3*q-q) else 1) + 9*q*z by
    simpa only [if_pos hm'] using this
  apply prod_except _ q _ ((R).mul_mem hn (natCast_mem R q)) (fun _ => hf)
  intro j hj hne
  obtain ⟨hj,hjm⟩ := mem_Ico.mp hj
  have hnd := single_multiple hj (by omega : j < 2*q) hne
  have hnd' : ¬q ∣ 3*q-j := by
    intro h
    have h' := Nat.dvd_sub (dvd_mul_left q 3) h
    rw [Nat.sub_sub_self (by omega)] at h'
    exact hnd h'
  obtain ⟨u,hu,eu⟩ := ratio hq hnd
  obtain ⟨v,hv,ev⟩ := ratio hq hnd'
  have ha := natCast_mem R a
  refine ⟨a * ((a : ℚ)*q-3) * u * v,
    (R).mul_mem ((R).mul_mem ((R).mul_mem ha
      ((R).sub_mem ((R).mul_mem ha (natCast_mem R q)) three_mem)) hu) hv, ?_⟩
  have h0 : 0 < 3*q-j := by omega
  have ee : f j * f (3*q-j) =
      1 + (a : ℚ)*q*(a*q-3)*(q/(j : ℚ))*(q/(↑(3*q-j : ℕ) : ℚ)) := by
    unfold f
    have hnz : (↑(3*q-j : ℕ) : ℚ) ≠ 0 := by positivity
    push_cast
    field_simp
    rw [Nat.cast_sub (by omega : j ≤ 3*q)]
    push_cast
    ring
  rw [ee, eu, ev]
  ring

end WittCarryAtlas.Ternary
