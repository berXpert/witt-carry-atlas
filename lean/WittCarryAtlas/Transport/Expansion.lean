import WittCarryAtlas.Ternary.UnitResponse
import WittCarryAtlas.Algebra.OrderBounds

/-! Exact expansion and order arithmetic for a zero-sign return. -/
noncomputable section
open Polynomial
namespace WittCarryAtlas.Transport

abbrev P := (ZMod 3)[X]
def Van (r : ℕ) (f : P) := (r : ℕ∞) ≤ f.trailingDegree
variable {r s : ℕ} {f g : P}

theorem Van.lower (hf : Van r f) (h : s ≤ r) : Van s f :=
  (ENat.coe_le_coe.mpr h).trans hf

theorem Van.add (hf : Van r f) (hg : Van r g) : Van r (f+g) := order_add_ge hf hg
theorem Van.sub (hf : Van r f) (hg : Van r g) : Van r (f-g) := order_sub_ge hf hg
theorem Van.mul (hf : Van r f) (hg : Van s g) : Van (r+s) (f*g) := order_mul_ge hf hg
theorem Van.pow (hf : Van r f) (k : ℕ) : Van (k*r) (f^k) := order_pow_ge hf k
theorem Van.scale (hf : Van r f) (c : P) : Van r (c*f) := by
  have h : Van 0 c := by simp [Van]
  simpa only [zero_add] using h.mul hf

theorem exact_add (hf : HasOrder f r) (hg : Van (r+1) g) : HasOrder (f+g) r := by
  have hz := le_order_iff.mp hg
  refine hasOrder_iff.mpr ⟨fun i hi => ?_, ?_⟩
  · rw [coeff_add, (hasOrder_iff.mp hf).1 i hi, hz i (by omega), zero_add]
  · rw [coeff_add, hz r (by omega), add_zero]
    exact hf.coeff_ne_zero

theorem Van.powdiff (hf : Van r f) (hg : Van r g) (hd : Van s (f-g)) (j : ℕ) :
    Van (s+j*r) (f^(j+1)-g^(j+1)) := by
  induction j with
  | zero => simpa using hd
  | succ j ih =>
    rw [show f^(j+1+1)-g^(j+1+1) = f*(f^(j+1)-g^(j+1)) + (f-g)*g^(j+1) by ring]
    exact ((hf.mul ih).lower (by rw [Nat.succ_mul]; omega)).add (hd.mul (hg.pow _))

def repeatExpr (x y z c : P) : P :=
  z - x^2*(y-x^3) - c*y^2 - x^7 - c*x^8 + c*x^2*y^2 - x^4*y

/-- Split the exact repeat expression with the three-term head retained. -/
theorem expand (a b x y z c : P) (hc : c^2 = 1) (hx : x = a+b) :
    let e := b+c*a^2
    let j := y-a^3
    let l := j+a^2*b
    let s := y-a^3+a*b*x+a^5
    repeatExpr x y z c = a^4*e + e^3 +
      ((z-b^3) - c*(a^5*e) + a*b^4 + x^2*b^3 - x^2*s -
       x^2*(x^5-a^5) + c*(a^3*l) - c*j^2 - c*x^8 +
       c*(x^2*y^2) - (x^4-a^4)*a^3 - x^4*j) := by
  dsimp only [repeatExpr]
  have h3 : (3 : P) = 0 := by exact_mod_cast (CharP.cast_eq_zero P 3)
  have hX : x^3 = a^3+b^3 := by rw [hx, add_pow_char]
  rw [hX, add_pow_char b, mul_pow, show c^3 = c by rw [pow_succ, hc, one_mul]]
  have hX' : a*b*x^3 = a^4*b+a*b^4 := by rw [hX]; ring
  linear_combination hX' + a^7 * hc - c*a^3*y * h3

end WittCarryAtlas.Transport
