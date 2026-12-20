import WittCarryAtlas.Witt.Residual

/-! # Actual integral lifts of the normalized experiment -/

noncomputable section

open Polynomial WittVector

namespace WittCarryAtlas.Witt

variable {p : ℕ} [Fact p.Prime]

/-- The initial 1 and the zero padding are exact, independently of the digit lifts. -/
def integralInput (p : ℕ) (w : List ℤ) : WittVector p ℤ[X] :=
  WittVector.mk p fun i => C ((1 :: w)[i]?.getD 0)

theorem integral_padding (p : ℕ) (w : List ℤ) {i : ℕ} (hi : w.length + 1 ≤ i) :
    (integralInput p w).coeff i = 0 := by
  simp [integralInput, List.getElem?_eq_none (show (1 :: w).length ≤ i from hi)]

def integralSuffix (p : ℕ) [Fact p.Prime] (w : List ℤ) :=
  (integralInput p w + teichmuller p X).shift (w.length + 1)

theorem integralSuffix_append (w : List ℤ) (b : ℤ) :
    integralSuffix p (w ++ [b]) = advance (integralSuffix p w) (C b) := by
  let t := teichmuller p (C b)
  have hi : integralInput p (w ++ [b]) =
      integralInput p w + verschiebung^[w.length + 1] t := by
    apply WittVector.ext
    intro i
    rw [coeff_add_of_disjoint]
    · by_cases hi : i < w.length + 1
      · rw [iterate_verschiebung_coeff_eq_zero _ hi, add_zero]
        simp only [integralInput, coeff_mk, ← List.cons_append]
        rw [List.getElem?_append_left (show i < (1 :: w).length from hi)]
      · obtain ⟨k, rfl⟩ := Nat.exists_eq_add_of_le (le_of_not_gt hi)
        rw [integral_padding p w (by omega), zero_add, Nat.add_comm (w.length + 1) k,
          iterate_verschiebung_coeff]
        cases k with
        | zero => simp [integralInput, t]
        | succ k =>
          rw [integral_padding _ _ (by simp), teichmuller_coeff_pos _ _ _ (Nat.succ_pos _)]
    · intro i
      rcases lt_or_ge i (w.length + 1) with h | h
      · exact Or.inr (iterate_verschiebung_coeff_eq_zero _ h)
      · exact Or.inl (integral_padding _ _ h)
  rw [integralSuffix, hi, add_right_comm, List.length_append, List.length_singleton,
    shift_add_digit]
  rfl

/-- Reduction of actual integral lifts gives the original padded input. -/
theorem reduce_integralInput (w : List ℤ) :
    WittVector.map (mapRingHom (Int.castRingHom (ZMod p))) (integralInput p w) =
      input (List.map (Int.castRingHom (ZMod p)) w) := by
  apply WittVector.ext
  rintro (_ | i)
  · simp [integralInput]
  · simp only [WittVector.map_coeff, integralInput, input, coeff_mk, coe_mapRingHom,
      map_C, List.getElem?_cons_succ, List.getElem?_map]
    cases w[i]? <;> simp

theorem reduce_integralSuffix (w : List ℤ) :
    WittVector.map (mapRingHom (Int.castRingHom (ZMod p))) (integralSuffix p w) =
      (input (List.map (Int.castRingHom (ZMod p)) w) + teichmuller p X).shift (w.length + 1) := by
  rw [← reduce_integralInput, integralSuffix]
  apply WittVector.ext
  intro i
  rw [WittVector.map_coeff, shift_coeff, shift_coeff, ← WittVector.map_coeff,
    map_add, map_teichmuller, coe_mapRingHom, Polynomial.map_X]

theorem reduce_wordRow (v : List ℤ) :
    WittVector.map (mapRingHom (Int.castRingHom (ZMod p))) (row (integralSuffix p v)) =
      wordRow (List.map (Int.castRingHom (ZMod p)) v) := by
  rw [row, map_sub, map_verschiebung, reduce_integralSuffix, wordRow, List.length_map]
  rfl

end WittCarryAtlas.Witt
