import Planes

namespace Chapter14.Planes

def lineSum (l : List Form) := (l.map L).sum
def planeSum (l : List Form) := (l.map H).sum
def good (l : List Form) := (l.filter fun t => !singular t).length
def zeros (l : List Form) := (l.filter zero).length

theorem totals (l : List Form) :
    lineSum l + 4 * good l = 4 * l.length + 36 * zeros l ∧
    27 * lineSum l + 480 * l.length = 12 * planeSum l := by
  unfold lineSum planeSum good zeros
  induction l with
  | nil => decide
  | cons t l ih =>
    obtain ⟨h, h'⟩ := identities t.a t.b t.c t.d t.e t.f
    change L t = 4 * (singular t).toNat + 36 * (zero t).toNat at h
    change 27 * L t + 480 = 12 * H t at h'
    cases s : singular t <;> cases z : zero t <;>
      simp [s,z] at h ⊢ <;> omega

theorem threshold (l : List Form) :
    (lineSum l < 4*l.length ↔ planeSum l < 49*l.length) ∧
    (lineSum l < 4*l.length ↔ 9 * zeros l < good l) := by
  have := totals l
  omega

def normal : Form := ⟨1,1,1,1,2,1⟩
def slice (s : K) := forms.filter fun t => dot t normal == s

-- In a five-entry fiber, c is the missing coefficient, b the known partial dot product.
theorem fiber : ∀ c b s : K, c ≠ 0 →
    (digits.filter fun x => b + c*x == s).length = 1 := by decide

theorem full_support : plane normal = true ∧
    [normal.a,normal.b,normal.c,normal.d,normal.e,normal.f].all (· != 0) = true := by decide

set_option maxRecDepth 8192
set_option maxHeartbeats 10000000

theorem slice_totals :
    (slice 0).length = 243 ∧ (slice 1).length = 243 ∧
    ((slice 0).map predicted).sum = 432 ∧ ((slice 1).map predicted).sum = 324 ∧
    zeros (slice 0) = 1 ∧ zeros (slice 1) = 0 := by decide

theorem predicted_sum (l : List Form) : lineSum l = (l.map predicted).sum := by
  unfold lineSum
  congr 1
  exact List.map_congr_left fun t _ => (identities t.a t.b t.c t.d t.e t.f).1

def mixedSum (s : K) := 15 * lineSum (slice s) + 243 * L ⟨0,0,0,0,0,0⟩

theorem mixed_formula (s : K) (n : Nat) (h : ((slice s).map predicted).sum = n) :
    mixedSum s = 15*n + 243*40 := by
  have z : L ⟨0,0,0,0,0,0⟩ = 40 := (identities 0 0 0 0 0 0).1
  unfold mixedSum
  rw [predicted_sum, h, z]

theorem mixed_totals : mixedSum 0 = 15*432 + 243*40 ∧ mixedSum 1 = 15*324 + 243*40 :=
  ⟨mixed_formula 0 432 slice_totals.2.2.1, mixed_formula 1 324 slice_totals.2.2.2.1⟩

theorem means :
    6 * (15*432 + 243*40) = 25 * (16*243) ∧
    4 * (15*324 + 243*40) = 15 * (16*243) ∧
    15*324 + 243*40 < 4 * (16*243) ∧ 4 * (16*243) < 15*432 + 243*40 := by decide

#print axioms totals
#print axioms threshold
#print axioms fiber
#print axioms full_support
#print axioms slice_totals
#print axioms mixed_totals
#print axioms means
end Chapter14.Planes
