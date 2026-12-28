import Pair

namespace Chapter14.Scaling
open FixedPair

def units (r : Four) := Units r.1 ∧ Units r.2
def diag (r x : Four) : Four := (scale r.1 x.1, scale r.2 x.2)
def change (r c : Four) (M : Four → Four) (x : Four) := diag r (M (diag c x))

private theorem square : ∀ x : F, x ≠ 0 → x*x = 1 := by decide

theorem undo {r : Four} (hr : units r) (x : Four) : diag r (diag r x) = x := by
  have h : ∀ a b : F, a ≠ 0 → a*(a*b) = b := by decide
  exact Prod.ext (Prod.ext (h _ _ hr.1.1) (h _ _ hr.1.2))
    (Prod.ext (h _ _ hr.2.1) (h _ _ hr.2.2))

theorem injectivity {r c : Four} (hr : units r) (hc : units c) (M : Four → Four) :
    Injective (change r c M) ↔ Injective M := by
  constructor
  · intro inj x y eq
    have h := inj (diag c x) (diag c y) (by simp only [change, undo hc, eq])
    simpa only [undo hc] using congrArg (diag c) h
  · intro inj x y eq
    have h := congrArg (diag r) eq
    simp only [change, undo hr] at h
    simpa only [undo hc] using congrArg (diag c) (inj _ _ h)

-- In trits every nonzero pivot equals its own reciprocal.
def e1 : Four := ((1,0),(0,0))
def e2 : Four := ((0,1),(0,0))
def e3 : Four := ((0,0),(1,0))
def corrected (M : Four → Four) : F :=
  (M e3).2.2 - (M e3).1.2 * (M e1).1.2 * (M e1).2.2 -
    (M e3).1.1 * (M e2).1.1 * (M e2).2.2

def mul (k : F) (x : Four) : Four := diag ((k,k),(k,k)) x
def Homogeneous (M : Four → Four) := ∀ k x, M (mul k x) = mul k (M x)

theorem covariance {r c : Four} (hr : units r) (hc : units c)
    {M : Four → Four} (lin : Homogeneous M) :
    corrected (change r c M) = r.2.2 * c.2.1 * corrected M := by
  have d1 : diag c e1 = mul c.1.1 e1 := by
    apply Prod.ext <;> apply Prod.ext <;> simp only [mul, diag, scale, e1] <;> grind -lia -linarith only
  have d2 : diag c e2 = mul c.1.2 e2 := by
    apply Prod.ext <;> apply Prod.ext <;> simp only [mul, diag, scale, e2] <;> grind -lia -linarith only
  have d3 : diag c e3 = mul c.2.1 e3 := by
    apply Prod.ext <;> apply Prod.ext <;> simp only [mul, diag, scale, e3] <;> grind -lia -linarith only
  have h1 := square _ hr.1.1
  have h2 := square _ hr.1.2
  have h3 := square _ hc.1.1
  have h4 := square _ hc.1.2
  unfold Homogeneous at lin
  simp only [corrected, change, d1, d2, d3, lin]
  simp only [mul, diag, scale]
  grind -lia -linarith only

theorem invariant {r c : Four} (hr : units r) (hc : units c)
    {M : Four → Four} (lin : Homogeneous M) :
    corrected (change r c M) ≠ 0 ↔ corrected M ≠ 0 := by
  rw [covariance hr hc lin]
  have h : ∀ a b z : F, a ≠ 0 → b ≠ 0 → (a*b*z ≠ 0 ↔ z ≠ 0) := by decide
  exact h _ _ _ hr.2.2 hc.2.1

theorem sign (a b c d e : F) :
    corrected (block a b c d e) = 0 - schur a b c d e := by
  simp only [corrected, e1, e2, e3, block, schur]
  grind -lia -linarith only

theorem bridge {r c : Four} (hr : units r) (hc : units c) (a b g d e : F) :
    Injective (change r c (block a b g d e)) ↔ corrected (change r c (block a b g d e)) ≠ 0 := by
  have lin : Homogeneous (block a b g d e) := by
    intro k x
    apply Prod.ext <;> apply Prod.ext <;>
      simp only [block, mul, diag, scale] <;> grind -lia -linarith only
  rw [injectivity hr hc, invariant hr hc lin, criterion, sign]
  exact (show ∀ x : F, x ≠ 0 ↔ 0-x ≠ 0 by decide) _

-- Four retained GP rows in order 11,23,b,c at k=30.
def success (x : Four) : Four :=
  let ((p,q),(b,c)) := x
  ((q+b+2*c,2*p+2*c),(p,2*p+2*q))

def cancellation (x : Four) : Four :=
  let ((p,q),(b,c)) := x
  ((q+2*b+c,2*p+b+c),(2*p+q+2*c,2*p+2*q+2*b))

def ones : Four := ((1,1),(1,1))

theorem success_test : (success e3).2.2 = 0 ∧ corrected success = 1 ∧ Injective success := by
  refine ⟨by decide, by decide, ?_⟩
  have eq : success = change ((1,1),(2,2)) ones (block 1 2 0 2 0) := by
    funext x
    apply Prod.ext <;> apply Prod.ext <;>
      simp only [success, change, diag, scale, ones, block] <;> grind -lia -linarith only
  rw [eq, bridge (by unfold units Units; decide) (by unfold units Units; decide)]
  decide

theorem cancellation_test :
    (cancellation e3).2.2 = 2 ∧ corrected cancellation = 0 ∧ ¬ Injective cancellation := by
  refine ⟨by decide, by decide, ?_⟩
  have eq : cancellation = change ((1,1),(2,1)) ones (block 2 1 1 1 1) := by
    funext x
    apply Prod.ext <;> apply Prod.ext <;>
      simp only [cancellation, change, diag, scale, ones, block] <;> grind -lia -linarith only
  rw [eq, bridge (by unfold units Units; decide) (by unfold units Units; decide)]
  decide

#print axioms covariance
#print axioms invariant
#print axioms bridge
#print axioms success_test
#print axioms cancellation_test

end Chapter14.Scaling
