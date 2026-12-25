import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Arithmetic consequences of a two-digit return law. The Witt
transition itself is a research proof, not a hypothesis-free Lean result. -/
namespace WittCarryAtlas.Transfer

structure Path where
  depth : ℕ → ℕ
  delayed : ℕ → ℕ
  double : ∀ n, depth (n+1) = 2 * depth n
  transport : ∀ n, delayed (n+1) = delayed n + 4 * depth n

theorem Path.depth_formula (p : Path) (n : ℕ) :
    p.depth n = 2^n * p.depth 0 := by
  induction n with
  | zero => simp
  | succ n ih => rw [p.double, ih, pow_succ]; ring

theorem Path.offset (p : Path) (n : ℕ) :
    p.delayed n + 4 * p.depth 0 = p.delayed 0 + 4 * p.depth n := by
  induction n with
  | zero => rfl
  | succ n ih => rw [p.double, p.transport]; omega

theorem Path.band (p : Path) (h : 2*p.depth 0 < p.delayed 0)
    (k : p.delayed 0 < 4*p.depth 0) (n : ℕ) :
    2*p.depth n < p.delayed n ∧ p.delayed n < 4*p.depth n := by
  induction n with
  | zero => exact ⟨h,k⟩
  | succ n ih => rw [p.double, p.transport]; omega

theorem conserved (p q : Path) (h : p.depth 0 = q.depth 0) (n : ℕ) :
    (q.delayed n : ℤ) - p.delayed n = (q.delayed 0 : ℤ) - p.delayed 0 := by
  have hd : p.depth n = q.depth n := by rw [p.depth_formula, q.depth_formula, h]
  have := p.offset n
  have hq := q.offset n
  omega

end WittCarryAtlas.Transfer

namespace WittCarryAtlas.Transfer

/-- true keeps the previous offset, false resets it to twice the depth. -/
def finalOffset (d r : ℕ) : List Bool → ℕ
  | [] => r
  | keep :: rest => finalOffset (2*d) (if keep then r else 2*d) rest

theorem reset_law (l : List Bool) (d r s : ℕ) :
    (finalOffset d r l : ℤ) - finalOffset d s l =
      if false ∈ l then 0 else (r : ℤ) - s := by
  induction l generalizing d r s with
  | nil => simp [finalOffset]
  | cons b l ih =>
    cases b with
    | false => simp [finalOffset]
    | true => simpa [finalOffset] using ih (2*d) r s

theorem unique_survivor (l : List Bool) (d r s : ℕ) (hne : r ≠ s) :
    finalOffset d r l ≠ finalOffset d s l ↔ l = List.replicate l.length true := by
  have h := reset_law l d r s
  have hx : finalOffset d r l ≠ finalOffset d s l ↔ false ∉ l := by
    by_cases hm : false ∈ l
    · rw [if_pos hm] at h
      simp only [not_not, hm, not_true_eq_false, iff_false, ne_eq]; omega
    · rw [if_neg hm] at h
      simp only [hm, not_false_eq_true, iff_true]; omega
  rw [hx]
  clear h hx
  induction l with
  | nil => simp
  | cons b l ih => cases b <;> simp [List.replicate_succ, ih]

end WittCarryAtlas.Transfer
