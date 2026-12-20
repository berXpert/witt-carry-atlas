import Mathlib.RingTheory.WittVector.Domain
import Mathlib.RingTheory.WittVector.InitTail
import Mathlib.RingTheory.WittVector.Teichmuller

/-! # Locality of the response to a Teichmüller perturbation -/

noncomputable section

open WittVector

namespace WittCarryAtlas.Witt

variable {p : ℕ} [Fact p.Prime] {R : Type*} [CommRing R]

/-- The change of a single coordinate. Subtraction takes place in the coefficient ring. -/
def response (x : WittVector p R) (t : R) (n : ℕ) : R :=
  (x + teichmuller p t).coeff n - x.coeff n

/-- Change coefficients after computing a response, for example by reduction modulo `p`. -/
theorem map_response {S : Type*} [CommRing S] (f : R →+* S)
    (x : WittVector p R) (t : R) (n : ℕ) :
    f (response x t n) = response (WittVector.map f x) (f t) n := by
  rw [response, response, map_sub, ← WittVector.map_coeff, map_add, map_teichmuller,
    WittVector.map_coeff f x]

omit [Fact p.Prime] in
private theorem tail_zero_below (x : WittVector p R) (n : ℕ) :
    ∀ i < n, (tail n x).coeff i = 0 := by
  intro i hi
  simp [tail, select, not_le.mpr hi]

/-- The prefix and the shifted vector have disjoint supports. -/
private theorem coeff_init_add_shift (x y : WittVector p R) (n k : ℕ) :
    (init n x + verschiebung^[n] y).coeff (n + k) = y.coeff k := by
  rw [coeff_add_of_disjoint]
  · rw [show (init n x).coeff (n + k) = 0 by simp [init, select], zero_add, Nat.add_comm]
    exact iterate_verschiebung_coeff y n k
  · intro i
    by_cases hi : i < n
    · exact Or.inr (iterate_verschiebung_coeff_eq_zero y hi)
    · left
      simp [init, select, hi]

/-- A shifted addend acts on the suffix starting at its shift index. -/
theorem coeff_add_verschiebung_iterate (x y : WittVector p R) (n k : ℕ) :
    (x + verschiebung^[n] y).coeff (n + k) = (x.shift n + y).coeff k := by
  have hs : (tail n x).shift n = x.shift n := by
    ext i
    simp [shift_coeff, tail, select]
  calc
    (x + verschiebung^[n] y).coeff (n + k) =
        (init n x + verschiebung^[n] ((tail n x).shift n + y)).coeff (n + k) := by
      rw [iterate_map_add, ← eq_iterate_verschiebung (tail_zero_below x n),
        ← add_assoc, init_add_tail]
    _ = _ := by rw [coeff_init_add_shift, hs]

/-- An addend with zero coordinates below `n` creates no carry into `n`. -/
theorem coeff_add_of_zero_below (x y : WittVector p R) {n : ℕ}
    (hy : ∀ i < n, y.coeff i = 0) :
    (x + y).coeff n = x.coeff n + y.coeff n := by
  have h := coeff_add_verschiebung_iterate x (y.shift n) n 0
  rwa [← eq_iterate_verschiebung hy, add_coeff_zero, shift_coeff, shift_coeff, Nat.add_zero] at h

private theorem response_init (x : WittVector p R) (t : R) (n : ℕ) :
    response x t n = (init n x + teichmuller p t).coeff n := by
  have h := coeff_add_of_zero_below (init n x + teichmuller p t) (tail n x) (tail_zero_below x n)
  rw [add_right_comm, init_add_tail] at h
  unfold response
  rw [h]
  simp [tail, select]

/-- Only the strict prefix matters. The input at `n` itself cancels as well. -/
theorem response_congr {x y : WittVector p R} (t : R) {n : ℕ}
    (h : ∀ i < n, x.coeff i = y.coeff i) :
    response x t n = response y t n := by
  have hi : init n x = init n y := by
    ext i
    by_cases hi : i < n
    · simp [init, select, hi, h i hi]
    · simp [init, select, hi]
  rw [response_init, response_init y, hi]

/-- Input coordinates above `n` do not affect even the unsubtracted sum at `n`. -/
theorem add_teichmuller_coeff_congr {x y : WittVector p R} (t : R) {n : ℕ}
    (h : ∀ i ≤ n, x.coeff i = y.coeff i) :
    (x + teichmuller p t).coeff n = (y + teichmuller p t).coeff n := by
  have he := response_congr (x := x) (y := y) t (n := n) fun i hi => h i hi.le
  unfold response at he
  rwa [h n le_rfl, sub_left_inj] at he

end WittCarryAtlas.Witt
