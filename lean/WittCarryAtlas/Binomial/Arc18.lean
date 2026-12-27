import WittCarryAtlas.Binomial.Seed

/-! # Normalized contact under monomial substitution

The pair after substitution is a pair of polynomials. No assertion is made
that it is itself realized by appending digits to a Witt word.
-/
noncomputable section
open Polynomial

namespace WittCarryAtlas.Binomial.Arc18
open Witt Ternary
local notation "𝔽" => ZMod 3
local notation "𝒫" => Polynomial (ZMod 3)

variable {x y : 𝒫} {α β s : 𝔽} {a b d e j k : ℕ}

/-- Composition with X^k preserves the low coefficient, including when 3 divides k. -/
theorem first_subst (hk : 0 < k) (hx : First x d α) :
    First (x.comp (X^k)) (k*d) α := by
  simpa only [one_pow, one_mul, Nat.mul_comm d k] using hx.subst17 (first_X17 k) hk

theorem residual_subst (x y : 𝒫) (a b : ℕ) (s : 𝔽) (k : ℕ) :
    residual (x.comp (X^k)) (y.comp (X^k)) a b s = (residual x y a b s).comp (X^k) := by
  rw [residual, residual, sub_comp, mul_comp, C_comp, pow_comp, pow_comp]

/-- Infinite contact is preserved and reflected. -/
theorem zero_iff (hk : 0 < k) :
    residual (x.comp (X^k)) (y.comp (X^k)) a b s = 0 ↔ residual x y a b s = 0 := by
  rw [residual_subst]
  exact expand_eq_zero hk

/-- Finite contact, with the excess encoded additively to avoid truncated subtraction.
The cross product compares excess per unit of first depth. -/
theorem contact (hk : 0 < k) (hd : 0 < d) (hx : First x d α) (hy : First y e β)
    (hr : HasOrder (residual x y a b s) (a*d+j)) :
    First (x.comp (X^k)) (k*d) α ∧ First (y.comp (X^k)) (k*e) β ∧
    HasOrder (residual (x.comp (X^k)) (y.comp (X^k)) a b s) (a*(k*d)+k*j) ∧
    0 < k*d ∧ (k*j)*d = j*(k*d) := by
  refine ⟨first_subst hk hx, first_subst hk hy, ?_, Nat.mul_pos hk hd, by ring⟩
  have hf : First (residual x y a b s) (a*d+j) ((residual x y a b s).coeff (a*d+j)) :=
    ⟨le_of_eq (Eq.symm hr), rfl, hr.coeff_ne_zero⟩
  rw [residual_subst, show a*(k*d)+k*j = k*(a*d+j) by ring]
  exact (first_subst hk hf).order

/-- On the matching branch the old unit excess supplies the exact new contact.
No safety condition on the word is required. -/
theorem word_contact {w : List 𝔽} (hk : 0 < k)
    (ht : b * secondDepth w = a * depth w) (hs : s * lowSign w ^ a = secondSign w ^ b)
    (hj : wordExcess w a b = ↑j) :
    First ((A w).comp (X^k)) (k*depth w) (lowSign w) ∧
    First ((B w).comp (X^k)) (k*secondDepth w) (secondSign w) ∧
    HasOrder (residual ((A w).comp (X^k)) ((B w).comp (X^k)) a b s)
      (a*(k*depth w)+k*j) ∧
    0 < k*depth w ∧ (k*j)*depth w = j*(k*depth w) := by
  apply contact hk (depth_pos w) (depth_first w) (second_first w)
  rw [HasOrder, word_order ht hs, hj, ENat.coe_add]

local notation "seed" => ([1,0,2,2,0,0,1,1] : List 𝔽)

/-- For 10220011 the excess becomes k at depth 63k. -/
theorem seed_contact (hk : 0 < k) :
    First ((A seed).comp (X^k)) (k*63) (-1) ∧
    First ((B seed).comp (X^k)) (k*72) (-1) ∧
    HasOrder (residual ((A seed).comp (X^k)) ((B seed).comp (X^k)) 8 7 (-1))
      (8*(k*63)+k) := by
  obtain ⟨_, hd, he, hα, hβ⟩ := seed_data
  have h := word_contact (w := seed) (a := 8) (b := 7) (s := -1) (j := 1) hk
    (by rw [hd, he]) (by rw [hα, hβ]; decide) (by exact seed_excess)
  rw [hd, he, hα, hβ, mul_one] at h
  exact ⟨h.1, h.2.1, h.2.2.1⟩

end WittCarryAtlas.Binomial.Arc18
