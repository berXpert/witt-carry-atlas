import WittCarryAtlas.Checksum17

namespace WittCarryAtlas.Fourth17

open WittCarryAtlas.Checksum17
variable {α β : Type}

/-- A later short pair must already have been short. -/
theorem short_before (L Q : List (Reading α)) (x y : α) (r : Nat)
    (h : dist (L ++ Q) x y ≤ r) : dist L x y ≤ r := by
  rw [append_dist] at h
  omega

/-- The old separator works after extension with a reduced number of copies. -/
theorem repeat_deficit (L Q : List (Reading α)) (f : α → β) (c : Reading α)
    (m r : Nat) (lower : ∀ x y, f x ≠ f y → m ≤ dist (L ++ Q) x y)
    (sep : ∀ x y, f x ≠ f y → dist L x y ≤ r → c x ≠ c y) :
    Protects ((L ++ Q) ++ List.replicate (r + 1 - m) c) f r := by
  intro x y h
  rw [append_dist]
  by_cases hd : dist (L ++ Q) x y ≤ r
  · have ne := sep x y h (short_before L Q x y r hd)
    have eq : dist (List.replicate (r + 1 - m) c) x y = r + 1 - m := by
      simp [dist, List.countP_replicate, ne]
    rw [eq]
    have le := lower x y h
    omega
  · omega

/-- Even arbitrary new observations cannot beat the distance deficit. -/
theorem deficit_lower (L Q : List (Reading α)) (f : α → β) (m r : Nat)
    (pair : ∃ x y, f x ≠ f y ∧ dist L x y = m)
    (hp : Protects (L ++ Q) f r) : r + 1 - m ≤ Q.length := by
  obtain ⟨x, y, h, hd⟩ := pair
  have p := hp x y h
  rw [append_dist, hd] at p
  have le : dist Q x y ≤ Q.length := List.countP_le_length
  omega

/-- Coefficients from degree 2 through the inclusive endpoint k. -/
def through (A : Nat → Reading α) (k : Nat) :=
  (List.range (k - 1)).map fun i => A (i + 2)

theorem dist_mono (A : Nat → Reading α) (x y : α) {k l : Nat} (h : k ≤ l) :
    dist (through A k) x y ≤ dist (through A l) x y := by
  obtain ⟨j, hj⟩ := Nat.exists_eq_add_of_le (show k - 1 ≤ l - 1 by omega)
  unfold through
  rw [hj, List.range_add, List.map_append, append_dist]
  omega

/-- Exactly r earlier changes and a new one at degree k. -/
def Crossing (A : Nat → Reading α) (x y : α) (r k : Nat) :=
  2 ≤ k ∧ dist (through A (k - 1)) x y = r ∧ A k x ≠ A k y

theorem crossing_iff (A : Nat → Reading α) (x y : α) (r k l : Nat)
    (h : Crossing A x y r k) :
    dist (through A l) x y ≤ r ↔ l < k := by
  obtain ⟨hk, before, ne⟩ := h
  have step : through A k = through A (k - 1) ++ [A k] := by
    unfold through
    have eq : k - 1 = (k - 1 - 1).succ := by omega
    rw [show List.range (k - 1) = List.range (k - 1 - 1) ++ [k - 1 - 1] from
      congrArg List.range eq |>.trans List.range_succ, List.map_append, List.map_singleton]
    simp only [show k - 1 - 1 + 2 = k by omega]
  constructor
  · intro short
    apply Classical.byContradiction
    intro hn
    have bound := Nat.le_trans (dist_mono A x y (show k ≤ l by omega)) short
    rw [step, append_dist, before] at bound
    simp [dist, ne] at bound
    omega
  · intro hl
    rw [← before]
    exact dist_mono A x y (show l ≤ k - 1 by omega)

/-- A maximum crossing among the short pairs at base determines the first
    endpoint for protection. At r = 3 these are fourth differences. -/
theorem first_protected (A : Nat → Reading α) (f : α → β) (r base last : Nat)
    (hbase : base ≤ last)
    (cover : ∀ x y, f x ≠ f y → dist (through A base) x y ≤ r →
      ∃ k, k ≤ last ∧ Crossing A x y r k)
    (witness : ∃ x y, f x ≠ f y ∧ Crossing A x y r last) (l : Nat) :
    Protects (through A l) f r ↔ last ≤ l := by
  constructor
  · intro hp
    obtain ⟨x, y, h, hx⟩ := witness
    have gt := hp x y h
    have iff' := crossing_iff A x y r last l hx
    omega
  · intro hl x y h
    apply Classical.byContradiction
    intro hn
    have short : dist (through A l) x y ≤ r := by omega
    obtain ⟨k, hk, hx⟩ := cover x y h (Nat.le_trans (dist_mono A x y (Nat.le_trans hbase hl)) short)
    have lt := (crossing_iff A x y r k l hx).mp short
    omega

end WittCarryAtlas.Fourth17
