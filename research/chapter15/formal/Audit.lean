import WittCarryAtlas.Geometry.Reconstruction

open Polynomial WittCarryAtlas WittCarryAtlas.Witt WittCarryAtlas.Geometry.Reconstruction

set_option pp.funBinderTypes true

#check D
#check D_succ_lt
#check integral_difference
#check integral_degree
#check prefix_coefficient
#check recover_digit
#check first_difference
#check infinity_order
#check selected_injective
#check selected_bijective
#check transcript_lower_bound

#print axioms D
#print axioms D_succ_lt
#print axioms integral_difference
#print axioms integral_degree
#print axioms prefix_coefficient
#print axioms recover_digit
#print axioms first_difference
#print axioms infinity_order
#print axioms selected_injective
#print axioms selected_bijective
#print axioms transcript_lower_bound

-- Empty words have no selected indices.
example {p : ℕ} [Fact p.Prime] {w : List (ZMod p)} (hw : w.length = 0) : w = [] :=
  selected_injective hw (fun k hk => by omega)

-- The binary endpoints coincide at length one. The leading digit may be zero.
example : (A ([0] : List (ZMod 2)) - A [1]).natDegree = 1 := by
  exact (first_difference (w := ([0] : List (ZMod 2))) (v := [1]) (k := 0)
    rfl (by decide) (by simp) (by decide)).1

-- A trailing zero is a genuine last digit.
example : (A ([1, 0] : List (ZMod 3)) - A [1, 2]).natDegree = 16 := by
  exact (first_difference (w := ([1, 0] : List (ZMod 3))) (v := [1, 2]) (k := 1)
    rfl (by decide) (by intro j hj; rw [show j = 0 by omega]; rfl) (by decide)).1

-- The shared example, in the agreed subtraction order.
private def u : List (ZMod 3) := [1,1,2,1,1,1,1,2]
private def v : List (ZMod 3) := [1,1,1,1,2,1,1,2]

private theorem prefix_eq : ∀ j < 2, u[j]? = v[j]? := by
  intro j hj
  rcases (by omega : j = 0 ∨ j = 1) with rfl | rfl <;> rfl

example : (A u - A v).natDegree = 19644 ∧ (A u - A v).coeff 19644 = 1 ∧
    HasOrder (reflect 19682 (A u - A v)) 38 := by
  have h := first_difference (w := u) (v := v) rfl (by decide : 2 < u.length)
    prefix_eq (by decide)
  refine ⟨h.1, ?_, infinity_order (w := u) (v := v) rfl (by decide : 2 < u.length)
    prefix_eq (by decide)⟩
  exact h.2.1.trans (by decide)
