import Convolution

namespace Chapter15.Units
open Chapter15.Cartier

-- In Fin 3 a nonzero head is its own inverse. Remove that quotient
-- trit and divide the remaining numerator by the unchanged denominator.
def ratio (a b : Series) : Nat → K
  | 0 => a 0 * b 0
  | n+1 => ratio (diff (tail a) (sc (a 0 * b 0) (tail b))) b n

theorem ratio_spec {b : Series} (hb : IsUnit b) (a : Series) : mul (ratio a b) b = a := by
  funext n
  induction n generalizing a with
  | zero =>
    exact (show ∀ x y : K, y ≠ 0 → x * y * y = x by decide) _ _ hb
  | succ n ih =>
    have ht : tail (ratio a b) = ratio (diff (tail a) (sc (a 0 * b 0) (tail b))) b := rfl
    rw [mul_step, ht, ih]
    simp only [ratio, diff, sc, tail]
    grind

theorem ratio_unit {a b : Series} (ha : IsUnit a) (hb : IsUnit b) :
    IsUnit (ratio a b) := product_nonzero _ _ ha hb

theorem cancel {u a b : Series} (hu : IsUnit u) (h : mul a u = mul b u) : a = b := by
  have e := congrArg (fun f => mul f (ratio one u)) h
  change mul (mul a u) (ratio one u) = mul (mul b u) (ratio one u) at e
  rw [mul_assoc, mul_assoc, mul_comm u, ratio_spec hu, mul_one, mul_one] at e
  exact e

theorem cancel_agree {n : Nat} {u a b : Series} (hu : IsUnit u)
    (h : Agree n (mul a u) (mul b u)) : Agree n a b := by
  have e := mul_agree h (ratio one u)
  rw [mul_comm (ratio one u), mul_comm (ratio one u), mul_assoc, mul_assoc,
    mul_comm u, ratio_spec hu, mul_one, mul_one] at e
  exact e

theorem ratio_mul {b u : Series} (hb : IsUnit b) (hu : IsUnit u) (a : Series) :
    ratio (mul a u) (mul b u) = ratio a b := by
  have h : IsUnit (mul b u) := product_nonzero _ _ hb hu
  apply cancel h
  rw [ratio_spec h, ← mul_assoc, ratio_spec hb]

-- Truncated division uses only the two prefixes supplied.
theorem ratio_agree {n : Nat} {a b c d : Series}
    (hb : IsUnit b) (hd : IsUnit d) (hac : Agree n a c) (hbd : Agree n b d) :
    Agree n (ratio a b) (ratio c d) := by
  apply cancel_agree hd
  rw [ratio_spec hd]
  have e := mul_agree hbd (ratio a b)
  rw [ratio_spec hb] at e
  intro i hi
  exact (e i hi).symm.trans (hac i hi)

theorem section_criterion {a b c d : Series} (n : Nat) (hb : IsUnit b) (hd : IsUnit d) :
    (∃ u, IsUnit u ∧ Agree n (mul a u) c ∧ Agree n (mul b u) d) ↔
    Agree n (ratio a b) (ratio c d) := by
  constructor
  · rintro ⟨u, hu, hl, hr⟩
    have h : IsUnit (mul b u) := product_nonzero _ _ hb hu
    rw [← ratio_mul hb hu a]
    exact ratio_agree h hd hl hr
  · intro h
    refine ⟨ratio d b, ratio_unit hd hb, ?_, ?_⟩
    · have e := mul_agree h d
      rw [mul_comm d, mul_comm d, ratio_spec hd] at e
      have f : mul a (ratio d b) = mul (ratio a b) d := by
        rw [← ratio_spec hb a, mul_assoc, mul_comm b, ratio_spec hb, ratio_spec hb a]
      rw [f]
      exact e
    · rw [mul_comm, ratio_spec hb]
      exact fun _ _ => rfl

end Chapter15.Units
