import WittCarryAtlas.Descent16.Forward

/-! The coefficient where the two expansions first separate. -/
namespace WittCarryAtlas.Companion16
open Descent16

theorem square_diff (j y : Series) :
    sub (sq j) (sq y) = plus (mul (sub j y) j) (mul y (sub j y)) := by
  have term : ∀ a b c d : F, a*b-c*d = (a-c)*b+c*(b-d) := by decide
  have add : ∀ a b c d : F, (a+b)-(c+d) = (a-c)+(b-d) := by decide
  have perm : ∀ a b c d : F, (a+b)+(c+d) = (a+c)+(b+d) := by decide
  have h (n k : Nat) :
      partialSum j j n k - partialSum y y n k =
        partialSum (sub j y) j n k + partialSum y (sub j y) n k := by
    induction k with
    | zero => exact term (j 0) (j n) (y 0) (y n)
    | succ k ih =>
      simp only [partialSum]
      rw [add,ih,term,perm]
      rfl
  exact funext fun n => h n n

variable {a f x j u : Series} {m : Nat}

theorem gap (h : Stem a f m) (w : Window a f x j u m) :
    Head (scale (f (2*m)) (sub (sq j) (sq (cube x)))) (7*m) (a m) := by
  have hp := h.pos
  have hx : Head x m (a m) := by
    rw [w.zero]
    exact h.first.head.perturb (fun i hi => h.second.1 i (by omega))
  have ha := (h.first.head.mul h.second.head).mul hx
  rw [show m+2*m+m = 4*m by omega] at ha
  have he := ha.transfer w.defect
  have hj : Head j (3*m) (a m) := by
    apply hx.cube.transfer
    intro i hi
    have hh := he.1 i (by omega)
    exact (show ∀ r s : F, r-s = 0 → s = r by decide) _ _ hh
  have hd : Head (sub j (cube x)) (4*m) (-(a m*f (2*m)*a m)) := by
    have rev (i : Nat) : sub j (cube x) i = -(sub (cube x) j i) :=
      (show ∀ r s : F, r-s = -(s-r) by decide) _ _
    exact ⟨fun i hi => by rw [rev,he.1 i hi]; decide,by rw [rev,he.2]⟩
  have l := hd.mul hj
  have r := hx.cube.mul hd
  rw [show 4*m+3*m = 7*m by omega] at l
  rw [show 3*m+4*m = 7*m by omega] at r
  have main := (l.plus r).scale (f (2*m))
  have alg : ∀ c b : F, c ≠ 0 → b ≠ 0 →
      b*((-(c*b*c))*c+c*(-(c*b*c))) = c := by decide
  rw [alg _ _ h.first.2 h.second.2] at main
  rw [square_diff]
  exact main

/-- P is the equal-order sibling, D the descending response, G the sibling after zero. -/
structure Branches (j x D P G : Series) (m : Nat) (b : F) : Prop where
  repeatDiff : Approx (sub P D) (scale b (sq j)) (7*m)
  zeroStep : Approx (sub G P) (scale (-b) (sq (cube x))) (7*m)

theorem signed {D P G : Series} (h : Stem a f m) (w : Window a f x j u m)
    (br : Branches j x D P G m (f (2*m))) :
    Head (sub G D) (7*m) (a m) := by
  apply (gap h w).transfer
  intro i hi
  have alg : ∀ g d p b r s : F, p-d = b*r → g-p = (-b)*s → g-d = b*(r-s) := by
    decide
  exact alg (G i) (D i) (P i) (f (2*m)) (sq j i) (sq (cube x) i)
    (br.repeatDiff i hi) (br.zeroStep i hi)

end WittCarryAtlas.Companion16
