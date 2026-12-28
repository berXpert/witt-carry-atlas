import Weighted

namespace Chapter14.Repeated
open Incidence Weighted

abbrev I := Fin 12
abbrev Hidden := I → F
abbrev Row := F × F × F × F × F × F × F × F

def raw : I → Row
  | 0 => (2,2,0,2,2,0,0,2)
  | 1 => (2,0,2,2,0,2,0,2)
  | 2 => (0,1,1,1,0,0,1,1)
  | 3 => (2,0,0,0,0,0,0,0)
  | 4 => (0,1,0,0,0,0,0,0)
  | 5 => (0,0,1,0,0,0,0,0)
  | 6 => (0,0,0,1,0,0,0,0)
  | 7 => (0,0,0,0,2,0,0,0)
  | 8 => (0,0,0,0,0,1,0,0)
  | 9 => (0,0,0,0,0,0,2,0)
  | 10 => (0,0,0,0,0,0,0,2)
  | 11 => (0,0,0,0,0,0,0,0)

def sign : I → F
  | 0 | 1 | 3 | 7 | 9 | 10 => 2
  | _ => 1

def change (w : Hidden) : Hidden := fun i => sign i * w i

def col (w : Hidden) (f : Row → F) :=
  w 0 * f (raw 0) + w 1 * f (raw 1) + w 2 * f (raw 2) + w 3 * f (raw 3) +
  w 4 * f (raw 4) + w 5 * f (raw 5) + w 6 * f (raw 6) + w 7 * f (raw 7) +
  w 8 * f (raw 8) + w 9 * f (raw 9) + w 10 * f (raw 10) + w 11 * f (raw 11)

def kernel (w : Hidden) :=
  col w (·.1) = 0 ∧ col w (·.2.1) = 0 ∧ col w (·.2.2.1) = 0 ∧
  col w (·.2.2.2.1) = 0 ∧ col w (·.2.2.2.2.1) = 0 ∧
  col w (·.2.2.2.2.2.1) = 0 ∧ col w (·.2.2.2.2.2.2.1) = 0 ∧
  col w (·.2.2.2.2.2.2.2) = 0

theorem undo (w : Hidden) : change (change w) = w := by
  have h : ∀ i : I, ∀ x : F, sign i * (sign i * x) = x := by decide
  funext i
  exact h _ _

def param (x y z u : F) : Hidden
  | 0 => x
  | 1 => y
  | 2 => z
  | 3 => 0-x-y
  | 4 => 0-x-z
  | 5 => 0-y-z
  | 6 | 10 => 0-x-y-z
  | 7 => 0-x
  | 8 => 0-y
  | 9 => 0-z
  | 11 => u

set_option maxHeartbeats 1500000 in
theorem normalized (w : Hidden) :
    kernel (change w) ↔ w = param (w 0) (w 1) (w 2) (w 11) := by
  constructor
  · intro h
    simp only [kernel, col, raw, change, sign] at h
    funext i
    match i with
    | 0 | 1 | 2 | 11 => rfl
    | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 => simp only [param]; grind -lia -linarith only
  · intro h
    rw [h]
    simp only [kernel, col, raw, change, sign, param]
    grind -lia -linarith only

def dot (p : V) (x y z : F) := p.1*x+p.2.1*y+p.2.2*z

theorem label_map (x y z u : F) :
    let v := param x y z u
    [v 0,v 1,v 2,0-v 3,0-v 4,0-v 5,0-v 6,0-v 7,0-v 8,0-v 9,0-v 10] =
      (labels false).map (fun q => dot q.2 x y z) ∧ v 11 = u := by
  decide +revert

def rep : I → I
  | 7 => 0
  | 8 => 1
  | 9 => 2
  | 10 => 6
  | i => i

def coeff : I → F
  | 7 | 10 => 2
  | _ => 1

theorem repeated (w : Hidden) (h : kernel w) (i : I) : w i = coeff i * w (rep i) := by
  have hw : kernel (change (change w)) := by rw [undo]; exact h
  have eq := (normalized _).mp hw
  have back := (undo w).symm.trans (congrArg change eq)
  rw [back]
  match i with
  | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 =>
    simp only [rep, coeff, change, sign, param]; grind -lia -linarith only

def test (i : Fin 4) :=
  change (param (if i=0 then 1 else 0) (if i=1 then 1 else 0)
    (if i=2 then 1 else 0) (if i=3 then 1 else 0))

theorem valid (i : Fin 4) : kernel (test i) := (normalized _).mpr rfl

set_option maxHeartbeats 1000000 in
theorem separate : ∀ i j : I, rep i ≠ rep j → ∃ p q : Fin 4,
    test p i * test q j ≠ test p j * test q i := by decide

def projection (O : I → Prop) := ∀ v w, kernel v → kernel w →
  ∀ i j, O i → O j → v i * w j = v j * w i

theorem fixed_test (O : I → Prop) :
    projection O ↔ ∀ i j, O i → O j → rep i = rep j := by
  constructor
  · intro h i j hi hj
    apply Classical.byContradiction
    intro ne
    obtain ⟨p,q,hpq⟩ := separate i j ne
    exact hpq (h _ _ (valid p) (valid q) i j hi hj)
  · intro h v w hv hw i j hi hj
    rw [repeated v hv i, repeated w hw j, repeated v hv j, repeated w hw i, h i j hi hj]
    grind -lia -linarith only

theorem at_most_two (O : List I) (nd : O.Nodup) (ok : projection (fun i => i ∈ O)) :
    O.length ≤ 2 := by
  have h := (fixed_test _).mp ok
  match O with
  | [] | [_] | [_,_] => simp
  | i :: j :: k :: tail =>
    have small : ∀ x y z : I, rep x = rep y → rep x = rep z → x = y ∨ x = z ∨ y = z := by decide
    have hij := h i j (by simp) (by simp)
    have hik := h i k (by simp) (by simp)
    simp only [List.nodup_cons, List.mem_cons] at nd
    have clash := small i j k hij hik
    grind

theorem leave_pair : projection (fun i => i = 0 ∨ i = 7) := by
  apply (fixed_test _).mpr
  intro i j hi hj
  rcases hi with rfl|rfl <;> rcases hj with rfl|rfl <;> rfl

#print axioms normalized
#print axioms label_map
#print axioms repeated
#print axioms separate
#print axioms fixed_test
#print axioms at_most_two
#print axioms leave_pair

end Chapter14.Repeated
