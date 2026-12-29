import Std

/-! Finite residual pairings and the four grid moments in Chapter 19.
The arithmetic image and its bucket equations are supplied externally. -/
namespace WittCarryAtlas.RR12

abbrev T := Fin 3

/-- A residual site with weight w and slots U₉, U₀, U₂₇. -/
structure Site where
  w : T
  y : T
  z : T
  u : T

def pair (f : Site → T) : List Site → T
  | [] => 0
  | p :: ps => p.w * f p + pair f ps

def A (t : T) := pair (fun p => p.y * (p.u+t)^2)
def B (t : T) := pair (fun p => p.y * (p.u+t))
def C (t : T) := pair (fun p => p.z * (p.u+t))

private theorem collect : ∀ a b c d k : T,
    (a+k*b)+(c+k*d) = (a+c)+k*(b+d) := by decide

theorem linear (f : Site → T) (t : T) (ps : List Site) :
    pair (fun p => f p * (p.u+t)) ps =
    pair (fun p => f p * (p.u+0)) ps + t * pair f ps := by
  have expand : ∀ w y u s : T,
      w*(y*(u+s)) = w*(y*(u+0)) + s*(w*y) := by decide
  induction ps with
  | nil => exact (show ∀ s : T, 0 = 0+s*0 by decide) t
  | cons p ps ih =>
    simp only [pair]
    rw [ih, expand, collect]

theorem quadratic (t : T) (ps : List Site) :
    A t ps = (A 0 ps + (2*t)*B 0 ps) + t^2 * pair Site.y ps := by
  have expand : ∀ w y u s : T,
      w*(y*(u+s)^2) = (w*(y*(u+0)^2)+(2*s)*(w*(y*(u+0))))+s^2*(w*y) := by
    decide +kernel
  induction ps with
  | nil => exact (show ∀ s : T, 0 = (0+(2*s)*0)+s^2*0 by decide) t
  | cons p ps ih =>
    unfold A B at *
    simp only [pair]
    rw [ih, expand, collect, collect]

/-- Translating the last slot shears only the first pairing when both
slot masses vanish. -/
theorem translate (ps : List Site) (t : T)
    (hy : pair Site.y ps = 0) (hz : pair Site.z ps = 0) :
    A t ps = A 0 ps + (2*t)*B 0 ps ∧ B t ps = B 0 ps ∧ C t ps = C 0 ps := by
  have drop : ∀ x k : T, x + k*0 = x := by decide
  unfold B C
  rw [quadratic, linear Site.y t, linear Site.z t, hy, hz, drop, drop, drop]
  exact ⟨rfl, rfl, rfl⟩

/-- For nonzero B the prescribed shift is unique. -/
theorem shift_iff : ∀ a b target t : T, b ≠ 0 →
    (a+(2*t)*b = target ↔ t = 2*b*(target-a)) := by decide

/-- The four grid u moments in (x,D) order (++,+-,-+,--).
The first three hypotheses are orthogonality to 1, x, xD.
The last is global cancellation against D, with residual contribution c. -/
theorem grid_moments : ∀ p q r s c : T,
    p+q+r+s = 0 → p+q-r-s = 0 → p-q-r+s = 0 → p-q+r-s+c = 0 →
    p = 0-c ∧ q = c ∧ r = 0-c ∧ s = c := by decide +kernel

end WittCarryAtlas.RR12
