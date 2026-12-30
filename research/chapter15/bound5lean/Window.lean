import Joint

namespace Chapter15.Joint
open Chapter15.Increments Chapter15.Cartier Chapter15.Units

-- A smaller level, even at its maximum, never reaches the next level.
theorem first_upper {h : Nat} (hh : 1 ≤ h) : first h < 6*B h := by
  by_cases hs : h ≤ 3
  · have : h = 1 ∨ h = 2 ∨ h = 3 := by omega
    rcases this with rfl|rfl|rfl <;> decide
  · have := q_bound hh
    have := prefix_bounds hh
    unfold first
    repeat' first | omega | split

variable {k l cap j h g : Nat}

theorem depth_strict (hk : 2 ≤ k) (hl : k < l) : depth k < depth l := by
  have hs := scale_mono (h := k-1+1) (g := l-1) (by omega)
  rw [scale] at hs
  have := first_upper (h := k-1) (by omega)
  have := first_bound (h := l-1) (by omega)
  have := last_offset hk
  have := last_offset (k := l) (by omega)
  omega

theorem width_margin (hc : 3 ≤ cap) : 11*B (cap-2) < first (cap-1) := by
  by_cases h5 : 5 ≤ cap
  · have := first_large (h := cap-1) (by omega)
    have hs := scale (cap-2)
    rw [show cap-2+1 = cap-1 by omega] at hs
    omega
  · have : cap = 3 ∨ cap = 4 := by omega
    rcases this with rfl|rfl <;> decide

-- Unequal levels. At equal placement, max k l = h + max v w.
def Between (k l h g j : Nat) : Prop :=
  if h = g then 6*j < 11*B (max k l - 2) + 2
  else 6*j ≤ cross (min h g) + 2

theorem between_bound (hh : 1 ≤ h) (hk : h < k) (hk' : k ≤ cap)
    (hg : 1 ≤ g) (hl : g < l) (hl' : l ≤ cap)
    (hn : k ≠ l) (hc : Between k l h g j) : j < depth cap := by
  have := last_offset (k := cap) (by omega)
  unfold Between at hc
  split at hc
  · have := scale_mono (h := max k l - 2) (g := cap-2) (by omega)
    have := width_margin (cap := cap) (by omega)
    omega
  · have := cross_bound (h := min h g) (k := cap) (by omega) (by omega)
    have := first_bound (h := cap-1) (by omega)
    omega

structure Entry (cap : Nat) where
  level : Nat
  lo : 2 ≤ level
  hi : level ≤ cap
  item : Candidate level

abbrev Levels (cap : Nat) := (k : Nat) → 2 ≤ k → k ≤ cap → Family k

def entryData (f : Levels cap) (x : Entry cap) : Observation :=
  (f x.level x.lo x.hi).data x.item

structure Window (cap : Nat) where
  levels : Levels cap
  between : ∀ x y : Entry cap, x.level ≠ y.level → ∃ j,
    First (diff (ratioAt (entryData levels x)) (ratioAt (entryData levels y))) j ∧
      Between x.level y.level x.item.h y.item.h j

def windowTie (f : Window cap) (n : Nat) (x y : Entry cap) :=
  Rel n (readingsAt (entryData f.levels x)) (readingsAt (entryData f.levels y))

def windowLast (hc : 2 ≤ cap) (b : Bool) : Entry cap :=
  ⟨cap, hc, Nat.le_refl _, last hc b⟩

theorem between_separate (f : Window cap) {x y : Entry cap}
    (hne : x.level ≠ y.level) {n : Nat} (hn : 2*depth cap ≤ n) :
    ¬windowTie f n x y := by
  obtain ⟨j, hf, hb⟩ := f.between x y hne
  have := between_bound x.item.lo x.item.hi x.hi y.item.lo y.item.hi y.hi hne hb
  let a := entryData f.levels x
  let b := entryData f.levels y
  intro ht
  have := (sharp a.parity a.order b.parity b.order a.unit b.unit hf a.m b.m n).mp ht
  omega

theorem collision (hc : 2 ≤ cap) (f : Window cap) {x y : Entry cap}
    (hne : x ≠ y) {n : Nat} (hn : 2*depth cap ≤ n) (ht : windowTie f n x y) :
    n = 2*depth cap ∧
      ((x = windowLast hc false ∧ y = windowLast hc true) ∨
       (x = windowLast hc true ∧ y = windowLast hc false)) := by
  have he : x.level = y.level := by
    by_cases he : x.level = y.level
    · exact he
    · exact False.elim (between_separate f he hn ht)
  obtain ⟨k, hk, hk', a⟩ := x
  obtain ⟨l, hl, hl', b⟩ := y
  change k = l at he
  subst l
  change tie (f.levels k hk hk') n a b at ht
  have hne' : a ≠ b := by
    intro e
    subst b
    exact hne rfl
  have hu : n ≤ 2*depth k := by
    by_cases h : n ≤ 2*depth k
    · exact h
    · have hi := (exact_length hk (f.levels k hk hk') n).mpr (by omega)
      exact False.elim (hne' (hi a b ht))
  have ek : k = cap := by
    by_cases h : k < cap
    · have := depth_strict hk h
      omega
    · omega
  subst k
  have en : n = 2*depth cap := by omega
  refine ⟨en, ?_⟩
  rw [en] at ht
  rcases (unique_pair hc (f.levels cap hk hk') hne').mp ht with
    ⟨rfl, rfl⟩ | ⟨rfl, rfl⟩
  · exact Or.inl ⟨rfl, rfl⟩
  · exact Or.inr ⟨rfl, rfl⟩

theorem window_unique (hc : 2 ≤ cap) (f : Window cap) {x y : Entry cap}
    (hne : x ≠ y) :
    windowTie f (2*depth cap) x y ↔
      (x = windowLast hc false ∧ y = windowLast hc true) ∨
      (x = windowLast hc true ∧ y = windowLast hc false) := by
  constructor
  · intro ht
    exact (collision hc f hne (Nat.le_refl _) ht).2
  · rintro (⟨rfl, rfl⟩ | ⟨rfl, rfl⟩)
    · exact (last_cut hc (f.levels cap hc (Nat.le_refl _)) _).mpr (Nat.le_refl _)
    · have hn : last hc true ≠ last hc false := by
        intro he
        exact Bool.false_ne_true (congrArg Candidate.b he.symm)
      exact (unique_pair hc (f.levels cap hc (Nat.le_refl _)) hn).mpr (Or.inr ⟨rfl, rfl⟩)

theorem window_length (hc : 2 ≤ cap) (f : Window cap) (n : Nat) :
    (∀ x y, windowTie f n x y → x = y) ↔ 2*depth cap + 1 ≤ n := by
  constructor
  · intro h
    by_cases hn : n ≤ 2*depth cap
    · have ht : windowTie f n (windowLast hc false) (windowLast hc true) :=
        (last_cut hc (f.levels cap hc (Nat.le_refl _)) n).mpr hn
      exact False.elim (Bool.false_ne_true (congrArg (fun x => x.item.b) (h _ _ ht)))
    · omega
  · intro hn x y ht
    by_cases he : x = y
    · exact he
    · have := (collision hc f he (by omega) ht).1
      omega

end Chapter15.Joint
