import Plane

namespace Chapter14.Kernel
open Incidence

abbrev I := Fin 8
abbrev Hidden := I → F
abbrev Row := F × F × F × F

/-- GP rows after the four observed zero rows. -/
def raw : I → Row
  | 0 => (2,2,0,2)
  | 1 => (1,0,1,1)
  | 2 => (0,2,2,2)
  | 3 => (2,0,0,0)
  | 4 => (0,1,0,0)
  | 5 => (0,0,2,0)
  | 6 => (0,0,0,1)
  | 7 => (0,0,0,0)

def sign : I → F
  | 0 | 2 | 3 | 5 => 2
  | _ => 1

def change (w : Hidden) : Hidden := fun i => sign i * w i

def sumColumn (w : Hidden) (f : Row → F) :=
  w 0 * f (raw 0) + w 1 * f (raw 1) + w 2 * f (raw 2) + w 3 * f (raw 3) +
  w 4 * f (raw 4) + w 5 * f (raw 5) + w 6 * f (raw 6) + w 7 * f (raw 7)

def kernel (w : Hidden) :=
  sumColumn w (·.1) = 0 ∧ sumColumn w (·.2.1) = 0 ∧
  sumColumn w (·.2.2.1) = 0 ∧ sumColumn w (·.2.2.2) = 0

theorem involution (w : Hidden) : change (change w) = w := by
  have h : ∀ i : I, ∀ x : F, sign i * (sign i * x) = x := by decide
  funext i
  exact h _ _

theorem normalized (w : Hidden) :
    kernel (change w) ↔
      w 3 = 0-w 0-w 1 ∧ w 4 = 0-w 0-w 2 ∧ w 5 = 0-w 1-w 2 ∧
      w 6 = 0-w 0-w 1-w 2 := by
  simp only [kernel, sumColumn, raw, change, sign]
  grind -lia -linarith only

def param (x y z u : F) : Hidden
  | 0 => x
  | 1 => y
  | 2 => z
  | 3 => 0-x-y
  | 4 => 0-x-z
  | 5 => 0-y-z
  | 6 => 0-x-y-z
  | 7 => u

theorem member (x y z u : F) : kernel (change (param x y z u)) :=
  (normalized _).mpr ⟨rfl,rfl,rfl,rfl⟩

theorem recover (w : Hidden) : kernel w ↔
    let v := change w
    w = change (param (v 0) (v 1) (v 2) (v 7)) := by
  dsimp only
  constructor
  · intro h
    have eq : kernel (change (change w)) := by rw [involution]; exact h
    obtain ⟨h3,h4,h5,h6⟩ := (normalized _).mp eq
    have hp : change w = param (change w 0) (change w 1) (change w 2) (change w 7) := by
      funext i
      match i with
      | 0 | 1 | 2 | 7 => rfl
      | 3 => exact h3
      | 4 => exact h4
      | 5 => exact h5
      | 6 => exact h6
    exact (involution w).symm.trans (congrArg change hp)
  · intro eq
    rw [eq]
    exact member _ _ _ _

def dot (p : V) (x y z : F) := p.1*x + p.2.1*y + p.2.2*z

theorem forms (x y z u : F) :
    let v := param x y z u
    [v 0,v 1,v 2,0-v 3,0-v 4,0-v 5,0-v 6] = seven.map (fun p => dot p x y z) ∧
    v 7 = u := by
  simp only [param, seven, List.map, List.cons.injEq, dot]
  grind -lia -linarith only

def testVec (i : Fin 4) : Hidden :=
  change (param (if i = 0 then 1 else 0) (if i = 1 then 1 else 0)
    (if i = 2 then 1 else 0) (if i = 3 then 1 else 0))

/-- For every pair of hidden coordinates some two parameter vectors
    have a nonzero projected 2-by-2 minor in the original GP signs. -/
theorem separate : ∀ i j : I, i ≠ j → ∃ p q : Fin 4,
    testVec p i * testVec q j ≠ testVec p j * testVec q i := by decide

/-- Vanishing of all 2-by-2 minors on the omitted set O. -/
def projection (O : I → Prop) := ∀ v w, kernel v → kernel w →
  ∀ i j, O i → O j → v i * w j = v j * w i

theorem fixed_test (O : I → Prop) :
    projection O ↔ ∀ i j, O i → O j → i = j := by
  constructor
  · intro h i j hi hj
    apply Classical.byContradiction
    intro ne
    obtain ⟨p,q,hpq⟩ := separate i j ne
    exact hpq (h (testVec p) (testVec q) (member _ _ _ _) (member _ _ _ _) i j hi hj)
  · intro h v w _ _ i j hi hj
    rw [h i j hi hj]

theorem omitted_count (O : List I) (nd : O.Nodup) :
    projection (fun i => i ∈ O) ↔ O.length ≤ 1 := by
  rw [fixed_test]
  match O with
  | [] => simp
  | [_] => simp
  | i :: j :: tail =>
    have ne : i ≠ j := by
      intro eq
      exact (List.nodup_cons.mp nd).1 (by simp [eq])
    constructor
    · intro h
      exact absurd (h i j (by simp) (by simp)) ne
    · simp

theorem leave_one (i : I) : projection (fun j => j ∈ [i]) :=
  (omitted_count [i] (by simp)).mpr (by simp)

#print axioms involution
#print axioms normalized
#print axioms member
#print axioms recover
#print axioms forms
#print axioms separate
#print axioms fixed_test
#print axioms omitted_count
#print axioms leave_one

end Chapter14.Kernel
