import Entries

namespace Chapter14.FinalRow

def zero : Vec := fun _ => 0
def mul (a : F) (x : Vec) : Vec := fun i => a*x i
def dot (v x : Vec) :=
  v 0*x 0 + v 1*x 1 + v 2*x 2 + v 3*x 3 + v 4*x 4 +
  v 5*x 5 + v 6*x 6 + v 7*x 7 + v 8*x 8 + v 9*x 9 +
  v 10*x 10 + v 11*x 11 + v 12*x 12 + v 13*x 13 + v 14*x 14 +
  v 15*x 15 + v 16*x 16 + v 17*x 17 + v 18*x 18

theorem shared : ∀ i : Fin 19, i.val < 8 →
    original i = 0 ∧ miss i = 0 ∧ hit i = 0 := by decide

theorem pairings : dot original z = 0 ∧ dot miss z = 0 ∧ dot hit z = 2 := by decide

theorem witness : lead z = zero ∧ z ≠ zero := by
  constructor
  · exact funext (show ∀ i, lead z i = zero i by decide)
  · exact fun eq => absurd (congrFun eq 18) (by decide)

set_option maxHeartbeats 3000000 in
theorem kernel (x : Vec) (h : lead x = zero) : x = mul (x 18) z := by
  have rows : ∀ i, lead x i = 0 := fun i => congrFun h i
  have r0 := rows 0
  have r1 := rows 1
  have r2 := rows 2
  have r3 := rows 3
  have r4 := rows 4
  have r5 := rows 5
  have r6 := rows 6
  have r7 := rows 7
  have r8 := rows 8
  have r9 := rows 9
  have r10 := rows 10
  have r11 := rows 11
  have r12 := rows 12
  have r13 := rows 13
  have r14 := rows 14
  have r15 := rows 15
  have r16 := rows 16
  have r17 := rows 17
  simp only [lead] at r0 r1 r2 r3 r4 r5 r6 r7 r8 r9 r10 r11 r12 r13 r14 r15 r16 r17
  funext i
  have all : ∀ j : Fin 19, j = 0 ∨ j = 1 ∨ j = 2 ∨ j = 3 ∨ j = 4 ∨ j = 5 ∨ j = 6 ∨ j = 7 ∨ j = 8 ∨ j = 9 ∨ j = 10 ∨ j = 11 ∨ j = 12 ∨ j = 13 ∨ j = 14 ∨ j = 15 ∨ j = 16 ∨ j = 17 ∨ j = 18 := by decide
  rcases all i with rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl <;>
    simp only [mul, z] <;> grind -lia -linarith only

/-- Independence of the first nineteen columns after appending the row. -/
def independent (v : Vec) := ∀ x, lead x = zero → dot v x = 0 → x = zero

theorem criterion (v : Vec) : independent v ↔ dot v z ≠ 0 := by
  constructor
  · exact fun ind hz => witness.2 (ind z witness.1 hz)
  · intro nz x hx eq
    have h : dot v (mul (x 18) z) = x 18 * dot v z := by
      simp only [dot, mul]
      grind -lia -linarith only
    rw [kernel x hx, h] at eq
    have cancel : ∀ a b : F, a*b = 0 → b ≠ 0 → a = 0 := by decide
    have a := cancel _ _ eq nz
    rw [kernel x hx, a]
    funext i
    simp only [mul, zero]
    grind -lia -linarith only

theorem decisions : ¬ independent original ∧ ¬ independent miss ∧ independent hit := by
  rw [criterion, criterion, criterion]
  decide

/-- The even-rank input and column-rank comparison are external. -/
theorem rank (v : Vec) (s : Nat) (lo : 18 ≤ s) (hi : s ≤ 20) (even : s % 2 = 0)
    (lower : independent v → 19 ≤ s) (failure : ¬ independent v → s < 20) :
    s = if dot v z = 0 then 18 else 20 := by
  split
  · rename_i hz
    have := failure (fun h => (criterion v).mp h hz)
    omega
  · rename_i hn
    have := lower ((criterion v).mpr hn)
    omega

#print axioms shared
#print axioms pairings
#print axioms witness
#print axioms kernel
#print axioms criterion
#print axioms decisions
#print axioms rank

end Chapter14.FinalRow
