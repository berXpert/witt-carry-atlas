import Std

/-!
Standalone certificate for Chapter 13.7. All residues are represented by integers.
Inputs must already be in the same basis and use the declared common scaling.
-/

namespace SignedCancellation

/-- Ordered as the analytic pair (a,b), then regulator pair (x,y). -/
def det (a b x y : Int) : Int := a * y - b * x

/-- The quantity to test when clearing a common power of 3. -/
theorem clear_factor (n k : Nat) (a b x y : Int) :
    3 ^ (n+k) ∣ det a b (3^k*x) (3^k*y) ↔ 3 ^ n ∣ det a b x y := by
  have h : det a b (3^k*x) (3^k*y) = 3^k * det a b x y := by
    unfold det
    grind
  rw [h, Nat.add_comm n k, Int.pow_add]
  exact Int.mul_dvd_mul_iff_left (Int.pow_ne_zero (by decide))

/-- Multiplication by a unit is cancellable with the given inverse witness. -/
theorem cancel_unit {m a v z : Int} (inv : m ∣ v*a-1) (h : m ∣ a*z) : m ∣ z := by
  obtain ⟨w, hw⟩ := inv
  obtain ⟨q, hq⟩ := h
  refine ⟨v*q - w*z, ?_⟩
  grind

def proportional (m a b x y c : Int) : Prop :=
  m ∣ x-c*a ∧ m ∣ y-c*b

/-- If a has inverse v modulo m, zero determinant means R=(v x) A modulo m. -/
theorem det_iff {m a v : Int} (inv : m ∣ v*a-1) (b x y : Int) :
    m ∣ det a b x y ↔ proportional m a b x y (v*x) := by
  constructor
  · intro h
    obtain ⟨k, hk⟩ := inv
    obtain ⟨q, hq⟩ := h
    unfold det at hq
    refine ⟨⟨-k*x, ?_⟩, ⟨v*q-k*y, ?_⟩⟩ <;> grind
  · rintro ⟨⟨l, hl⟩, ⟨k, hk⟩⟩
    refine ⟨a*k-b*l, ?_⟩
    unfold det
    grind

/-- The scalar is unique as a residue. -/
theorem scalar_unique {m a v b x y c d : Int} (inv : m ∣ v*a-1)
    (hc : proportional m a b x y c) (hd : proportional m a b x y d) :
    c % m = d % m := by
  rw [Int.emod_eq_emod_iff_emod_sub_eq_zero, ← Int.dvd_iff_emod_eq_zero]
  apply cancel_unit inv
  obtain ⟨u, hu⟩ := hc.1
  obtain ⟨w, hw⟩ := hd.1
  refine ⟨w-u, ?_⟩
  grind

/-- Arbitrary integral lifts give the same determinant modulo m. -/
theorem lift (m a b x y i j k l : Int) :
    det (a+m*i) (b+m*j) (x+m*k) (y+m*l) % m = det a b x y % m := by
  rw [Int.emod_eq_emod_iff_emod_sub_eq_zero, ← Int.dvd_iff_emod_eq_zero]
  refine ⟨i*y + (a+m*i)*l - j*x - (b+m*j)*k, ?_⟩
  unfold det
  grind

/-- If b and y are multiples of 3, a and x need one fewer trit. -/
theorem one_less_plus (n : Nat) (a b x y i j k l : Int) :
    let t : Int := 3^n
    det (a+t*i) (3*b+3*t*j) (x+t*k) (3*y+3*t*l) % 3^(n+1) =
      det a (3*b) x (3*y) % 3^(n+1) := by
  dsimp only
  rw [Int.emod_eq_emod_iff_emod_sub_eq_zero, ← Int.dvd_iff_emod_eq_zero, Int.pow_succ]
  refine ⟨i*y + (a+3^n*i)*l - j*x - (b+3^n*j)*k, ?_⟩
  unfold det
  grind

/-- Applying the same matrix to each pair scales the determinant by its determinant. -/
theorem change_basis (a b x y i j k l : Int) :
    det (i*a+j*b) (k*a+l*b) (i*x+j*y) (k*x+l*y) = (i*l-j*k)*det a b x y := by
  unfold det
  grind

/-- The 13.3 plus coefficient is invertible at four trits. -/
theorem analytic_unit : (81 : Int) ∣ 50*47-1 := by decide

/-- Nonunits on both sides can conceal failure of proportionality. -/
theorem nonunit_control :
    det 3 0 0 27 % 81 = 0 ∧ ∀ c : Int, ¬ proportional 81 3 0 0 27 c := by
  refine ⟨by decide, ?_⟩
  intro c h
  have bad := h.2
  simp at bad

/-- The supplied signed mixing matrix is invertible at this precision.
This checks the integer transformation, excluding the log(4) denominator. -/
theorem signed_basis (a b x y : Int) :
    (81 ∣ det (2*a+6*b) (2*a+(-2)*b) (2*x+6*y) (2*x+(-2)*y)) ↔
      81 ∣ det a b x y := by
  rw [change_basis]
  constructor
  · exact cancel_unit (v := 5) (by decide)
  · rintro ⟨w, hw⟩
    refine ⟨(2*(-2)-6*2)*w, ?_⟩
    rw [hw]
    grind

/-- Supplied E34 inputs after normalization, in plus/minus order. -/
theorem e34_calculation :
    det 47 69 64 75 = -891 ∧
    det 47 69 64 75 % 81 = 0 ∧
    proportional 81 47 69 64 75 41 ∧
    proportional 81 64 75 47 69 2 := by
  unfold proportional
  decide

/-- The direction is A = c R. The scalar uses all four trits of the inputs. -/
theorem e34_scale (c : Int) (h : proportional 81 64 75 47 69 c) : c % 81 = 2 := by
  have inv : (81 : Int) ∣ 19*64-1 := by decide
  exact scalar_unique inv h e34_calculation.2.2.2

/-- All four inputs may be changed by arbitrary multiples of 81. -/
theorem e34_lifts (i j k l : Int) :
    det (47+81*i) (69+81*j) (64+81*k) (75+81*l) % 81 = 0 := by
  rw [lift]
  exact e34_calculation.2.1

/-- For the determinant alone three trits suffice on the plus coordinates. -/
theorem e34_weighted (i j k l : Int) :
    det (47+27*i) (69+81*j) (64+27*k) (75+81*l) % 81 = 0 := by
  exact (one_less_plus 3 47 23 64 25 i j k l).trans e34_calculation.2.1

/-- Dropping any further trit in the weighted test can change the result. -/
theorem e34_boundary :
    det (47+9) 69 64 75 % 81 ≠ 0 ∧ det 47 (69+27) 64 75 % 81 ≠ 0 ∧
    det 47 69 (64+9) 75 % 81 ≠ 0 ∧ det 47 69 64 (75+27) % 81 ≠ 0 := by
  decide

/-- Bounds for the actual determinant cannot be read from a chosen integer lift. -/
theorem e34_fifth_trit :
    (75+81 : Int) % 81 = 75 ∧ det 47 69 64 75 % 243 ≠ 0 ∧
    det 47 69 64 (75+81) % 243 = 0 := by
  decide

/-- Reversing an isolated sign can be invisible modulo 3. -/
theorem e34_controls :
    det 47 69 64 (-75) % 3 = 0 ∧ det 47 69 64 (-75) % 9 ≠ 0 ∧
    det 47 69 75 64 % 3 ≠ 0 := by
  decide

#print axioms clear_factor
#print axioms cancel_unit
#print axioms det_iff
#print axioms scalar_unique
#print axioms lift
#print axioms one_less_plus
#print axioms change_basis
#print axioms analytic_unit
#print axioms nonunit_control
#print axioms signed_basis
#print axioms e34_calculation
#print axioms e34_scale
#print axioms e34_lifts
#print axioms e34_weighted
#print axioms e34_boundary
#print axioms e34_fifth_trit
#print axioms e34_controls


/-- Separately supplied PARI/GP inputs. This conditional test does not extend
the exact modular-symbol computation beyond its four-trit cutoff. -/
theorem gp10_inputs :
    (3 : Int)^10 = 59049 ∧
    (6608 : Int) % 81 = 47 ∧ (44538 : Int) % 81 = 69 ∧
    (3304 : Int) % 81 = 64 ∧ (22269 : Int) % 81 = 75 ∧
    det 6608 44538 3304 22269 % 59049 = 0 ∧
    proportional 59049 3304 22269 6608 44538 2 := by
  unfold proportional
  decide

theorem gp10_scale (c : Int)
    (h : proportional 59049 3304 22269 6608 44538 c) :
    c % 59049 = 2 := by
  have inv : (59049 : Int) ∣ 53884 * 3304 - 1 := by decide
  exact scalar_unique inv h gp10_inputs.2.2.2.2.2.2

theorem gp10_weighted (i j k l : Int) :
    det (6608+19683*i) (44538+59049*j) (3304+19683*k) (22269+59049*l) % 59049 = 0 := by
  exact (one_less_plus 9 6608 14846 3304 7423 i j k l).trans gp10_inputs.2.2.2.2.2.1

theorem gp10_boundary :
    det 6608 44538 3304 22269 = 0 ∧
    (22269+59049 : Int) % 59049 = 22269 ∧
    det 6608 44538 3304 (22269+59049) % 177147 ≠ 0 := by decide

#print axioms gp10_inputs
#print axioms gp10_scale
#print axioms gp10_weighted
#print axioms gp10_boundary

end SignedCancellation
