import Blocks

namespace Chapter15.Increments

theorem a_mod {h : Nat} (hh : 1 ≤ h) : a h % 3 = 1 := by
  match h with
  | 0 => omega
  | 1 | 2 | 3 | 4 => decide
  | n+5 =>
    have ih := a_mod (h := n+4) (by omega)
    rw [a, Nat.pow_succ 3 (n+3)]
    split <;> simp [Nat.add_mod, Nat.mul_mod, ih]

theorem B_mod {h : Nat} (hh : 1 ≤ h) : B h % 3 = 0 := by
  cases h with
  | zero => omega
  | succ n => simp [B, Nat.pow_succ, Nat.mul_mod]

theorem E_mod {h : Nat} (hh : 1 ≤ h) : E h % 3 = 0 := by
  unfold E
  split
  · simp [Nat.mul_mod, B_mod hh]
  · split <;> simp [Nat.add_mod]

theorem extra_mod {h : Nat} (hh : 1 ≤ h) (n : Nat) : extra h n % 3 = 0 := by
  unfold extra
  split <;> simp [Nat.add_mod, Nat.mul_mod, B_mod hh]

theorem u_mod {h : Nat} (hh : 1 ≤ h) (n : Nat) : u h n % 3 = 1 := by
  induction n with
  | zero => simp [u, Nat.add_mod, Nat.mul_mod, B_mod hh, E_mod hh, a_mod hh]
  | succ n ih => rw [u]; simp [Nat.add_mod, Nat.mul_mod, ih, extra_mod hh]

theorem base_mod {h : Nat} (hh : 1 ≤ h) (i f : Nat) : base h i f % 3 = 1 := by
  simp [base, Nat.add_mod, Nat.mul_mod, u_mod hh]

theorem p_mod {h v : Nat} (hh : 1 ≤ h) (hv : 1 ≤ v) : p h v % 3 = 1 := by
  match v with
  | 0 => omega
  | 1 | 2 | 3 => simp [p, Nat.add_mod, Nat.mul_mod, B_mod hh, a_mod hh]
  | n+4 =>
    have hs : n = 3*(n/3) ∨ n = 3*(n/3)+1 ∨ n = 3*(n/3)+2 := by omega
    rcases hs with e|e|e
    · rw [e, terminal4, base_mod hh]
    · rw [e, terminal5, base_mod hh]
    · rw [e, terminal6]
      simp [Nat.add_mod, Nat.mul_mod, B_mod hh, base_mod hh]

end Chapter15.Increments
