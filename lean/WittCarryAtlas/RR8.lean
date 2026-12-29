import Std

/-! Degree obstructions on the 36-point deep restriction. The realization
of every point by a substituted history is an external census result. -/
namespace WittCarryAtlas.RR8

abbrev T := Fin 3
abbrev Target := Bool → Bool → T → T → T
abbrev Test := Target → T

def unit (x : Bool) : T := if x then 2 else 1

def d : Target := fun x s u v => unit x * v - unit s * u
def mid : Target := fun x s u v => if d x s u v = 0 then 0 else 1
def last : Target := fun x s u v => if d x s u v = 0 then 1 else 0
def trit : Target := fun x s u v =>
  if d x s u v = 0 then 0 - unit x * unit s else d x s u v

def mon (a b c e : Nat) : Target :=
  fun x s u v => (unit x)^a * (unit s)^b * u^c * v^e

inductive Cubic : Target → Prop where
  | monomial (a b c e : Fin 4) (h : a.val+b.val+c.val+e.val ≤ 3) :
      Cubic (mon a.val b.val c.val e.val)
  | add {f g} : Cubic f → Cubic g → Cubic (fun x s u v => f x s u v + g x s u v)
  | scale {f} (t : T) : Cubic f → Cubic (fun x s u v => t * f x s u v)

structure Linear (r : Test) : Prop where
  add : ∀ f g, r (fun x s u v => f x s u v + g x s u v) = r f + r g
  scale : ∀ t f, r (fun x s u v => t * f x s u v) = t * r f

def plus (p q : Test) : Test := fun f => p f + q f
def diff (p q : Test) : Test := fun f => p f - q f

theorem Linear.plus {p q : Test} (hp : Linear p) (hq : Linear q) : Linear (RR8.plus p q) := by
  constructor
  · intro f g
    unfold RR8.plus
    rw [hp.add, hq.add]
    exact (by decide : ∀ a b c d : T, a+b+(c+d) = a+c+(b+d)) _ _ _ _
  · intro t f
    unfold RR8.plus
    rw [hp.scale, hq.scale]
    exact (by decide : ∀ a b c : T, a*b+a*c = a*(b+c)) _ _ _

theorem Linear.diff {p q : Test} (hp : Linear p) (hq : Linear q) : Linear (RR8.diff p q) := by
  constructor
  · intro f g
    unfold RR8.diff
    rw [hp.add, hq.add]
    exact (by decide : ∀ a b c d : T, a+b-(c+d) = a-c+(b-d)) _ _ _ _
  · intro t f
    unfold RR8.diff
    rw [hp.scale, hq.scale]
    exact (by decide : ∀ a b c : T, a*b-a*c = a*(b-c)) _ _ _

def site (x s : Bool) (u v : T) : Test := fun f => f x s u v
theorem atSite (x s : Bool) (u v : T) : Linear (site x s u v) :=
  ⟨fun _ _ => rfl, fun _ _ => rfl⟩

def signed (p : Bool → Bool → Test) : Test :=
  diff (diff (p false false) (p false true)) (diff (p true false) (p true true))

theorem signed_linear {p : Bool → Bool → Test} (hp : ∀ x s, Linear (p x s)) :
    Linear (signed p) :=
  ((hp false false).diff (hp false true)).diff ((hp true false).diff (hp true true))

/-- Weight x*s*u*v over four nonzero coordinates. -/
def box : Test := signed fun x s =>
  diff (diff (site x s 1 1) (site x s 1 2)) (diff (site x s 2 1) (site x s 2 2))

/-- Weight x*s, with v fixed at zero and u unrestricted. -/
def slice : Test := signed fun x s =>
  plus (plus (site x s 0 0) (site x s 1 0)) (site x s 2 0)

theorem box_linear : Linear box :=
  signed_linear fun x s =>
    ((atSite x s 1 1).diff (atSite x s 1 2)).diff ((atSite x s 2 1).diff (atSite x s 2 2))

theorem slice_linear : Linear slice :=
  signed_linear fun x s => ((atSite x s 0 0).plus (atSite x s 1 0)).plus (atSite x s 2 0)

theorem annihilate {f : Target} (h : Cubic f) : box f = 0 ∧ slice f = 0 := by
  induction h with
  | monomial a b c e he =>
    have test : ∀ i j k l : Fin 4, i.val+j.val+k.val+l.val ≤ 3 →
        box (mon i.val j.val k.val l.val) = 0 ∧ slice (mon i.val j.val k.val l.val) = 0 := by
      decide +kernel
    exact test a b c e he
  | add _ _ hf hg =>
    rw [box_linear.add, slice_linear.add, hf.1, hf.2, hg.1, hg.2]
    exact ⟨rfl,rfl⟩
  | scale t _ hf =>
    rw [box_linear.scale, slice_linear.scale, hf.1, hf.2]
    have hz := (by decide : ∀ a : T, a * 0 = 0) t
    exact ⟨hz,hz⟩

theorem values :
    (box mid = 1 ∧ slice mid = 0) ∧ (box last = 2 ∧ slice last = 0) ∧
    (box trit = 0 ∧ slice trit = 2) := by decide +kernel

theorem obstruction (a b c : T)
    (h : Cubic (fun x s u v => (a * mid x s u v + b * last x s u v) + c * trit x s u v)) :
    a = b ∧ c = 0 := by
  obtain ⟨hb,hs⟩ := annihilate h
  obtain ⟨⟨m,n⟩,⟨p,q⟩,⟨r,t⟩⟩ := values
  rw [box_linear.add, box_linear.add, box_linear.scale, box_linear.scale,
      box_linear.scale, m, p, r] at hb
  rw [slice_linear.add, slice_linear.add, slice_linear.scale, slice_linear.scale,
      slice_linear.scale, n, q, t] at hs
  have solve : ∀ i j k : T,
      i*1+j*2+k*0 = 0 → i*0+j*0+k*2 = 0 → i = j ∧ k = 0 := by decide
  exact solve a b c hb hs

theorem no_cubic : ¬ Cubic mid ∧ ¬ Cubic last ∧ ¬ Cubic trit := by
  obtain ⟨⟨m,_⟩,⟨p,_⟩,⟨_,t⟩⟩ := values
  exact ⟨fun h => (by decide : (1:T) ≠ 0) (m.symm.trans (annihilate h).1),
         fun h => (by decide : (2:T) ≠ 0) (p.symm.trans (annihilate h).1),
         fun h => (by decide : (2:T) ≠ 0) (t.symm.trans (annihilate h).2)⟩

theorem quartics : ∀ (x s : Bool) (u v : T),
    let z := unit x * unit s
    mid x s u v = u^2 + v^2 + z*u*v ∧
    last x s u v = 1 - mid x s u v ∧
    trit x s u v = d x s u v - z + z*(u^2 + v^2) + u*v := by
  decide +kernel

end WittCarryAtlas.RR8
