import WittCarryAtlas.Ternary.OpposedPrecision

/-! # Signed residuals at the origin -/
noncomputable section
open Polynomial

namespace WittCarryAtlas.Binomial
open Ternary
local notation "𝔽" => ZMod 3
local notation "𝒫" => Polynomial (ZMod 3)
variable {x y u v : 𝒫} {α β s : 𝔽} {a b d e h j : ℕ}

/-- The parameter order is first response, second response, then their exponents. -/
def residual (x y : 𝒫) (a b : ℕ) (s : 𝔽) := y^b - C s * x^a

theorem order_off (hx : First x d α) (hy : First y e β) (hs : s ≠ 0)
    (hne : b*e ≠ a*d) : HasOrder (residual x y a b s) (min (b*e) (a*d)) :=
  (hy.pow b).order.sub_of_ne ((hx.pow a).scale hs).order hne

/-- A matching sign may give the zero polynomial. -/
theorem rise_iff (hx : First x d α) (hy : First y e β) (hs : s ≠ 0)
    (ht : b*e = a*d) :
    (↑(a*d) : ℕ∞) < (residual x y a b s).trailingDegree ↔ s * α^a = β^b := by
  have hv := hy.pow b
  rw [ht] at hv
  have hu := (hx.pow a).scale hs
  rw [residual, hv.order.lt_sub_iff hu.order, hv.2.1, hu.2.1, eq_comm]

theorem order_mismatch (hx : First x d α) (hy : First y e β) (hs : s ≠ 0)
    (ht : b*e = a*d) (hne : s * α^a ≠ β^b) : HasOrder (residual x y a b s) (a*d) := by
  have hv := hy.pow b
  rw [ht] at hv
  have hu := (hx.pow a).scale hs
  exact hv.order.sub_of_coeff_ne hu.order (by rw [hv.2.1, hu.2.1]; exact Ne.symm hne)

end WittCarryAtlas.Binomial
