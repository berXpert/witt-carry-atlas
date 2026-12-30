import Alignment

namespace Chapter15.Units
open Chapter15.Cartier

-- Expand z = s^2, or read the coefficients at even s-degrees.
def expand (a : Series) : Series := fun i => if i%2 = 0 then a (i/2) else 0
def evenPart (a : Series) : Series := fun i => a (2*i)
def Even (a : Series) : Prop := ∀ i, i%2 = 1 → a i = 0

theorem expand_even {a : Series} (ha : Even a) : expand (evenPart a) = a := by
  funext i
  unfold expand evenPart
  split
  · rw [show 2*(i/2) = i by omega]
  · exact (ha i (by omega)).symm

theorem expand_at (a : Series) (i : Nat) : expand a (2*i) = a i := by
  unfold expand
  rw [if_pos (by omega), show 2*i/2 = i by omega]

theorem tail_expand (a : Series) : tail (expand a) = shift (expand (tail a)) := by
  funext i
  cases i with
  | zero => rfl
  | succ n =>
    rw [shift]
    unfold tail expand
    rw [show (n+1+1)%2 = n%2 by omega, show (n+1+1)/2 = n/2+1 by omega]

theorem expand_mul (a b : Series) : mul (expand a) (expand b) = expand (mul a b) := by
  funext i
  induction i using Nat.strongRecOn generalizing a with
  | ind i ih =>
  match i with
  | 0 => rfl
  | 1 =>
    rw [mul_step, tail_expand, mul_shift, shift]
    change a 0 * 0 + 0 = (0:K)
    grind
  | n+2 =>
    rw [mul_step, tail_expand, mul_shift, shift, ih n (by omega)]
    rw [show expand a 0 = a 0 by rfl]
    unfold expand
    rw [show (n+1+1)%2 = n%2 by omega, show (n+1+1)/2 = n/2+1 by omega]
    split
    · rw [mul_step]
    · grind

theorem expand_div {a b : Series} (hb : IsUnit b) :
    ratio (expand a) (expand b) = expand (ratio a b) := by
  have hu : IsUnit (expand b) := hb
  apply cancel hu
  rw [ratio_spec hu, expand_mul, ratio_spec hb]

theorem even_ratio {a b : Series} (ha : Even a) (hb : Even b) (hu : IsUnit b) :
    ratio a b = expand (ratio (evenPart a) (evenPart b)) := by
  have h : IsUnit (evenPart b) := hu
  rw [← expand_div h, expand_even ha, expand_even hb]

theorem expand_agree (a b : Series) (n : Nat) :
    Agree n (expand a) (expand b) ↔ Agree ((n+1)/2) a b := by
  constructor
  · intro h i hi
    have := h (2*i) (by omega)
    rwa [expand_at, expand_at] at this
  · intro h i hi
    unfold expand
    split
    · exact h _ (by omega)
    · rfl

theorem exact_cut {a b : Series} {j : Nat} (he : First (diff a b) j) (n : Nat) :
    Agree n a b ↔ n ≤ j := by
  constructor
  · intro h
    by_cases hn : n ≤ j
    · exact hn
    exfalso
    have := h j (by omega)
    apply he.2
    unfold diff
    rw [this]
    grind
  · intro h i hi
    have eq := he.1 i (by omega)
    exact (show ∀ x y : K, x-y = 0 → x = y by decide) _ _ eq

end Chapter15.Units
