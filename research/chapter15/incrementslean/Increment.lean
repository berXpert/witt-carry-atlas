import Recovery

namespace Chapter15.Increments

open Chapter15.Ranges

def a : Nat → Nat
  | 0 => 0
  | 1 => 10
  | 2 => 28
  | 3 => 106
  | 4 => 262
  | n+5 =>
    a (n+4) + 6 * 3^(n+4) +
      (if (n+4)%3 = 2 then 3^(n+4) + 3 * 3^((n+4+1)/3) else 0)

def B (h : Nat) : Nat := 2 * 3^h

-- 3B/2 is written 3 * 3^h on the second branch.
def E (h : Nat) : Nat :=
  if h = 1 then 4 * B h
  else if h%3 = 1 then 3 * 3^h + 3 * 3^((h+2)/3)
  else 0

-- Index t corresponds to step j = t+3. This is the extra on internal steps.
def extra (h t : Nat) : Nat :=
  if t%3 = 1 then B h * 3^(t+3) + 3 * (3*B h + E h) * 3^(t/3)
  else 0

-- Internal P at index n+3.
def u (h : Nat) : Nat → Nat
  | 0 => a h + 85*B h + E h
  | n+1 => u h n + 6*B h * 3^(n+3) + extra h n

-- At v=n+4 the terminal step suppresses its internal extra.
-- For n = 2 mod 3 it also replaces the preceding extra by 2r/3.
def p (h : Nat) : Nat → Nat
  | 0 => 0
  | 1 => a h + 7*B h
  | 2 => a h + 25*B h
  | 3 => a h + 85*B h
  | n+4 =>
    let base := u h n + 6*B h * 3^(n+3)
    if n%3 = 2 then base + 2*B h * 3^(n+2) - extra h (n-1)
    else base

theorem powSum (m n : Nat) : (3:Rat)^(m+n) = 3^m * 3^n :=
  Lean.Grind.Semiring.pow_add _ _ _

theorem reciprocal {l h : Nat} (hl : l+1 ≤ h) :
    1/(3:Rat)^(h-(l+1)) * 3^h = 3 * 3^l := by
  have h3 : 0 < (3:Rat)^(h-(l+1)) := Rat.pow_pos (by decide)
  have e := powSum (h-(l+1)) (l+1)
  rw [Nat.sub_add_cancel hl, Rat.pow_succ (3:Rat) l] at e
  rw [e, ← Rat.mul_assoc, Rat.div_mul_cancel (by grind)]
  grind

theorem a_scaled (h : Nat) : (a h : Rat) = x h * 3^h := by
  match h with
  | 0 | 1 | 2 | 3 | 4 => decide +kernel
  | n+5 =>
    have ih := a_scaled (n+4)
    have hp : (3:Rat)^(n+5) = 3^(n+4) * 3 := Rat.pow_succ _ _
    rw [a, x, hp]
    split
    next hmod =>
      have := reciprocal (l := (n+4+1)/3) (h := n+4) (by omega)
      simp only [Rat.natCast_add, Rat.natCast_mul, Rat.natCast_ofNat, Rat.natCast_pow, ih]
      grind
    next => grind

theorem E_scaled (h : Nat) : (E h : Rat) = y h * 3^h := by
  unfold E y B
  split
  next => grind
  next h1 =>
    split
    next hmod =>
      have := reciprocal (l := (h+2)/3) (h := h) (by omega)
      grind
    next => grind

end Chapter15.Increments
