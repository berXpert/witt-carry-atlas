import Sum

namespace Chapter15.Increments

open Chapter15.Ranges

def terminalPair (i f : Nat) : Rat := if f = 6 then 4 * 3^(3*i+4) else 0

theorem p_long (h i f : Nat) (hf : 4 ≤ f) (hf' : f ≤ 6) :
    (p h (f+3*i) : Rat) =
    3^h * (6 * 3^(f+3*i) + residual h i + terminalPair i f) := by
  rw [Nat.add_comm f (3*i)]
  have : f = 4 ∨ f = 5 ∨ f = 6 := by omega
  rcases this with rfl|rfl|rfl
  · rw [terminal4, base_value h i 4 (by decide)]
    simp [terminalPair, Rat.add_zero]
  · rw [terminal5, base_value h i 5 (by decide)]
    simp [terminalPair, Rat.add_zero]
  · rw [terminal6, Rat.natCast_add, base_value h i 6 (by decide)]
    unfold B
    simp only [Rat.natCast_mul, Rat.natCast_pow, Rat.natCast_ofNat, terminalPair, if_true]
    grind

theorem z_long {k h f i : Nat} (hf : 4 ≤ f) (hf' : f ≤ 6) (hv : k-h = f+3*i) :
    z k h * 3^(f+3*i) = residual h i + terminalPair i f := by
  have hp : 0 < (3:Rat)^(f+3*i) := Rat.pow_pos (by decide)
  rw [long hf hf' hv, Rat.add_mul, Rat.div_mul_cancel (by grind)]
  unfold residual terminalPair
  rw [powSum f (3*i)]
  have : f = 4 ∨ f = 5 ∨ f = 6 := by omega
  rcases this with rfl|rfl|rfl
  · simp only [show (4:Nat) ≠ 6 by decide, if_false]
    grind
  · simp only [show (5:Nat) ≠ 6 by decide, if_false]
    grind
  · simp only [if_true, powSum (3*i) 4]
    grind

theorem p_scaled {k h : Nat} (hk : h < k) :
    (p h (k-h) : Rat) = (z k h + 6) * 3^k := by
  rw [show (3:Rat)^k = 3^h * 3^(k-h) from by
    rw [← powSum, Nat.add_sub_of_le (Nat.le_of_lt hk)]]
  by_cases hv : 4 ≤ k-h
  · obtain ⟨f, i, hf, hf', he⟩ :
        ∃ f i : Nat, 4 ≤ f ∧ f ≤ 6 ∧ k-h = f+3*i :=
      ⟨4+(k-h-4)%3, (k-h-4)/3, by omega, by omega, by omega⟩
    rw [he, p_long h i f hf hf', Rat.add_assoc, ← z_long hf hf' he]
    grind
  · have : k-h = 1 ∨ k-h = 2 ∨ k-h = 3 := by omega
    unfold z
    rcases this with he|he|he <;>
      rw [he, p] <;>
      simp only [B, Rat.natCast_add, Rat.natCast_mul, Rat.natCast_pow, Rat.natCast_ofNat,
        a_scaled, band, score] <;> grind

theorem normalized {k h : Nat} (hk : h < k) :
    (p h (k-h) : Rat) / 3^k - 6 = z k h := by
  have hp : 0 < (3:Rat)^k := Rat.pow_pos (by decide)
  rw [p_scaled hk, Rat.mul_div_cancel (by grind)]
  grind

end Chapter15.Increments
