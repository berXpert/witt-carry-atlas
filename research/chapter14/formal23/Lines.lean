import Tail

namespace Chapter14.Lines
open Chapter14.Tail

-- A direction can be tested in any chart whose pivot is nonzero.
theorem direction {k : Nat} (ker : (Fin k → K) → Prop)
    (scale : ∀ x, ker x → ∀ a : K, ker (fun i => a * x i)) :
    (∀ x, ker x → ∀ i, x i = 0) ↔
    ¬ ∃ x, ker x ∧ ∃ i, x i = 1 := by
  constructor
  · rintro H ⟨x, hx, i, hi⟩
    exact (show (0 : K) ≠ 1 by decide) ((H x hx i).symm.trans hi)
  · intro H x hx i
    apply Classical.byContradiction
    intro hn
    have sq : ∀ t : K, t ≠ 0 → t*t = 1 := by decide
    exact H ⟨_, scale x hx (x i), i, sq _ hn⟩

-- Normalize the first nonzero coordinate to one. A zero first digit
-- recurses, while a pivot in that digit leaves d free ternary digits.
def lines : Nat → Nat
  | 0 => 0
  | d+1 => lines d + 3^d

theorem partition (d : Nat) : 2 * lines d + 1 = 3 ^ d := by
  induction d with
  | zero => rfl
  | succ d ih => rw [lines, Nat.pow_succ]; omega

theorem formula (d : Nat) : lines d = (3^d - 1) / 2 := by
  have := partition d
  omega

theorem success (d : Nat) : lines d = 0 ↔ d = 0 := by
  cases d with
  | zero => simp [lines]
  | succ d =>
    have hp : 0 < 3^d := Nat.pow_pos (by decide)
    rw [lines]
    omega

theorem even_test (k d : Nat) (h : k % 2 = d % 2) (e : k % 2 = 0) :
    lines d < 4 ↔ d = 0 := by
  have hh := scalar k d h
  rw [Z, e, ← formula] at hh
  unfold loss at hh
  split at hh <;> omega

abbrev Row := Nat × Nat
def evenRows (l : List Row) := l.filter fun p => p.1 % 2 == 0
def total (l : List Row) := (l.map fun p => lines p.2).sum

theorem even_bound (l : List Row) (h : ∀ p ∈ l, p.1 % 2 = p.2 % 2) :
    4 * ((evenRows l).filter (fun p => p.2 != 0)).length ≤ total (evenRows l) := by
  have inside : ∀ p ∈ evenRows l, p.1 % 2 = p.2 % 2 :=
    fun p hp => h p (List.mem_filter.mp hp).1
  have eq : (evenRows l).map (fun p => Z p.1 p.2) =
      (evenRows l).map (fun p => lines p.2) := by
    apply List.map_congr_left
    intro p hp
    have e : p.1 % 2 = 0 := by simpa using (List.mem_filter.mp hp).2
    simp [Z, e, formula]
  have H := sample _ inside
  rw [eq] at H
  exact H

theorem hit (l : List Row) (h : ∀ p ∈ l, p.1 % 2 = p.2 % 2)
    (mean : total (evenRows l) < 4 * (evenRows l).length) :
    ∃ p ∈ l, p.1 % 2 = 0 ∧ p.2 = 0 := by
  apply Classical.byContradiction
  intro none
  have all : ((evenRows l).filter (fun p => p.2 != 0)) = evenRows l := by
    apply List.filter_eq_self.mpr
    intro p hp
    obtain ⟨mem,even⟩ := List.mem_filter.mp hp
    have bad : p.2 ≠ 0 := fun hz => none ⟨p,mem,by simpa using even,hz⟩
    simp [bad]
  have bound := even_bound l h
  rw [all] at bound
  exact Nat.not_lt_of_ge bound mean

-- A strict threshold is necessary for the universal implication.
example : total (evenRows [(2,2)]) = 4 := by decide
example : total [(1,1)] = 1 ∧ Z 1 1 = 4 := by decide

#print axioms direction
#print axioms partition
#print axioms formula
#print axioms success
#print axioms even_test
#print axioms even_bound
#print axioms hit
end Chapter14.Lines
