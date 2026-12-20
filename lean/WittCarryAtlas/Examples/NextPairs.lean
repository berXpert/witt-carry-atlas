import WittCarryAtlas.Examples.NextCertificates
import WittCarryAtlas.Examples.ZeroContinuations

/-! # The nonzero children of 10110 and 10220

The square leads for either sign. One certified B row per parent determines
both second orders. The sharp separation degrees exceed the table cutoff.
-/

open Polynomial

namespace WittCarryAtlas.Examples

open Witt Ternary

local notation "p" => ([1, 0, 1, 1, 0] : List (ZMod 3))
local notation "q" => ([1, 0, 2, 2, 0] : List (ZMod 3))

private theorem first_10110 {b : ZMod 3} (hb : IsSign b) :
    d (p ++ [b]) = 26 ∧ (A (p ++ [b])).coeff 26 = -b := by
  apply first_of_square_lt (n := 13) witness_10110.1 _ hb
  rw [witness_10110.2.1]
  exact ENat.coe_lt_coe.mpr (by decide : 2 * 13 < 36)

theorem witness_101101 :
    d (p ++ [1]) = 26 ∧ e (p ++ [1]) = 36 ∧
    (A (p ++ [1])).coeff 26 = -1 ∧ (B (p ++ [1])).coeff 36 = -1 := by
  obtain ⟨hd, ha⟩ := first_10110 (Or.inl rfl)
  exact ⟨hd, second_101101.1, ha, second_101101.2⟩

theorem witness_101102 :
    d (p ++ [2]) = 26 ∧ e (p ++ [2]) = 36 ∧
    (A (p ++ [2])).coeff 26 = 1 ∧ (B (p ++ [2])).coeff 36 = -1 := by
  obtain ⟨hd, ha⟩ := first_10110 (b := 2) (Or.inr (by decide))
  obtain ⟨he, hb⟩ := B_sibling_first (n := 13) (m := 36) (k := 36) witness_10110.1
    witness_10110.2.1 (by decide) (by decide) second_101101
  exact ⟨hd, he, ha.trans (by decide), hb⟩

private theorem first_10220 {b : ZMod 3} (hb : IsSign b) :
    d (q ++ [b]) = 24 ∧ (A (q ++ [b])).coeff 24 = -b := by
  apply first_of_square_lt (n := 12) witness_10220.1 _ hb
  rw [witness_10220.2.1]
  exact ENat.coe_lt_coe.mpr (by decide : 2 * 12 < 37)

theorem witness_102201 :
    d (q ++ [1]) = 24 ∧ e (q ++ [1]) = 36 ∧
    (A (q ++ [1])).coeff 24 = -1 ∧ (B (q ++ [1])).coeff 36 = 1 := by
  obtain ⟨hd, ha⟩ := first_10220 (Or.inl rfl)
  exact ⟨hd, second_102201.1, ha, second_102201.2⟩

theorem witness_102202 :
    d (q ++ [2]) = 24 ∧ e (q ++ [2]) = 36 ∧
    (A (q ++ [2])).coeff 24 = 1 ∧ (B (q ++ [2])).coeff 36 = 1 := by
  obtain ⟨hd, ha⟩ := first_10220 (b := 2) (Or.inr (by decide))
  obtain ⟨he, hb⟩ := B_sibling_first (n := 12) (m := 37) (k := 36) witness_10220.1
    witness_10220.2.1 (by decide) (by decide) second_102201
  exact ⟨hd, he, ha.trans (by decide), hb⟩

theorem B_split_10110 :
    HasOrder (B (p ++ [1]) - B (p ++ [2])) 52 ∧
    (B (p ++ [1]) - B (p ++ [2])).coeff 52 = -1 := by
  exact B_sibling_separation (n := 13) (m := 36) witness_10110.1 witness_10110.2.1 (by decide)

theorem B_split_10220 :
    HasOrder (B (q ++ [1]) - B (q ++ [2])) 48 ∧
    (B (q ++ [1]) - B (q ++ [2])).coeff 48 = -1 := by
  exact B_sibling_separation (n := 12) (m := 37) witness_10220.1 witness_10220.2.1 (by decide)

end WittCarryAtlas.Examples
