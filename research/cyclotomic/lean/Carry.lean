import Std

/-!
Standalone Chapter 13.3 certificate.  A jet holds coefficients 0, 1 and 2.
All operations below are over the integers, including signed lifts of finite residues.
-/

namespace CyclotomicCarry

structure Jet where
  c0 : Int
  c1 : Int
  c2 : Int
  deriving DecidableEq, Repr

def add (a b : Jet) : Jet :=
  ⟨a.c0 + b.c0, a.c1 + b.c1, a.c2 + b.c2⟩

def mul (a b : Jet) : Jet :=
  ⟨a.c0 * b.c0,
   a.c0 * b.c1 + a.c1 * b.c0,
   a.c0 * b.c2 + a.c1 * b.c1 + a.c2 * b.c0⟩

/-- Index k denotes Φ_{3^(k+1)}(1+T). The step substitutes 3T+3T²+T³. -/
def layer : Nat → Jet
  | 0 => ⟨3, 3, 1⟩
  | k+1 =>
    let a := layer k
    ⟨a.c0, 3 * a.c1, 3 * a.c1 + 9 * a.c2⟩

theorem constant (k : Nat) : (layer k).c0 = 3 := by
  induction k with
  | zero => rfl
  | succ k ih => exact ih

/-- Each entry k supplies a later factor Φ_{3^(k+2)}(1+T). -/
def later : List Nat → Jet
  | [] => ⟨1, 0, 0⟩
  | k :: ks => mul (layer (k+1)) (later ks)

theorem later_shape (ks : List Nat) :
    ∃ a b : Int, later ks =
      ⟨3 ^ ks.length, 3 ^ ks.length * a, 3 ^ ks.length * b⟩ := by
  induction ks with
  | nil => exact ⟨0, 0, rfl⟩
  | cons k ks ih =>
    obtain ⟨a, b, ih⟩ := ih
    let x := (layer k).c1
    let y := (layer k).c2
    refine ⟨a+x, b+x*a+x+3*y, ?_⟩
    rw [later, ih, List.length_cons, Int.pow_succ]
    simp only [mul, layer, constant, x, y]
    congr 1 <;> grind

/-- Recovery when the product does not include the first layer. -/
theorem without_first (ks : List Nat) (r u : Jet) :
    (add r (mul (later ks) u)).c2 % (3 ^ ks.length) = r.c2 % (3 ^ ks.length) := by
  obtain ⟨a, b, h⟩ := later_shape ks
  rw [h, Int.emod_eq_emod_iff_emod_sub_eq_zero, ← Int.dvd_iff_emod_eq_zero]
  refine ⟨u.c2 + a*u.c1 + b*u.c0, ?_⟩
  simp only [add, mul]
  grind

/-- Include Φ₃ exactly once. One extra trit of vanishing at zero suffices. -/
theorem with_first (ks : List Nat) (r u : Jet)
    (h : 3 * 3 ^ (ks.length+1) ∣ (add r (mul (mul (layer 0) (later ks)) u)).c0) :
    (add r (mul (mul (layer 0) (later ks)) u)).c2 % (3 ^ (ks.length+1)) =
      (r.c2 - r.c0 / 3) % (3 ^ (ks.length+1)) := by
  obtain ⟨a, b, e⟩ := later_shape ks
  obtain ⟨z, h⟩ := h
  rw [e] at h ⊢
  simp only [layer, add, mul] at h ⊢
  rw [Int.pow_succ] at h ⊢
  have hr : r.c0 / 3 = 3 ^ ks.length * 3 * z - 3 ^ ks.length * u.c0 := by
    have hm : r.c0 = 3 * (3 ^ ks.length * 3 * z - 3 ^ ks.length * u.c0) := by grind
    rw [hm, Int.mul_ediv_cancel_left _ (by decide)]
  rw [hr, Int.emod_eq_emod_iff_emod_sub_eq_zero,
      ← Int.dvd_iff_emod_eq_zero]
  refine ⟨u.c2 + (a+1)*u.c1 + (b+a)*u.c0 + z, ?_⟩
  grind

/-- Changing the lifts of r₀ modulo 3m and r₂ modulo m preserves the readout. -/
theorem lift_invariance (r₀ r₂ m x y : Int) :
    ((r₂ + m*y) - (r₀ + 3*(m*x)) / 3) % m = (r₂ - r₀ / 3) % m := by
  rw [Int.add_mul_ediv_left _ _ (by decide),
      Int.emod_eq_emod_iff_emod_sub_eq_zero, ← Int.dvd_iff_emod_eq_zero]
  refine ⟨y-x, ?_⟩
  grind

/-- A whole family witnessing necessity of the extra trit, even with F₁ = 0.
Here r.c0 is minus the full modulus and f.c2 is exactly one third of it. -/
theorem precision_sharp (ks : List Nat) :
    ∃ u : Jet, add ⟨-(3 ^ (ks.length+1)), 0, 0⟩
        (mul (mul (layer 0) (later ks)) u) = ⟨0, 0, 3 ^ ks.length⟩ := by
  obtain ⟨a, b, e⟩ := later_shape ks
  refine ⟨⟨1, -(a+1), (a+1)*(a+1)-b-a⟩, ?_⟩
  rw [e, Int.pow_succ]
  simp only [layer, add, mul]
  congr 1 <;> grind

/-- Changing an integral lift by DT² preserves its first two zeros and shifts
its quadratic coefficient by exactly D(0). -/
theorem one_more_digit (d : Jet) :
    mul d ⟨0, 0, 1⟩ = ⟨0, 0, d.c0⟩ := by
  simp [mul]

/-- Φ₃(1+T) Φ₂₇(1+T) through T². -/
def oddTwo := mul (layer 0) (later [1])

theorem oddTwo_coeffs : oddTwo = ⟨9, 90, 651⟩ := by decide

/-- Finite certificate for signed integer residues through the second trit. -/
theorem mod_nine (r u : Jet) (f₂ : Int)
    (hc : (add r (mul oddTwo u)).c0 % 27 = 0)
    (hq : f₂ % 9 = (add r (mul oddTwo u)).c2 % 9) :
    f₂ % 9 = (r.c2 - r.c0 / 3) % 9 := by
  rw [hq]
  exact with_first [1] r u (Int.dvd_iff_emod_eq_zero.mpr hc)

/-- External E₃₄ representative. The equality to modular-symbol data and the
existence of an integral lift with this constant congruence remain hypotheses. -/
def e34 : Jet := ⟨-18, -126, -634⟩

theorem e34_readout (u : Jet)
    (hc : (add e34 (mul oddTwo u)).c0 % 27 = 0) :
    (add e34 (mul oddTwo u)).c2 % 9 = 2 ∧ e34.c2 % 9 = 5 := by
  constructor
  · exact (mod_nine e34 u _ hc rfl).trans (by decide)
  · decide

/-- Nonvacuity of the local assumptions only. No identification of this U
with a quotient of an analytic series is required. -/
theorem e34_witness :
    add e34 (mul oddTwo ⟨2, -6, 0⟩) = ⟨0, 0, 128⟩ := by decide

/-- Φ₉(1+T) Φ₈₁(1+T) needs no carry at quadratic degree. -/
theorem even_two (r u : Jet) :
    (add r (mul (later [0, 2]) u)).c2 % 9 = r.c2 % 9 :=
  without_first [0, 2] r u

/-- Compare with the all-zero input. The representatives agree modulo 9 even
through degree 2, both outputs vanish through degree 1, but the answers differ. -/
theorem missing_trit :
    let r : Jet := ⟨-9, 0, 0⟩
    let f := add r (mul oddTwo ⟨1, -10, 0⟩)
    r.c0 % 9 = 0 ∧ r.c1 = 0 ∧ r.c2 = 0 ∧
    f.c0 = 0 ∧ f.c1 = 0 ∧ f.c2 % 9 = 3 := by decide

#print axioms without_first
#print axioms with_first
#print axioms lift_invariance
#print axioms precision_sharp
#print axioms one_more_digit
#print axioms oddTwo_coeffs
#print axioms mod_nine
#print axioms e34_readout
#print axioms e34_witness
#print axioms even_two
#print axioms missing_trit

end CyclotomicCarry
