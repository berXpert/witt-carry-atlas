import Mathlib.Data.List.Infix
import WittCarryAtlas.Ratios.ExitRows

/-! # Early-terminating coverage with explicit occurrences

The current prefix is stored backwards. A successful leaf matches a suffix,
so its occurrence persists under every possible completion.
-/
namespace WittCarryAtlas.Ratios.Descent

variable {P : ℚ → Prop} {x y : ℚ} {h i : ℕ} {e : Bool} {a b : ℤ}
set_option maxHeartbeats 1000000

def hit (rows : List Row) (rev : List Bool) : Bool :=
  rows.any fun r => r.1.reverse.isPrefixOf rev

def combine : Option (ℕ × ℕ) → Option (ℕ × ℕ) → Option (ℕ × ℕ)
  | some (a,b), some (c,d) => some (a+c,b+d+1)
  | _, _ => none

def tree (rows : List Row) : ℕ → List Bool → Option (ℕ × ℕ)
  | 0, rev => if hit rows rev then some (1,1) else none
  | n+1, rev => if hit rows rev then some (1,1)
    else combine (tree rows n (true::rev)) (tree rows n (false::rev))

def Occurs (rows : List Row) (w : List Bool) :=
  ∃ row ∈ rows, ∃ left right : List Bool, w = left ++ row.1 ++ right

variable {rows : List Row} {rev : List Bool}

theorem hit_sound (ht : hit rows rev) (tail : List Bool) :
    Occurs rows (rev.reverse ++ tail) := by
  obtain ⟨row,hr,hx⟩ := List.any_eq_true.mp ht
  obtain ⟨left,he⟩ := List.isPrefixOf_iff_prefix.mp hx
  exact ⟨row,hr,left.reverse,tail,by rw [← he,List.reverse_append,List.reverse_reverse]⟩

theorem tree_sound {n : ℕ} (ht : tree rows n rev ≠ none) (tail : List Bool)
    (hl : tail.length = n) : Occurs rows (rev.reverse ++ tail) := by
  induction n generalizing rev tail with
  | zero =>
    by_cases hh : hit rows rev
    · exact hit_sound hh _
    simp [tree,hh] at ht
  | succ n ih =>
    by_cases hh : hit rows rev
    · exact hit_sound hh _
    rw [tree,if_neg hh] at ht
    have hs : ∀ e : Bool, tree rows n (e::rev) ≠ none := by
      intro e he
      cases e
      · rw [he] at ht
        cases tree rows n (true::rev) <;> simp [combine] at ht
      · rw [he] at ht
        simp [combine] at ht
    cases tail with
    | nil => simp at hl
    | cons e tail =>
      simpa using ih (hs e) tail (by simpa using hl)

set_option maxHeartbeats 8000000 in
theorem tree_checked : tree table 15 [true] = some (108,215) := by decide +kernel

theorem coverage (tail : List Bool) (hl : tail.length = 15) :
    ∃ row ∈ table, valid row ∧ ∃ left right : List Bool,
      true::tail = left ++ row.1 ++ right := by
  have ht : tree table 15 [true] ≠ none := by rw [tree_checked]; simp
  obtain ⟨row,hr,hx⟩ := tree_sound ht tail hl
  exact ⟨row,hr,List.all_eq_true.mp table_valid row hr,hx⟩


/-- EFFFFEFEEFFEFFF has no occurrence. This is about unrestricted strings,
not the realizability of this itinerary by a particular rational. -/
theorem coverage_sharp : ∃ tail : List Bool, tail.length = 14 ∧ ¬Occurs table (true::tail) := by
  let w : List Bool := [true,false,false,false,false,true,false,true,true,false,false,true,false,false,false]
  have ht : w.tails.all (fun s => table.all (fun r => !(r.1.isPrefixOf s))) = true := by
    decide +kernel
  refine ⟨w.tail,rfl,?_⟩
  change ¬Occurs table w
  rintro ⟨row,hr,left,right,he⟩
  have hs : row.1++right ∈ w.tails := (List.mem_tails _ _).mpr
    ⟨left,by rw [he,List.append_assoc]⟩
  have hh := List.all_eq_true.mp (List.all_eq_true.mp ht _ hs) _ hr
  have h₁ : row.1.isPrefixOf (row.1++right) = true := List.isPrefixOf_iff_prefix.mpr ⟨right,rfl⟩
  simp [h₁] at hh

end WittCarryAtlas.Ratios.Descent
