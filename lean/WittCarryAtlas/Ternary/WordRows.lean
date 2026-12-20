import WittCarryAtlas.Witt.Substitution
import WittCarryAtlas.Ternary.Scalar

/-! # Specializing a scalar difference at a genuine word response -/

noncomputable section
open Polynomial WittVector

namespace WittCarryAtlas.Ternary
open Witt

/-- Balanced digit representatives, independently of the polynomial lifts. -/
def digitLift (b : ZMod 3) : ℤ := if b = 0 then 0 else if b = 1 then 1 else -1

theorem cast_digitLift : ∀ b : ZMod 3, (digitLift b : ZMod 3) = b := by decide

theorem digitLift_sign {b : ZMod 3} (hb : b ≠ 0) : digitLift b = 1 ∨ digitLift b = -1 := by
  simp only [digitLift, if_neg hb]
  split <;> simp

def wordGhost (w : List (ZMod 3)) (j : ℕ) : ℚ[X] :=
  normalized (row (integralSuffix 3 (w.map digitLift))) j

private theorem reduce_head (w : List (ZMod 3)) :
    reducePoly 3 ((integralSuffix 3 (w.map digitLift)).coeff 0) = A w := by
  rw [← WittVector.map_coeff]
  unfold reducePoly
  rw [reduce_integralSuffix, shift_coeff, Nat.add_zero, List.length_map, List.map_map]
  have h : (Int.castRingHom (ZMod 3)) ∘ digitLift = id := funext cast_digitLift
  rw [h, List.map_id, A, U_eq_coeff]

theorem scalarD_comp (j : ℕ) (b : ℤ) (u : ℤ[X]) :
    (scalarD j b).comp (rational u) =
      carryF 3 (j+1) (C b) u - carryF 3 j (C b) u := by
  rw [scalarD, sub_comp, carryF_comp, carryF_comp]

theorem wordGhost_zero (w : List (ZMod 3)) (N : ℕ) :
    AgreeThrough 3 N (wordGhost w 0) (rational (zeroLift (A w))) := by
  rw [wordGhost, normalized_zero, row_zero]
  obtain ⟨z,hz⟩ := reduce_eq_iff.mp ((reduce_head w).trans (reduce_zeroLift _).symm)
  exact LiftEq.agree ⟨z, by rw [← map_sub, hz]⟩ N

theorem wordGhost_empty (j : ℕ) :
    wordGhost [] j = scalarD j 0 - scalarD j 1 := by
  simp [wordGhost, normalized_empty, scalarD]

/-- Only the divided differences use lift stability. The substitution lemma
can now use a representative with genuine zero coefficients. -/
theorem wordGhost_append (w : List (ZMod 3)) (b : ZMod 3) (j N : ℕ) :
    AgreeThrough 3 N (wordGhost (w ++ [b]) j)
      (wordGhost w (j+1) - (scalarD j (digitLift b)).comp (rational (zeroLift (A w)))) := by
  rw [wordGhost, List.map_append, List.map_singleton, normalized_append, sub_add,
    scalarD_comp]
  have hu := (reduce_head w).trans (reduce_zeroLift _).symm
  exact ((LiftEq.refl 3 _).sub ((carryF_congr rfl hu (j+1)).sub
    (carryF_congr rfl hu j))).agree N

end WittCarryAtlas.Ternary
