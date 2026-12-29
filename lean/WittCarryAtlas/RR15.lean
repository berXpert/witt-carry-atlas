import Std

/-! RR15. Affine triples and common grid slopes over the ternary field. -/
namespace WittCarryAtlas.RR15

abbrev T := Fin 3
abbrev Point (ι : Type) := ι → T

variable {ι : Type}

/-- Separate two triple sums using any cell label on which they differ.
The nonzero factors absorb the grid selector and the A weight. -/
theorem separate (r s a b : T) (hr : r ≠ 0) (hs : s ≠ 0) (hab : a ≠ b)
    (v w : Point ι) (h : ∀ i, r*v i + s*w i = 0)
    (tag : ∀ i, a*(r*v i) + b*(s*w i) = 0) :
    (∀ i, v i = 0) ∧ (∀ i, w i = 0) := by
  have scalar : ∀ a b x y : T, a ≠ b → x+y = 0 → a*x+b*y = 0 → x = 0 ∧ y = 0 :=
    by decide +kernel
  have cancel : ∀ a x : T, a ≠ 0 → a*x = 0 → x = 0 := by decide
  have both := fun i => scalar _ _ _ _ hab (h i) (tag i)
  exact ⟨fun i => cancel _ _ hr (both i).1, fun i => cancel _ _ hs (both i).2⟩

/-- A triple, indexed by its u coordinate, with zero vector sum is an
affine line. Its direction is normalized to have u component one. -/
theorem triple_line (p : T → Point ι) (u : ι)
    (index : ∀ t, p t u = t)
    (mass : ∀ i, p 0 i + p 1 i + p 2 i = 0) :
    ∃ v : Point ι, v u = 1 ∧ ∀ t i, p t i = p 0 i + t * v i := by
  refine ⟨fun i => p 1 i - p 0 i, ?_, ?_⟩
  · change p 1 u - p 0 u = 1
    rw [index, index]
    decide
  · have scalar : ∀ a b c : T, a + b + c = 0 →
        a = a + 0 * (b-a) ∧ b = a + 1 * (b-a) ∧ c = a + 2 * (b-a) := by decide
    intro t i
    obtain ⟨ha,hb,hc⟩ := scalar _ _ _ (mass i)
    have cases3 : ∀ z : T, z = 0 ∨ z = 1 ∨ z = 2 := by decide
    rcases cases3 t with rfl | rfl | rfl
    · exact ha
    · exact hb
    · exact hc

/-- The three cell moments in one half have B,C components
(0,j), (b,k), (-b,-j-k). Their only vector relation is constant. -/
theorem half_slopes (j b k : T) (hj : j ≠ 0) (hb : b ≠ 0)
    (v₀ v₁ v₂ : Point ι)
    (hB : ∀ i, b * v₁ i + (-b) * v₂ i = 0)
    (hC : ∀ i, j * v₀ i + k * v₁ i + (-j-k) * v₂ i = 0) :
    v₀ = v₁ ∧ v₁ = v₂ := by
  have split : ∀ b y z : T, b ≠ 0 → b*y + (-b)*z = 0 → y = z := by decide
  have join : ∀ j k x y : T, j ≠ 0 → j*x + k*y + (-j-k)*y = 0 → x = y := by
    decide +kernel
  have eq : v₁ = v₂ := funext fun i => split _ _ _ hb (hB i)
  subst v₂
  exact ⟨funext fun i => join _ _ _ _ hj (hC i), rfl⟩

/-- The B component of the q-weighted first moment equals one in each
half. Its signed difference against the two common slopes is zero. -/
theorem across_halves (v w : Point ι)
    (signed : ∀ i, (-1 : T) * v i + 1 * w i = 0) : v = w := by
  have cancel : ∀ a b : T, (-1 : T)*a + 1*b = 0 → a = b := by decide
  exact funext fun i => cancel _ _ (signed i)

/-- Two equal grid contributions cancel a residual contribution exactly
when that contribution equals the common grid direction. -/
theorem fixed_direction (v d : Point ι)
    (balance : ∀ i, v i + v i + d i = 0) : v = d := by
  have cancel : ∀ a b : T, a + a + b = 0 → a = b := by decide
  exact funext fun i => cancel _ _ (balance i)

end WittCarryAtlas.RR15
