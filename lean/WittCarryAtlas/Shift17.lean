import WittCarryAtlas.Fourth17

namespace WittCarryAtlas.Shift17

open WittCarryAtlas.Checksum17 WittCarryAtlas.Fourth17
variable {α β γ : Type}

/-- Coefficients of the cube in characteristic three. The window begins at 2. -/
def cubed (A : Nat → Reading α) (x y : α) (k : Nat) : Fin 3 :=
  if k % 3 = 0 ∧ 6 ≤ k then A (k / 3) x - A (k / 3) y else 0

/-- A residual equal to −t^lead up to and including cap. The new
    monomial strictly precedes every nonzero term of the old cube. -/
structure Shift (A : Nat → Reading α) (x y : α)
    (B : Nat → Reading β) (u v : β) (lead cap : Nat) : Prop where
  start : 2 ≤ lead
  before : ∀ i, 2 ≤ i → 3 * i ≤ lead → A i x = A i y
  residual : ∀ k, 2 ≤ k → k ≤ cap →
    (B k u - B k v) + cubed A x y k = if k = lead then 2 else 0

variable {A : Nat → Reading α} {x y : α} {B : Nat → Reading β}
  {u v : β} {lead cap : Nat}

theorem changed (h : Shift A x y B u v lead cap) (k : Nat) (lo : 2 ≤ k) (hi : k ≤ cap) :
    B k u ≠ B k v ↔ k = lead ∨ (k % 3 = 0 ∧ 6 ≤ k ∧ A (k / 3) x ≠ A (k / 3) y) := by
  have eq := h.residual k lo hi
  have nz : ∀ a b : Fin 3, a - b + 0 = 2 → a ≠ b := by decide
  have z : ∀ a b : Fin 3, a - b + 0 = 0 → a = b := by decide
  have cmp : ∀ a b c d : Fin 3, a - b + (c - d) = 0 → (a ≠ b ↔ c ≠ d) := by decide
  by_cases e : k = lead
  · rw [if_pos e] at eq
    have zero : cubed A x y k = 0 := by
      unfold cubed
      split
      · rw [h.before (k/3) (by omega) (by omega)]
        exact (by decide : ∀ a : Fin 3, a - a = 0) _
      · rfl
    rw [zero] at eq
    exact iff_of_true (nz _ _ eq) (Or.inl e)
  rw [if_neg e] at eq
  unfold cubed at eq
  by_cases m : k % 3 = 0 ∧ 6 ≤ k
  · rw [if_pos m] at eq
    simpa [e, m.1, m.2] using cmp _ _ _ _ eq
  rw [if_neg m] at eq
  have same := z _ _ eq
  simp only [same, ne_eq, not_true_eq_false, e, false_or, false_iff]
  exact fun ⟨a,b,_⟩ => m ⟨a,b⟩

theorem step (A : Nat → Reading α) (x y : α) (k : Nat) (hk : 2 ≤ k) :
    dist (through A k) x y = dist (through A (k-1)) x y + if A k x ≠ A k y then 1 else 0 := by
  have eq : k - 1 = (k - 1 - 1).succ := by omega
  have t : through A k = through A (k - 1) ++ [A k] := by
    unfold through
    rw [show List.range (k - 1) = List.range (k - 1 - 1) ++ [k - 1 - 1] from
      congrArg List.range eq |>.trans List.range_succ, List.map_append, List.map_singleton]
    simp only [show k - 1 - 1 + 2 = k by omega]
  rw [t, append_dist]
  by_cases e : A k x = A k y <;> simp [dist, e]

theorem count (h : Shift A x y B u v lead cap) (k : Nat) (hi : k ≤ cap) :
    dist (through B k) u v = dist (through A (k / 3)) x y + if lead ≤ k then 1 else 0 := by
  have start := h.start
  induction k using Nat.strongRecOn with
  | ind k ih =>
    by_cases lo : 2 ≤ k
    · have prev := ih (k-1) (by omega) (by omega)
      rw [step B u v k lo, prev, ite_congr (propext (changed h k lo hi)) (fun _ => rfl) (fun _ => rfl)]
      by_cases m : k % 3 = 0 ∧ 6 ≤ k
      · have old := step A x y (k/3) (by omega)
        rw [show k/3-1 = (k-1)/3 by omega] at old
        rw [old]
        by_cases e : k = lead
        · have same := h.before (k/3) (by omega) (by omega)
          simp [← e, same, show ¬ k ≤ k-1 by omega]
        · simp only [e, m.1, m.2, true_and, false_or]
          split <;> split <;> split <;> omega
      · have same : dist (through A (k/3)) x y = dist (through A ((k-1)/3)) x y := by
          by_cases small : k < 6
          · simp [through, show k/3-1 = 0 by omega, show (k-1)/3-1 = 0 by omega]
          rw [show k/3 = (k-1)/3 by omega]
        rw [same]
        have no : ¬ (k % 3 = 0 ∧ 6 ≤ k ∧ A (k / 3) x ≠ A (k / 3) y) :=
          fun ⟨a,b,_⟩ => m ⟨a,b⟩
        simp only [no, or_false]
        split <;> split <;> split <;> omega
    · simp [through, show k-1 = 0 by omega, show k/3-1 = 0 by omega,
        show ¬ lead ≤ k by omega, dist]

/-- The old (r+1)-st difference becomes the new (r+2)-nd difference. -/
theorem shift_crossing (h : Shift A x y B u v lead cap) {r k : Nat}
    (old : Crossing A x y r k) (precision : 3*k ≤ cap) :
    Crossing B u v (r+1) (3*k) := by
  obtain ⟨lo, prev, ne⟩ := old
  have first : lead < 3*k := Nat.lt_of_not_ge fun hle => ne (h.before k lo hle)
  refine ⟨by omega, ?_, ?_⟩
  · rw [count h (3*k-1) (by omega), show (3*k-1)/3 = k-1 by omega, prev,
        if_pos (show lead ≤ 3*k-1 by omega)]
  · exact (changed h _ (by omega) precision).mpr
      (Or.inr ⟨by omega, by omega, by rwa [show 3*k/3 = k by omega]⟩)

/-- The two precision requirements differ even on the same pair. -/
theorem fourth_and_fifth (h : Shift A x y B u v 78732 80595)
    (third : Crossing A x y 2 26856) (fourth : Crossing A x y 3 26865) :
    Crossing B u v 3 80568 ∧ Crossing B u v 4 80595 :=
  ⟨shift_crossing h third (by decide), shift_crossing h fourth (by decide)⟩

/-- One winning pair and an upper bound on all other competitors suffice. -/
theorem threshold (h : Shift A x y B u v 78732 80568)
    (third : Crossing A x y 2 26856) (f : β → γ) (opposite : f u ≠ f v)
    (others : ∀ a b, f a ≠ f b → dist (through B 80136) a b ≤ 3 →
      ∃ k, k ≤ 80568 ∧ Crossing B a b 3 k) (l : Nat) :
    Protects (through B l) f 3 ↔ 80568 ≤ l :=
  first_protected B f 3 80136 80568 (by decide) others
    ⟨u,v,opposite,shift_crossing h third (by decide)⟩ l

end WittCarryAtlas.Shift17
