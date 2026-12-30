import Increment

namespace Chapter15.Joint
open Chapter15.Increments

def bonus (h : Nat) : Nat :=
  if h%3 = 2 then 3^h + 3 * 3^((h+1)/3) else 0

def q (h : Nat) := 2*B h - a h + 2 + bonus h

def first (h : Nat) :=
  if h = 1 then 34 else if h = 2 then 100 else if h = 3 then 214
  else if h%3 = 1 then a h + 3*B h else 4*B h + q h

def second (h : Nat) := if h = 2 then 28 else a h + B h
def third (h : Nat) := if h = 3 then 214 else 4*B h + q h - E h

theorem scale (h : Nat) : B (h+1) = 3*B h := by
  unfold B
  rw [Nat.pow_succ]
  omega

theorem scale_mono {h g : Nat} (hg : h ≤ g) : B h ≤ B g :=
  Nat.mul_le_mul_left _ (Nat.pow_le_pow_right (by decide) hg)

variable {h : Nat}

theorem scale_low (hh : 1 ≤ h) : 6 ≤ B h := scale_mono hh

theorem pow_triple {i : Nat} (hi : i+1 ≤ h) : 3*3^i ≤ 3^h := by
  rw [Nat.mul_comm, ← Nat.pow_succ]
  exact Nat.pow_le_pow_right (by decide) hi

theorem bonus_bound (h : Nat) : bonus h ≤ B h := by
  unfold bonus B
  split
  · have := pow_triple (h := h) (i := (h+1)/3) (by omega)
    omega
  · omega

theorem restart_bound (h : Nat) : E h ≤ 4*B h := by
  unfold E
  split
  · omega
  · split
    · have := pow_triple (h := h) (i := (h+2)/3) (by omega)
      unfold B
      omega
    · omega

theorem prefix_bounds {h : Nat} (hh : 1 ≤ h) : 3*B h < 2*a h ∧ a h < 2*B h := by
  match h with
  | 0 => omega
  | 1 | 2 | 3 | 4 => decide
  | n+5 =>
    have ih := prefix_bounds (h := n+4) (by omega)
    have hb := bonus_bound (n+4)
    have hs : B (n+5) = 3*B (n+4) := scale _
    have he : 6*3^(n+4) = 3*B (n+4) := by unfold B; omega
    change 3*B (n+5) < 2*(a (n+4) + 6*3^(n+4) + bonus (n+4)) ∧
        a (n+4) + 6*3^(n+4) + bonus (n+4) < 2*B (n+5)
    omega

theorem q_bound (hh : 1 ≤ h) : 0 < q h ∧ q h < 2*B h := by
  have := scale_low hh
  have := prefix_bounds hh
  have := bonus_bound h
  unfold q
  omega

theorem first_large (hh : 4 ≤ h) : 4*B h < first h := by
  have := prefix_bounds (h := h) (by omega)
  have := q_bound (h := h) (by omega)
  unfold first
  simp only [if_neg (show h ≠ 1 by omega), if_neg (show h ≠ 2 by omega), if_neg (show h ≠ 3 by omega)]
  split <;> omega

theorem first_bound (hh : 1 ≤ h) : 3*B h < first h := by
  by_cases h4 : 4 ≤ h
  · have := first_large h4
    omega
  · have : h = 1 ∨ h = 2 ∨ h = 3 := by omega
    rcases this with rfl|rfl|rfl <;> decide

theorem second_bound (hh : 1 ≤ h) : second h < 3*B h := by
  have := prefix_bounds hh
  unfold second
  split
  · subst h; decide
  · omega

theorem third_bound (hh : 1 ≤ h) : 0 < third h ∧ third h ≤ 6*B h := by
  have := q_bound hh
  have := restart_bound h
  unfold third
  split
  · subst h; decide
  · omega

end Chapter15.Joint
