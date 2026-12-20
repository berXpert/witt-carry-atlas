import WittCarryAtlas.Examples.BranchCertificates
import WittCarryAtlas.Ternary.Siblings
import WittCarryAtlas.Ternary.Children

/-! # Why the two cancellations at 101 and 102 terminate at different degrees -/

open Polynomial

namespace WittCarryAtlas.Examples

open Witt Ternary

local notation "w₀" => ([1, 0] : List (ZMod 3))
local notation "w₁" => ([1, 0, 1] : List (ZMod 3))
local notation "w₂" => ([1, 0, 2] : List (ZMod 3))
local notation "w₁₁" => ([1, 0, 1, 1] : List (ZMod 3))
local notation "w₁₂" => ([1, 0, 1, 2] : List (ZMod 3))
local notation "w₂₁" => ([1, 0, 2, 1] : List (ZMod 3))
local notation "w₂₂" => ([1, 0, 2, 2] : List (ZMod 3))

private theorem sign_one : IsSign 1 := Or.inl rfl
private theorem sign_two : IsSign 2 := Or.inr (by decide)

theorem cancels_101 {b : ZMod 3} (hb : IsSign b) :
    8 < d (w₁ ++ [b]) ↔ b = 1 := by
  have h := d_append_sign_gt_iff (n := 4) witness_101.1 witness_101.2.1 hb
  rwa [show 2 * 4 = (8 : ℕ) by rfl, witness_101.2.2.2] at h

theorem cancels_102 {b : ZMod 3} (hb : IsSign b) :
    8 < d (w₂ ++ [b]) ↔ b = 2 := by
  have h := d_append_sign_gt_iff (n := 4) witness_102.1 witness_102.2.1 hb
  rwa [show 2 * 4 = (8 : ℕ) by rfl, witness_102.2.2.2,
    show (-1 : ZMod 3) = 2 by decide] at h

/-- The two parent responses are negatives only through degree five. -/
theorem parent_sign_break : HasOrder (A w₁ + A w₂) 6 := by
  rw [show w₁ = w₀ ++ [1] by rfl, show w₂ = w₀ ++ [2] by rfl, A_sibling_sum,
    HasOrder, trailingDegree_neg]
  exact prefix_10.2.1

/-- The input comparisons first depart from sign reversal at degree 10.
The extra terms still cancel. The output difference starts two degrees later. -/
theorem comparison_break :
    HasOrder (B w₁ + B w₂) 10 ∧ HasOrder (A w₁ ^ 2 - A w₂ ^ 2) 10 := by
  have hB : HasOrder (B w₁) 8 := witness_101.2.1
  have hC : HasOrder (B w₂) 8 := witness_102.2.1
  have hc (j : Fin 6) :
      (B w₁ + B w₂).coeff (8 + j.val) = ![0, 0, 1, 1, -1, -1] j := by
    rw [coeff_add]
    refine (congrArg₂ (fun x y : ZMod 3 × ZMod 3 => x.1 + y.1)
      (terms_101 j) (terms_102 j)).trans ?_
    revert j
    decide +kernel
  constructor
  · have ht : (B w₁ + B w₂).coeff 10 = 1 := hc 2
    refine hasOrder_iff.mpr ⟨?_, ne_of_eq_of_ne ht one_ne_zero⟩
    intro i hi
    by_cases h : i < 8
    · rw [coeff_add, (hasOrder_iff.mp hB).1 i h, (hasOrder_iff.mp hC).1 i h, add_zero]
    have : i = 8 ∨ i = 9 := by omega
    rcases this with rfl | rfl
    · exact hc 0
    · exact hc 1
  · have hd : HasOrder (A w₀) 2 := prefix_10.1
    rw [sq_sub_sq, show A w₁ - A w₂ = A w₀ ^ 2 from A_sibling_difference w₀]
    exact parent_sign_break.mul hd.sq

/-- The first difference comes from B(10)². The next coefficient of that
square vanishes, so the two children agree again in degree 13. -/
theorem first_split :
    HasOrder (A w₁₁ - A w₂₂) 12 ∧ (A w₁₁ - A w₂₂).coeff 12 = 1 ∧
      (A w₁₁ - A w₂₂).coeff 13 = 0 := by
  have h := repeated_difference_order (n := 2) (m := 6) prefix_10.1 prefix_10.2.1 (by decide)
  refine ⟨h.1, h.2, ?_⟩
  have hB : HasOrder (B w₀) 6 := prefix_10.2.1
  have h13 := repeated_difference_coeff (n := 2) (m := 6) (k := 13)
    prefix_10.1 prefix_10.2.1 (by decide) (by decide)
  rw [show (13 : ℕ) = 2 * 6 + 1 by rfl, hB.coeff_sq_succ, prefix_10.2.2.2,
    mul_zero, ← coeff_sub] at h13
  exact h13

private theorem coeff_1011 (i : Fin 6) :
    (A w₁₁).coeff (8 + i.val) = ![0, 0, 0, 0, 1, -1] i := by
  rw [show w₁₁ = w₁ ++ [1] by rfl, A]
  rw [U_append_sign w₁ sign_one, map_one, one_mul, coeff_sub]
  refine (congrArg (fun x : ZMod 3 × ZMod 3 => x.1 - x.2) (terms_101 i)).trans ?_
  revert i
  decide +kernel

theorem witness_1011 :
    d w₁₁ = 12 ∧ e w₁₁ = 12 ∧ (A w₁₁).coeff 12 = 1 ∧ (B w₁₁).coeff 12 = -1 := by
  have hr : (8 : ℕ∞) < d w₁₁ := (cancels_101 sign_one).mpr rfl
  have hc : (A w₁₁).coeff 12 = 1 := coeff_1011 4
  have ha : HasOrder (A w₁₁) 12 := by
    refine hasOrder_iff.mpr ⟨?_, ne_of_eq_of_ne hc one_ne_zero⟩
    intro i hi
    by_cases h : i ≤ 8
    · exact (lt_order_iff (m := 8) (f := A w₁₁)).mp hr i h
    have : i = 9 ∨ i = 10 ∨ i = 11 := by omega
    rcases this with rfl | rfl | rfl
    · exact coeff_1011 1
    · exact coeff_1011 2
    · exact coeff_1011 3
  exact ⟨ha, second_1011.1, hc, second_1011.2⟩

/-- Use the difference identity at the common prefix to recover the second
cancelling child's first order and sign from the first child's coefficients. -/
theorem witness_1022 :
    d w₂₂ = 13 ∧ e w₂₂ = 12 ∧ (A w₂₂).coeff 13 = -1 ∧ (B w₂₂).coeff 12 = 1 := by
  have ha : HasOrder (A w₁₁) 12 := witness_1011.1
  have hr := (ha.lt_sub_iff first_split.1).mpr (witness_1011.2.2.1.trans first_split.2.1.symm)
  rw [sub_sub_cancel] at hr
  have h13 : (A w₂₂).coeff 13 = -1 := by
    have h := first_split.2.2
    rw [coeff_sub, sub_eq_zero] at h
    exact h.symm.trans (coeff_1011 5)
  have ht : HasOrder (A w₂₂) 13 := by
    refine hasOrder_iff.mpr ⟨fun i hi => lt_order_iff.mp hr i (by omega), ?_⟩
    rw [h13]
    decide
  exact ⟨ht, second_1022.1, h13, second_1022.2⟩

private theorem transfer_second {u v : List (ZMod 3)} {c : ZMod 3}
    (h : e u = 12 ∧ (B u).coeff 12 = c)
    (hc : ∀ i ≤ 12, (B u).coeff i = (B v).coeff i) :
    e v = 12 ∧ (B v).coeff 12 = c := by
  have hu : HasOrder (B u) 12 := h.1
  have hv : HasOrder (B v) 12 := by
    apply hasOrder_iff.mpr
    constructor
    · intro i hi
      rw [← hc i hi.le]
      exact (hasOrder_iff.mp hu).1 i hi
    · rw [← hc 12 le_rfl]
      exact hu.coeff_ne_zero
  exact ⟨hv, (hc 12 le_rfl).symm.trans h.2⟩

theorem witness_1012 :
    d w₁₂ = 8 ∧ e w₁₂ = 12 ∧ (A w₁₂).coeff 8 = -1 ∧ (B w₁₂).coeff 12 = -1 := by
  have hd := d_append_other_sign (n := 4) witness_101.1 witness_101.2.1 sign_two
    (by rw [show 2 * 4 = (8 : ℕ) by rfl, witness_101.2.2.2]; decide)
  have ha : (A w₁₂).coeff 8 = -1 := by
    rw [show w₁₂ = w₁ ++ [2] by rfl, A, U_append_sign w₁ sign_two, coeff_sub, coeff_C_mul]
    exact (congrArg (fun x : ZMod 3 × ZMod 3 => x.1 - 2 * x.2) (terms_101 0)).trans (by decide)
  have he : e w₁₂ = 12 ∧ (B w₁₂).coeff 12 = -1 := by
    apply transfer_second second_1011
    intro i hi
    exact B_sibling_coeff (n := 4) (m := 8) (k := i) witness_101.1 witness_101.2.1
      (by omega) (by omega)
  exact ⟨hd, he.1, ha, he.2⟩

theorem witness_1021 :
    d w₂₁ = 8 ∧ e w₂₁ = 12 ∧ (A w₂₁).coeff 8 = 1 ∧ (B w₂₁).coeff 12 = 1 := by
  have hd := d_append_other_sign (n := 4) witness_102.1 witness_102.2.1 sign_one
    (by rw [show 2 * 4 = (8 : ℕ) by rfl, witness_102.2.2.2]; decide)
  have ha : (A w₂₁).coeff 8 = 1 := by
    rw [show w₂₁ = w₂ ++ [1] by rfl, A, U_append_sign w₂ sign_one, coeff_sub, coeff_C_mul]
    exact (congrArg (fun x : ZMod 3 × ZMod 3 => x.1 - 1 * x.2) (terms_102 0)).trans (by decide)
  have he : e w₂₁ = 12 ∧ (B w₂₁).coeff 12 = 1 := by
    apply transfer_second second_1022
    intro i hi
    exact (B_sibling_coeff (n := 4) (m := 8) (k := i) witness_102.1 witness_102.2.1
      (by omega) (by omega)).symm
  exact ⟨hd, he.1, ha, he.2⟩

end WittCarryAtlas.Examples
