import Std

/-! RR18. Moving omissions on parallel ternary lines at fixed first moments.
Use the RR17 conventions with a standalone Std replay. -/
namespace WittCarryAtlas.RR18

abbrev T := Fin 3
abbrev Weights := T → T

def sum (w f : Weights) : T := w 0 * f 0 + w 1 * f 1 + w 2 * f 2
def mass (w : Weights) : T := w 0 + w 1 + w 2
def first (w : Weights) : T := sum w id

/-- The zero-mass row of first moment m omitting parameter r. -/
def pair (m r u : T) : T := (r-u)*m

theorem pair_data : ∀ m r : T,
    mass (pair m r) = 0 ∧ first (pair m r) = m ∧ pair m r r = 0 := by decide

theorem unique (w : Weights) (r : T) (zero : mass w = 0) (miss : w r = 0) :
    w = pair (first w) r := by
  have recover : ∀ x y z r : T, x+y+z = 0 →
      (if r=0 then x else if r=1 then y else z) = 0 →
      ∀ u : T, (if u=0 then x else if u=1 then y else z) =
        (r-u)*(x*0+y*1+z*2) := by decide +kernel
  have eval (t : T) : (if t=0 then w 0 else if t=1 then w 1 else w 2) = w t := by
    have cases3 : ∀ i : T, i=0 ∨ i=1 ∨ i=2 := by decide
    rcases cases3 t with h|h|h <;> subst t <;> rfl
  funext u
  have h := recover (w 0) (w 1) (w 2) r zero ((eval r).trans miss) u
  rw [eval] at h
  exact h

theorem shift : ∀ m r s u : T, pair m s u - pair m r u = (s-r)*m := by decide

/-- Three affine factors with slopes fixed along the parallel family. -/
structure Factors where
  a : T
  b : T
  c : T

def cubic (p d : Factors) (u : T) : T :=
  (p.a+d.a*u)*(p.b+d.b*u)*(p.c+d.c*u)

def quadratic (p d : Factors) : T :=
  d.a*d.b*p.c + d.a*p.b*d.c + p.a*d.b*d.c

set_option maxHeartbeats 3000000 in
theorem full_line (p d : Factors) :
    cubic p d 0 + cubic p d 1 + cubic p d 2 = -quadratic p d := by
  obtain ⟨a,b,c⟩ := p
  obtain ⟨i,j,k⟩ := d
  exact (show ∀ a b c i j k : T,
      cubic ⟨a,b,c⟩ ⟨i,j,k⟩ 0 + cubic ⟨a,b,c⟩ ⟨i,j,k⟩ 1 +
      cubic ⟨a,b,c⟩ ⟨i,j,k⟩ 2 = -quadratic ⟨a,b,c⟩ ⟨i,j,k⟩
    by decide +kernel) a b c i j k

theorem effect (m r s : T) (p d : Factors) :
    sum (pair m s) (cubic p d) - sum (pair m r) (cubic p d) =
      -((s-r)*m*quadratic p d) := by
  have diff : ∀ m r s x y z : T,
      (pair m s 0*x + pair m s 1*y + pair m s 2*z) -
      (pair m r 0*x + pair m r 1*y + pair m r 2*z) =
      (s-r)*m*(x+y+z) := by decide +kernel
  have neg : ∀ x y : T, x*(-y) = -(x*y) := by decide
  unfold sum
  rw [diff, full_line, neg]

structure Move where
  m : T
  old : T
  new : T
  p : Factors

def total (d : Factors) (choice : Move → T) : List Move → T
  | [] => 0
  | l :: ls => sum (pair l.m (choice l)) (cubic l.p d) + total d choice ls

def correction (d : Factors) : List Move → T
  | [] => 0
  | l :: ls => (l.new-l.old)*l.m*quadratic l.p d + correction d ls

theorem difference (d : Factors) (ls : List Move) :
    total d Move.new ls - total d Move.old ls = -correction d ls := by
  induction ls with
  | nil => rfl
  | cons l ls ih =>
    have split : ∀ x y a b : T, (x+y)-(a+b) = (x-a)+(y-b) := by decide
    have neg : ∀ x y : T, -x + -y = -(x+y) := by decide
    simp only [total, correction, split, effect, ih, neg]

theorem compatible (d : Factors) (ls : List Move) :
    total d Move.new ls = total d Move.old ls ↔ correction d ls = 0 := by
  have eq : ∀ x y z : T, x-y = -z → (x=y ↔ z=0) := by decide
  exact eq _ _ _ (difference d ls)

end WittCarryAtlas.RR18
