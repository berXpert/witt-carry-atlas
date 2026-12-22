import WittCarryAtlas.Geometry.Reflection
import WittCarryAtlas.Binary.Branches

/-! # Boundaries of odd-prime reflection

Two universal failures and five specializations. These use the formal
variable throughout. No enumeration of field values proves a polynomial identity.
-/
noncomputable section
open Polynomial WittVector

namespace WittCarryAtlas.Examples
open Witt Geometry

/-- The normalized zeroth output is 1+X at every prime. -/
theorem head_not_reflected {p : ℕ} [Fact p.Prime] (w : List (ZMod p)) :
    ((input w + teichmuller p X).coeff 0).comp (-1-X) ≠
      (input w + teichmuller p X).coeff 0 := by
  rw [add_coeff_zero, input_zero, teichmuller_coeff_zero, add_comp, one_comp, X_comp]
  intro h
  have e := congrArg (Polynomial.eval 0) h
  simp at e

/-- Already at coordinate one the binary response is −X. Every input
tail contributes only a constant to this coordinate of the sum. -/
theorem binary_not_reflected (w : List (ZMod 2)) :
    ((input w + teichmuller 2 X).coeff 1).comp (-1-X) ≠
      (input w + teichmuller 2 X).coeff 1 := by
  have h : response (input w) X 1 = response (teichmuller 2 1) X 1 := by
    apply response_congr
    intro i hi
    rw [show i = 0 by omega, input_zero, teichmuller_coeff_zero]
  rw [Binary.first_carry, one_mul, response] at h
  rw [sub_eq_iff_eq_add.mp h, add_comp, neg_comp, X_comp,
    show ((input w).coeff 1).comp (-1-X) = (input w).coeff 1 from C_comp]
  intro e
  have he := congrArg (Polynomial.eval 0) (add_right_cancel e)
  simp at he

-- Zero has infinite order at every point.
example (a : ZMod 3) : orderAt a 0 = ⊤ := by simp [orderAt]

-- A leading sign reverses at odd order.
example : (taylor (-1) (A ([] : List (ZMod 3)))).coeff 1 =
    -(A ([] : List (ZMod 3))).coeff 1 := by
  simpa using coeff_reflect (A_reflect [] (by decide : Odd 3)) 0 1

local instance : Fact (Nat.Prime 5) := ⟨by decide⟩
local instance : Fact (Nat.Prime 7) := ⟨by decide⟩

-- A nonempty word at the first odd prime above three, including a trailing zero.
example : orderAt (-1) (B ([2,0] : List (ZMod 5))) = e ([2,0] : List (ZMod 5)) :=
  (orders_neg_one [2,0] (by decide : Odd 5)).2

-- Two nonzero centers, arbitrarily far down the difference row.
example (w : List (ZMod 7)) (j : ℕ) :
    orderAt (5 : ZMod 7) ((wordRow w).coeff j) = orderAt 1 ((wordRow w).coeff j) := by
  rw [show (5 : ZMod 7) = -1-1 by decide]
  exact (orders_reflect w (by decide) 1).2.2 j

-- The sign argument also works over a ring with zero divisors.
example (x : WittVector 3 (ZMod 9)) (t : ZMod 9) :
    response x (-x.coeff 0-t) 1 = response x t 1 :=
  response_reflect (by decide) x t (by decide)

end WittCarryAtlas.Examples
