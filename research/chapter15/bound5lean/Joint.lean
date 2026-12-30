import Maximum
import Contact

namespace Chapter15.Joint
open Chapter15.Cartier Chapter15.Units

structure Candidate (k : Nat) where
  h : Nat
  b : Bool
  lo : 1 ≤ h
  hi : h < k

structure Observation where
  a : Series
  c : Nat
  u : Series
  m : Nat
  parity : Even a
  order : First (euler a) (3*c+1)
  unit : IsUnit u

def readingsAt (o : Observation) :=
  align (o.m+o.c) (observe o.m o.u (models o.a))

def ratioAt (o : Observation) := quotient o.a o.c

-- Word-specific input. The trit of the difference can have either sign.
structure Family (k : Nat) where
  data : Candidate k → Observation
  contact : ∀ x y, x ≠ y → ∃ j,
    First (diff (ratioAt (data x)) (ratioAt (data y))) j ∧ ContactRule k x.h y.h j

variable {k : Nat}

def tie (f : Family k) (n : Nat) (x y : Candidate k) :=
  Rel n (readingsAt (f.data x)) (readingsAt (f.data y))

def identifies (f : Family k) (n : Nat) :=
  ∀ x y, tie f n x y → x = y

def last (hk : 2 ≤ k) (b : Bool) : Candidate k := ⟨k-1, b, by omega, by omega⟩

theorem pair_cut (f : Family k) {x y : Candidate k} (hne : x ≠ y) :
    ∃ j, j ≤ depth k ∧ (j = depth k ↔ x.h = k-1 ∧ y.h = k-1) ∧
      ∀ n, tie f n x y ↔ n ≤ 2*j := by
  obtain ⟨j, hf, hc⟩ := f.contact x y hne
  obtain ⟨hb, he⟩ := maximum x.lo x.hi y.lo y.hi hc
  refine ⟨j, hb, he, fun n => ?_⟩
  exact sharp (f.data x).parity (f.data x).order (f.data y).parity (f.data y).order
    (f.data x).unit (f.data y).unit hf (f.data x).m (f.data y).m n

theorem last_cut (hk : 2 ≤ k) (f : Family k) (n : Nat) :
    tie f n (last hk false) (last hk true) ↔ n ≤ 2*depth k := by
  have hn : last hk false ≠ last hk true := fun he =>
    Bool.false_ne_true (congrArg Candidate.b he)
  obtain ⟨j, _, he, hh⟩ := pair_cut f hn
  rw [hh, he.mpr ⟨rfl, rfl⟩]

theorem last_iff (hk : 2 ≤ k) (x y : Candidate k) (hne : x ≠ y) :
    x.h = k-1 ∧ y.h = k-1 ↔
      (x = last hk false ∧ y = last hk true) ∨
      (x = last hk true ∧ y = last hk false) := by
  constructor
  · cases x with
    | mk h b hlo hhi =>
      cases y with
      | mk g d glo ghi =>
        intro he
        change h = k-1 ∧ g = k-1 at he
        obtain ⟨rfl, rfl⟩ := he
        cases b <;> cases d <;> simp_all [last]
  · rintro (⟨rfl, rfl⟩ | ⟨rfl, rfl⟩) <;> exact ⟨rfl, rfl⟩

theorem unique_pair (hk : 2 ≤ k) (f : Family k) {x y : Candidate k} (hne : x ≠ y) :
    tie f (2*depth k) x y ↔
      (x = last hk false ∧ y = last hk true) ∨
      (x = last hk true ∧ y = last hk false) := by
  obtain ⟨j, hb, he, hh⟩ := pair_cut f hne
  rw [hh, ← last_iff hk x y hne, ← he]
  omega

theorem exact_length (hk : 2 ≤ k) (f : Family k) (n : Nat) :
    identifies f n ↔ 2*depth k + 1 ≤ n := by
  constructor
  · intro h
    by_cases hl : n ≤ 2*depth k
    · have he := h _ _ ((last_cut hk f n).mpr hl)
      exact False.elim (Bool.false_ne_true (congrArg Candidate.b he))
    · omega
  · intro hl x y ht
    by_cases he : x = y
    · exact he
    · obtain ⟨j, hb, _, hh⟩ := pair_cut f he
      have := (hh n).mp ht
      omega

end Chapter15.Joint
