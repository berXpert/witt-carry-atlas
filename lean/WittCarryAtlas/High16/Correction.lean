import WittCarryAtlas.Companion16.Signed

/-! Cancellation of the divided ninth power and the fifth-power correction. -/
namespace WittCarryAtlas.High16
open Descent16

def fourth (x : Series) := sq (sq x)
def fifth (x : Series) := mul (fourth x) x
def tenth (x : Series) := sq (fifth x)

variable {a f x j u S H R : Series} {r : Nat} {b : F}

theorem pow4 {c : F} (h : Head S r c) (hc : c ≠ 0) : Head (fourth S) (4*r) 1 := by
  have e := h.sq.sq
  rw [show 2*(2*r) = 4*r by omega,
    (show ∀ z : F, z ≠ 0 → z*z*(z*z) = 1 by decide) c hc] at e
  exact e

theorem pow5 {c : F} (h : Head S r c) (hc : c ≠ 0) : Head (fifth S) (5*r) c := by
  have e := (pow4 h hc).mul h
  rw [show 4*r+r = 5*r by omega,(show ∀ z : F, 1*z = z by decide) c] at e
  exact e

theorem shift (h : Stem a f r) (w : Window a f x j u r)
    (hs : S = sub j (scale b (sq x))) :
    Head x r (a r) ∧ Head S (2*r) (-b) := by
  have hp := h.pos
  have hx : Head x r (a r) := by
    rw [w.zero]
    exact h.first.head.perturb (fun i hi => h.second.1 i (by omega))
  have ha := (h.first.head.mul h.second.head).mul hx
  rw [show r+2*r+r = 4*r by omega] at ha
  have he := ha.transfer w.defect
  have hj : Head j (2*r) 0 := by
    have hj0 (i : Nat) (hi : i ≤ 2*r) : j i = 0 := by
      have e := he.1 i (by omega)
      rw [sub,hx.cube.1 i (by omega)] at e
      exact (show ∀ z : F, 0-z = 0 → z = 0 by decide) _ e
    exact ⟨fun i hi => hj0 i (by omega),hj0 _ (by omega)⟩
  have hS := hj.sub (hx.sq.scale b)
  rw [(show ∀ z c : F, z ≠ 0 → 0-c*(z*z) = -c by decide) _ _ h.first.2] at hS
  exact ⟨hx,hs.symm ▸ hS⟩

/-- The integer numerator is divisible by nine whenever X⁹ and a⁹ agree mod nine. -/
theorem ninth (A X : Int) (h : X % 9 = A % 9) :
    (A + 520757*X) % 9 = 0 ∧ ((A + 520757*X)/3) % 3 = 0 := by omega

/-- Coefficient data from the integral lift through 10r. -/
def Scalar (R x : Series) (r : Nat) (b : F) :=
  ∀ i ≤ 10*r, ∃ A X : Int, X % 9 = A % 9 ∧
    (R i).val = (((scale b (tenth x) i).val : Int) - (A+520757*X)/3) % 3

theorem residue (hr : Scalar R x r b) :
    Approx R (scale b (tenth x)) (10*r) := by
  intro i hi
  obtain ⟨A,X,h,e⟩ := hr i hi
  have z := (ninth A X h).2
  apply Fin.ext
  omega

theorem cancel {c : F} (hx : Head x r c) (hc : c ≠ 0)
    (hs : Head S (2*r) (-b)) (hb : b ≠ 0) (hr : Scalar R x r b) :
    Head R (10*r) b ∧ High (plus R (fifth S)) (10*r) := by
  have he := (pow5 hx hc).sq.scale b
  rw [show 2*(5*r) = 10*r by omega,
    (show ∀ z y : F, z ≠ 0 → y*(z*z) = y by decide) _ _ hc] at he
  have hd := he.transfer (residue hr)
  have ht := pow5 hs ((show ∀ z : F, z ≠ 0 → -z ≠ 0 by decide) b hb)
  rw [show 5*(2*r) = 10*r by omega] at ht
  refine ⟨hd,?_⟩
  intro i hi
  have q := hd.plus ht
  by_cases e : i = 10*r
  · rw [e,q.2]
    exact (show ∀ z : F, z + -z = 0 by decide) _
  · exact q.1 _ (by omega)

end WittCarryAtlas.High16
