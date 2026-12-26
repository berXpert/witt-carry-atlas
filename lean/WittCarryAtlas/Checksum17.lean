import Std

namespace WittCarryAtlas.Checksum17

abbrev Reading (α : Type) := α → Fin 3
variable {α β : Type}

def dist (L : List (Reading α)) (x y : α) :=
  L.countP fun a => decide (a x ≠ a y)

def checksum : List (Reading α) → Reading α
  | [], _ => 0
  | a :: L, x => a x + checksum L x

theorem one_hit (L : List (Reading α)) (x y : α) :
    (dist L x y = 0 → checksum L x = checksum L y) ∧
    (dist L x y = 1 → checksum L x ≠ checksum L y) := by
  induction L with
  | nil => simp [dist, checksum]
  | cons a L ih =>
    have left : ∀ a b c : Fin 3, a + b = a + c → b = c := by decide
    have right : ∀ a b c : Fin 3, a + c = b + c → a = b := by decide
    have hd : dist (a :: L) x y = dist L x y + if a x ≠ a y then 1 else 0 := by
      simp [dist, List.countP_cons]
    rw [hd]
    by_cases ha : a x = a y
    · simp only [ha, ne_eq, not_true_eq_false, if_false, Nat.add_zero, checksum]
      exact ⟨fun h => congrArg _ (ih.1 h), fun h e => ih.2 h (left _ _ _ e)⟩
    · rw [if_pos ha]
      refine ⟨by omega, ?_⟩
      intro h e
      simp only [checksum, ih.1 (by omega)] at e
      exact ha (right _ _ _ e)

/-- Cross-target distance criterion for recovery after r known erasures. -/
def Protects (L : List (Reading α)) (f : α → β) (r : Nat) :=
  ∀ x y, f x ≠ f y → r < dist L x y

theorem append_dist (L Q : List (Reading α)) (x y : α) :
    dist (L ++ Q) x y = dist L x y + dist Q x y := by
  simp [dist, List.countP_append]

theorem repeat_checksum (L S : List (Reading α)) (f : α → β) (r : Nat)
    (pos : Protects L f 0)
    (hit : ∀ x y, f x ≠ f y → dist L x y ≤ r → dist S x y = 1) :
    Protects (L ++ List.replicate r (checksum S)) f r := by
  intro x y h
  rw [append_dist]
  have p := pos x y h
  by_cases hle : dist L x y ≤ r
  · have ne := (one_hit S x y).2 (hit x y h hle)
    have eq : dist (List.replicate r (checksum S)) x y = r := by
      simp [dist, List.countP_replicate, ne]
    omega
  · omega

theorem optimal (L Q : List (Reading α)) (f : α → β) (r : Nat)
    (pair : ∃ x y, f x ≠ f y ∧ dist L x y = 1)
    (hp : Protects (L ++ Q) f r) : r ≤ Q.length := by
  obtain ⟨x, y, h, hd⟩ := pair
  have p := hp x y h
  rw [append_dist, hd] at p
  have le : dist Q x y ≤ Q.length := List.countP_le_length
  omega

def supports : List (List Nat) :=
  [[26244,26568], [26244,26568,26730], [26244,26730,26784],
   [26406,26487,26568], [26406,26649], [26406,26649,26730],
   [26730,26784], [26784]]

def selected : List Nat := [26568,26649,26784]

theorem exact_hit (t : List Nat) (ht : t ∈ supports) :
    selected.countP (fun i => decide (i ∈ t)) = 1 := by
  simp [supports] at ht
  rcases ht with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl <;> decide

theorem depth18 (L : List (Reading α)) (A : Nat → Reading α) (f : α → β)
    (pos : Protects L f 0)
    (cover : ∀ x y, f x ≠ f y → dist L x y ≤ 3 →
      ∃ t ∈ supports, ∀ i, i ∈ t ↔ A i x ≠ A i y)
    (r : Nat) (hr : r ≤ 3) :
    Protects (L ++ List.replicate r (checksum (selected.map A))) f r := by
  apply repeat_checksum _ _ _ _ pos
  intro x y h hd
  obtain ⟨t, ht, he⟩ := cover x y h (by omega)
  rw [dist, List.countP_map, ← exact_hit t ht]
  apply List.countP_congr
  intro i _
  simp [he]

def active : List Nat := [26244,26406,26487,26568,26649,26730,26784]

theorem minimal_mask (s : Nat → Bool) (h : ∀ t ∈ supports, 0 < t.countP s) :
    3 ≤ active.countP s := by
  have hg := h [26784] (by simp [supports])
  have had := h [26244,26568] (by simp [supports])
  have hbe := h [26406,26649] (by simp [supports])
  simp only [active, List.countP_cons, List.countP_nil] at hg had hbe ⊢
  omega

theorem unique_exact_mask (s : Nat → Bool) (h : ∀ t ∈ supports, t.countP s = 1) :
    active.filter s = selected := by
  have hg := h [26784] (by simp [supports])
  have hafg := h [26244,26730,26784] (by simp [supports])
  have had := h [26244,26568] (by simp [supports])
  have hbcd := h [26406,26487,26568] (by simp [supports])
  have hbe := h [26406,26649] (by simp [supports])
  simp only [List.countP_cons, List.countP_nil] at hg hafg had hbcd hbe
  have g : s 26784 = true := by split at hg <;> first | assumption | omega
  simp [g] at hafg
  have a : s 26244 = false := by cases ha : s 26244 <;> simp_all
  have f : s 26730 = false := by cases hf : s 26730 <;> simp_all
  have d : s 26568 = true := by cases hd : s 26568 <;> simp_all
  have b : s 26406 = false := by cases hb : s 26406 <;> simp_all
  have c : s 26487 = false := by cases hc : s 26487 <;> simp_all
  have e : s 26649 = true := by cases he : s 26649 <;> simp_all
  simp [active, selected, a,b,c,d,e,f,g]

end WittCarryAtlas.Checksum17
