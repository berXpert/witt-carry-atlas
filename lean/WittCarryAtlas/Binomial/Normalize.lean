import WittCarryAtlas.Binomial.Order
import WittCarryAtlas.Ternary.Parameter17

/-! # Removing the common monomial without subtracting orders -/
noncomputable section
open Polynomial

namespace WittCarryAtlas.Binomial
open Ternary
local notation "𝔽" => ZMod 3
local notation "𝒫" => Polynomial (ZMod 3)
variable {x y u v : 𝒫} {α β s : 𝔽} {a b d e h j : ℕ}

/-- Strip the order and low coefficient using monic polynomial division. -/
def unitPart (x : 𝒫) (d : ℕ) (α : 𝔽) : 𝒫 := C α⁻¹ * (x /ₘ X^d)

theorem normalize (hx : First x d α) :
    x = C α * X^d * unitPart x d α ∧ (unitPart x d α).coeff 0 = 1 := by
  obtain ⟨f,hf,ha⟩ := hx.factor17
  rw [unitPart, hf, mul_divByMonic_cancel_left f (monic_X_pow d)]
  constructor
  · rw [mul_mul_mul_comm, ← map_mul, mul_inv_cancel₀ hx.2.2, map_one, one_mul]
  · rw [coeff_C_mul, ha, inv_mul_cancel₀ hx.2.2]

/-- Agreement of equally scaled polynomials is exactly agreement of the
units at the relative cutoff. No term at the cutoff is inspected. -/
theorem strip_iff (hs : s ≠ 0) :
    Van (C s * X^d * v - C s * X^d * u) (d+h) ↔ Van (v-u) h := by
  rw [← mul_sub, Van, trailingDegree_mul, trailingDegree_C_mul_X_pow _ hs,
    ENat.coe_add, ENat.add_le_add_iff_left (ENat.coe_ne_top _)]
  rfl

def excess (u v : 𝒫) (a b : ℕ) : ℕ∞ := (v^b-u^a).trailingDegree

theorem order_normalized (hx : First x d α) (hy : First y e β)
    (ht : b*e = a*d) (hs : s * α^a = β^b) :
    (residual x y a b s).trailingDegree =
      ↑(a*d) + excess (unitPart x d α) (unitPart y e β) a b := by
  have he : residual x y a b s = C (β^b) * X^(a*d) *
      (unitPart y e β ^ b - unitPart x d α ^ a) := by
    unfold residual
    conv_lhs =>
      rw [(normalize hx).1, (normalize hy).1, mul_pow, mul_pow, mul_pow, mul_pow,
        ← map_pow, ← map_pow, ← pow_mul, ← pow_mul, Nat.mul_comm e b, ht,
        Nat.mul_comm d a]
    rw [← hs, map_mul]
    ring
  rw [he, trailingDegree_mul, trailingDegree_C_mul_X_pow _ (pow_ne_zero _ hy.2.2)]
  rfl

theorem window_iff (hx : First x d α) (hy : First y e β)
    (ht : b*e = a*d) (hs : s * α^a = β^b) :
    Van (residual x y a b s) (a*d+h) ↔
      ∀ i < h, (unitPart y e β ^ b).coeff i = (unitPart x d α ^ a).coeff i := by
  rw [Van, order_normalized hx hy ht hs, ENat.coe_add,
    ENat.add_le_add_iff_left (ENat.coe_ne_top _)]
  exact ⟨fun hv => Van.eq hv, Van.of_eq⟩

theorem exact_iff (hx : First x d α) (hy : First y e β)
    (ht : b*e = a*d) (hs : s * α^a = β^b) :
    HasOrder (residual x y a b s) (a*d+j) ↔
      (∀ i < j, (unitPart y e β ^ b).coeff i = (unitPart x d α ^ a).coeff i) ∧
        (unitPart y e β ^ b).coeff j ≠ (unitPart x d α ^ a).coeff j := by
  rw [HasOrder, order_normalized hx hy ht hs, ENat.coe_add,
    (ENat.add_right_injective_of_ne_top (ENat.coe_ne_top _)).eq_iff, excess]
  simp only [show ∀ f : 𝒫, f.trailingDegree = ↑j ↔ HasOrder f j from fun _ => Iff.rfl,
    hasOrder_iff, coeff_sub, sub_eq_zero, ne_eq]

end WittCarryAtlas.Binomial
