import Ranges

namespace Chapter15.Ranges

theorem powers (f j : Nat) : (3:Rat)^(f+3*j) = 3^j * 9^j * 3^f := by
  induction j with
  | zero => simp
  | succ j ih =>
    rw [show f+3*(j+1) = f+3*j+1+1+1 by omega]
    rw [Rat.pow_succ, Rat.pow_succ, Rat.pow_succ, ih, Rat.pow_succ, Rat.pow_succ]
    grind

theorem rescale (h j f : Nat) :
    scaled h j / 3^f =
    ((9 + 3*y h/2) * 3^j + x h - 94/13 - y h/2) / 3^(f+3*j) := by
  unfold scaled D
  rw [powers]
  have p : 0 < (3:Rat)^j := Rat.pow_pos (by decide)
  have q : 0 < (9:Rat)^j := Rat.pow_pos (by decide)
  have r : 0 < (3:Rat)^f := Rat.pow_pos (by decide)
  have s := Rat.mul_pos (Rat.mul_pos p q) r
  grind

-- Equation (1) of the recovery argument, using f = 4, 5, 6.
theorem long {k h f j : Nat} (hf : 4 ≤ f) (hf' : f ≤ 6) (hv : k-h = f+3*j) :
    z k h = 162/(26 * 3^f) + (if f = 6 then 4/9 else 0) +
      ((9 + 3*y h/2) * 3^j + x h - 94/13 - y h/2) / 3^(f+3*j) := by
  rw [← rescale]
  unfold z
  rw [show (k-h-4)/3 = j by omega]
  have : f = 4 ∨ f = 5 ∨ f = 6 := by omega
  rcases this with rfl | rfl | rfl
  · have hb : band (k-h) = .four := by unfold band; repeat' first | split | rfl | omega
    rw [hb]
    change lower .four + scaled h j / 81 = _
    rw [show lower .four = 162/(26 * (3:Rat)^4) + (if (4:Nat) = 6 then 4/9 else 0) by decide +kernel]
    rw [show (81:Rat) = 3^4 by decide +kernel]
  · have hb : band (k-h) = .five := by unfold band; repeat' first | split | rfl | omega
    rw [hb]
    change lower .five + scaled h j / 243 = _
    rw [show lower .five = 162/(26 * (3:Rat)^5) + (if (5:Nat) = 6 then 4/9 else 0) by decide +kernel]
    rw [show (243:Rat) = 3^5 by decide +kernel]
  · have hb : band (k-h) = .six := by unfold band; repeat' first | split | rfl | omega
    rw [hb]
    change lower .six + scaled h j / 729 = _
    rw [show lower .six = 162/(26 * (3:Rat)^6) + (if (6:Nat) = 6 then 4/9 else 0) by decide +kernel]
    rw [show (729:Rat) = 3^6 by decide +kernel]

end Chapter15.Ranges
