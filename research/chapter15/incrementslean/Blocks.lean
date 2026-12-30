import Increment

namespace Chapter15.Increments

theorem extra0 (h j : Nat) : extra h (3*j) = 0 := by
  unfold extra
  rw [if_neg (by omega)]

theorem extra1 (h j : Nat) : extra h (3*j+1) =
    B h * 3^(3*j+4) + 3 * (3*B h + E h) * 3^j := by
  unfold extra
  rw [if_pos (by omega), show (3*j+1)/3 = j by omega]

theorem extra2 (h j : Nat) : extra h (3*j+2) = 0 := by
  unfold extra
  rw [if_neg (by omega)]

-- Sum the ordinary steps from j=3+3i to j=f-1+3i.
def base (h i : Nat) (f : Nat) : Nat :=
  u h (3*i) + 3*B h * (3^(3*i+f) - 3^(3*i+3))

theorem base4 (h i : Nat) :
    base h i 4 = u h (3*i) + 6*B h * 3^(3*i+3) := by
  unfold base
  rw [Nat.pow_succ 3 (3*i+3), Nat.mul_sub]
  grind

theorem base5 (h i : Nat) :
    base h i 5 = base h i 4 + 6*B h * 3^(3*i+4) := by
  unfold base
  rw [Nat.pow_succ 3 (3*i+4), Nat.pow_succ 3 (3*i+3), Nat.mul_sub, Nat.mul_sub]
  grind

theorem base6 (h i : Nat) :
    base h i 6 = base h i 5 + 6*B h * 3^(3*i+5) := by
  unfold base
  rw [Nat.pow_succ 3 (3*i+5), Nat.pow_succ 3 (3*i+4), Nat.pow_succ 3 (3*i+3),
      Nat.mul_sub, Nat.mul_sub]
  grind

theorem u3 (h i : Nat) :
    u h (3*(i+1)) = base h i 6 + extra h (3*i+1) := by
  rw [show 3*(i+1) = 3*i+3 by omega, u, u, u, extra0, extra2, base6, base5, base4]
  rw [show 3*i+1+3=3*i+4 by omega, show 3*i+2+3=3*i+5 by omega]
  omega

theorem terminal4 (h i : Nat) :
    p h (3*i+4) = base h i 4 := by
  rw [p, base4]
  simp only [if_neg (show 3*i%3 ≠ 2 by omega)]

theorem terminal5 (h i : Nat) :
    p h (3*i+5) = base h i 5 := by
  rw [p, base5, base4]
  simp only [if_neg (show (3*i+1)%3 ≠ 2 by omega), u, extra0, Nat.add_zero]

theorem terminal6 (h i : Nat) :
    p h (3*i+6) = base h i 6 + 2*B h * 3^(3*i+4) := by
  rw [p, base6, base5, base4]
  simp only [if_pos (show (3*i+2)%3 = 2 by omega), u, extra0, Nat.add_zero]
  simp only [show 3*i+1+3=3*i+4 by omega, show 3*i+2+3=3*i+5 by omega,
    show 3*i+2-1=3*i+1 by omega]
  omega

end Chapter15.Increments
