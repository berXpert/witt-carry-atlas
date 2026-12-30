import Triple

namespace Chapter15.Joint
open Chapter15.Increments

variable {h : Nat}

theorem three_mod {n : Nat} (hn : 1 ≤ n) : 3^n % 6 = 3 := by
  induction n with
  | zero => omega
  | succ n ih =>
    by_cases he : n = 0
    · subst n; decide
    · have := ih (by omega)
      rw [Nat.pow_succ]
      omega

theorem scale_mod (hh : 1 ≤ h) : B h % 6 = 0 := by
  unfold B
  have := three_mod hh
  omega

theorem bonus_mod (h : Nat) : bonus h % 6 = 0 := by
  unfold bonus
  split
  · have := three_mod (n := h) (by omega)
    have := three_mod (n := (h+1)/3) (by omega)
    omega
  · decide

theorem restart_mod (hh : 1 ≤ h) : E h % 6 = 0 := by
  have := scale_mod hh
  have := three_mod hh
  have := three_mod (n := (h+2)/3) (by omega)
  unfold E
  split
  · omega
  · split <;> omega

theorem prefix_mod {h : Nat} (hh : 1 ≤ h) : a h % 6 = 4 := by
  match h with
  | 0 => omega
  | 1 | 2 | 3 | 4 => decide
  | n+5 =>
    have := prefix_mod (h := n+4) (by omega)
    have := bonus_mod (n+4)
    change (a (n+4) + 6*3^(n+4) + bonus (n+4))%6 = 4
    omega

theorem q_mod (hh : 1 ≤ h) : q h % 6 = 4 := by
  have := prefix_bounds hh
  have := prefix_mod hh
  have := scale_mod hh
  have := bonus_mod h
  unfold q
  omega

theorem first_mod (hh : 1 ≤ h) : first h % 6 = 4 := by
  have := q_mod hh
  have := prefix_mod hh
  have := scale_mod hh
  unfold first
  repeat' first | omega | split

theorem second_mod (hh : 1 ≤ h) : second h % 6 = 4 := by
  have := prefix_mod hh
  have := scale_mod hh
  unfold second
  split <;> omega

theorem third_mod (hh : 1 ≤ h) : third h % 6 = 4 := by
  have := restart_bound h
  have := restart_mod hh
  have := q_mod hh
  have := scale_mod hh
  unfold third
  split <;> omega

def Residues (s : State) := s.r%6 = 0 ∧ s.p%6 = 4 ∧ s.delta%6 = 0 ∧ s.t%6 = 4

theorem triple_mod (hh : 1 ≤ h) (i : Nat) : Residues (triple h i) := by
  induction i with
  | zero =>
    have := restart_bound h
    have := scale_mod hh
    have := restart_mod hh
    have := prefix_mod hh
    have := third_mod hh
    simp only [Residues, triple, start]
    omega
  | succ i ih =>
    have := invariant hh i
    unfold Valid at this
    unfold Residues at ih
    simp only [Residues, triple, advance]
    omega

theorem offset_mod {v : Nat} (hh : 1 ≤ h) (hv : 1 ≤ v) : offset h v % 6 = 4 := by
  match v with
  | 0 => omega
  | 1 => exact first_mod hh
  | 2 => exact second_mod hh
  | 3 => exact third_mod hh
  | n+4 =>
    have hs := invariant hh (n/3)
    have ht := triple_mod hh (n/3)
    unfold Valid at hs
    unfold Residues at ht
    rw [offset]
    split <;> omega

def degree (h v : Nat) := (offset h v + 2)/6

theorem exact_degree {v : Nat} (hh : 1 ≤ h) (hv : 1 ≤ v) :
    6 * degree h v = offset h v + 2 := by
  have := offset_mod hh hv
  unfold degree
  omega

end Chapter15.Joint
