import Std

/-! RR16. Recovering constant transverse coordinates from residual moments. -/
namespace WittCarryAtlas.RR16

abbrev T := Fin 3
abbrev Point (ι : Type) := ι → T

variable {ι : Type}

/-- A zero-mass pair with one nonzero weight forces equal transverse values. -/
theorem pair_constant (a b : T) (ha : a ≠ 0) (mass : a+b = 0)
    (p q : Point ι) (moment : ∀ i, a*p i + b*q i = 0) :
    p = q := by
  have scalar : ∀ a b x y : T, a ≠ 0 → a+b = 0 → a*x+b*y = 0 → x = y :=
    by decide
  exact funext fun i => scalar _ _ _ _ ha mass (moment i)

/-- The three sites have u coordinates 0, 1, 2 respectively. A has the
same nonzero weight on each. Another component has weights b, c, e of
zero mass and nonzero u moment. The common kernel consists of constants. -/
theorem triple_constant (a b c e : T) (ha : a ≠ 0)
    (mass : b+c+e = 0) (first : c+2*e ≠ 0)
    (p q r : Point ι)
    (uniform : ∀ i, a*p i + a*q i + a*r i = 0)
    (moment : ∀ i, b*p i + c*q i + e*r i = 0) :
    p = q ∧ q = r := by
  have cancel : ∀ a x y z : T, a ≠ 0 → a*x+a*y+a*z = 0 → x+y+z = 0 :=
    by decide
  have scalar : ∀ b c e x y z : T, b+c+e = 0 → c+2*e ≠ 0 →
      x+y+z = 0 → b*x+c*y+e*z = 0 → x = y ∧ y = z := by decide +kernel
  have both := fun i => scalar b c e (p i) (q i) (r i) mass first
    (cancel _ _ _ _ ha (uniform i)) (moment i)
  exact ⟨funext fun i => (both i).1, funext fun i => (both i).2⟩

/-- Subtracting the prescribed direction times u removes motion along
a line. Equal transverse values recover the normalized difference. -/
def transverse (p d : Point ι) (u : ι) : Point ι := fun i => p i - p u * d i

theorem aligned (p q d : Point ι) (u : ι)
    (h : transverse p d u = transverse q d u) :
    ∀ i, p i - q i = (p u - q u) * d i := by
  have scalar : ∀ x y s t k : T, x-s*k = y-t*k → x-y = (s-t)*k :=
    by decide +kernel
  intro i
  exact scalar _ _ _ _ _ (congrFun h i)


/-- Selector on the sector of opposite signs, with q = -x*w². -/
theorem opposite_selector : ∀ x w h b q : T, x ≠ 0 → h ≠ 0 → q = -x*w^2 →
    2*((1+h*x)*(1-b^2) + 2*b*(w+h*x*w) - w^2 + h*q) =
      (if x = h ∧ w = b then 1 else 0) := by decide +kernel

/-- Selector on the sector of equal signs. On the target half h the
occupied w values belong to the two-element set {b,c}. -/
theorem equal_selector : ∀ x w h b c : T, x ≠ 0 → h ≠ 0 → b ≠ c →
    (x = h → w = b ∨ w = c) →
    2*(b-c)*((w+h*x*w) - c*(1+h*x)) =
      (if x = h ∧ w = b then 1 else 0) := by decide +kernel

end WittCarryAtlas.RR16
