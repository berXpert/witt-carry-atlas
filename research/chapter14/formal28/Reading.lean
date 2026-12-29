import Planes

namespace Chapter14.Reading
open Chapter14.Planes

set_option maxRecDepth 16384
set_option maxHeartbeats 30000000

-- The prefix fixes the linear reading on the last column.
def prefixZero (t : Form) := t.a == 0 && t.b == 0 && t.d == 0
def last (a b d c e f : K) := d*c + (0-b)*e + a*f
def accepts (t : Form) :=
  if prefixZero t then false else last t.a t.b t.d t.c t.e t.f != 0

def prescribed (t : Form) := t.a != 0 && t.b == 0 && t.d == 0 && t.f != 0

theorem homogeneous (a b d : K) :
    ∀ k c e f : K, last a b d (k*c) (k*e) (k*f) = k * last a b d c e f := by
  revert a b d
  decide

theorem additive (a b d c e f i j k : K) :
    last a b d (c+i) (e+j) (f+k) = last a b d c e f + last a b d i j k := by
  have dist : ∀ x y z : K, x*(y+z) = x*y+x*z := by decide
  have shuffle : ∀ p q r s t u : K, (p+s)+(q+t)+(r+u) = (p+q+r)+(s+t+u) := by decide
  unfold last
  rw [dist, dist, dist, shuffle]

theorem radical : ∀ a b d x y z : K,
    (a ≠ 0 ∨ b ≠ 0 ∨ d ≠ 0) →
    ((a*y + b*z = 0 ∧ d*z = a*x ∧ b*x + d*y = 0) ↔
      ∃ k : K, x = k*d ∧ y = k*(0-b) ∧ z = k*a) := by decide

theorem adaptive : ∀ a b c d e f : K, let t := Form.mk a b c d e f
    last a b d c e f = pf t ∧ accepts t = (!singular t) ∧
    (prescribed t → accepts t) := by decide

theorem counts :
    forms.length = 729 ∧ (forms.filter prefixZero).length = 27 ∧
    (forms.filter prescribed).length = 36 ∧ (forms.filter accepts).length = 468 ∧
    (forms.filter accepts).length = 13 * (forms.filter prescribed).length := by decide

-- A two-term Pfaffian is nonzero exactly when its signed terms agree.
def activeCount (x y z : K) := (x != 0).toNat + (y != 0).toNat + (z != 0).toNat
def agree (x y z : K) := (x != 0 && x == y) || (x != 0 && x == z) || (y != 0 && y == z)
theorem comparison : ∀ a b c d e f : K,
    let x := a*f
    let y := 0-b*e
    let z := c*d
    activeCount x y z = 2 → accepts ⟨a,b,c,d,e,f⟩ = agree x y z := by decide

-- Retain one missing edge. If the missing edges are disjoint,
-- only the opposite edge can also be missing.
def holes (t : Form) :=
  [(t.a == 0 || t.f == 0), (t.b == 0 || t.e == 0), (t.c == 0 || t.d == 0)]

theorem retained : ∀ a b c d e f : K, let t := Form.mk a b c d e f
    (holes t).count true = 1 →
      activeCount (a*f) (0-b*e) (c*d) = 2 ∧
      accepts t = agree (a*f) (0-b*e) (c*d) := by decide

-- Complete quartet. The ordered signed terms (x,y,z) are freely realizable.
def complete (x y z : K) : Form := ⟨1,1,1,z,0-y,x⟩
theorem completeCase : ∀ x y z : K, x ≠ 0 → y ≠ 0 → z ≠ 0 →
    let t := complete x y z
    t.a*t.f = x ∧ 0-t.b*t.e = y ∧ t.c*t.d = z ∧
    accepts t = (!(x == y && x == z)) := by decide

-- No first comparison alone can separate these cases.
theorem firstComparison :
    accepts (complete 1 1 1) = false ∧
    accepts (complete 1 1 2) = true ∧
    accepts (complete 1 2 1) = true ∧
    accepts (complete 2 1 1) = true := by decide

-- Four residual primes. Move the eligible A and B deletions to positions
-- one and two. On vertices three and four, tags 0,1,2 mean inactive,A,B.
def bit (i j : K) : K := if i == j then 1 else 0
def sections (t : Form) (i j : K) :=
  kernel t ⟨1,0,bit i 1,bit j 1⟩ && kernel t ⟨0,1,bit i 2,bit j 2⟩

theorem fourTail : ∀ a b c d e f i j : K, let t := Form.mk a b c d e f
    sections t i j →
      zero t = (f == 0) ∧ singular t ∧
      a = f * (bit i 1 * bit j 2 - bit j 1 * bit i 2) ∧
      b = f * bit j 1 ∧ c = 0 - f * bit i 1 ∧
      d = f * bit j 2 ∧ e = 0 - f * bit i 2 := by decide

theorem tailExamples : ∀ i j f : K,
    sections ⟨f * (bit i 1 * bit j 2 - bit j 1 * bit i 2),
       f * bit j 1, 0 - f * bit i 1, f * bit j 2, 0 - f * bit i 2, f⟩ i j := by decide

theorem correctedPlane : ∀ f : K, f ≠ 0 ↔
    ∀ x y : K, f*y = 0 → f*x = 0 → x = 0 ∧ y = 0 := by decide

#print axioms homogeneous
#print axioms additive
#print axioms retained
#print axioms radical
#print axioms adaptive
#print axioms counts
#print axioms comparison
#print axioms completeCase
#print axioms firstComparison
#print axioms fourTail
#print axioms tailExamples
#print axioms correctedPlane
end Chapter14.Reading
