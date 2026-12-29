import Planes

namespace Chapter14.Parity
open Chapter14.Planes
def bit (i j : K) : K := if i == j then 1 else 0
def sections (t : Form) (i j : K) :=
  t.a = t.f * (bit i 1 * bit j 2 - bit j 1 * bit i 2) ∧
  t.b = t.f * bit j 1 ∧ t.c = 0 - t.f * bit i 1 ∧
  t.d = t.f * bit j 2 ∧ t.e = 0 - t.f * bit i 2

theorem correctedPlane : ∀ f : K, f ≠ 0 ↔
    ∀ x y : K, f*y = 0 → f*x = 0 → x = 0 ∧ y = 0 := by decide

set_option maxHeartbeats 30000000
set_option maxRecDepth 16384

-- After choosing one active deletion on each side, the other two
-- coordinates have tags 0 (inactive), 1 (active A), or 2 (active B).
def active (i j side : K) : Nat :=
  1 + (i == side).toNat + (j == side).toNat

def pairs (i j : K) := active i j 1 * active i j 2

def edges (t : Form) : Nat :=
  [t.a,t.b,t.c,t.d,t.e,t.f].countP (· != 0)

theorem edgeCount : ∀ a b c d e f i j : K, let t := Form.mk a b c d e f
    sections t i j →
      edges t = pairs i j * (f != 0).toNat ∧
      (edges t != 0) = (f != 0) ∧ 1 ≤ pairs i j ∧ pairs i j ≤ 4 := by
  have reduced : ∀ i j f : K,
      let t := Form.mk (f * (bit i 1 * bit j 2 - bit j 1 * bit i 2))
        (f * bit j 1) (0 - f * bit i 1) (f * bit j 2) (0 - f * bit i 2) f
      edges t = pairs i j * (f != 0).toNat ∧
      (edges t != 0) = (f != 0) ∧ 1 ≤ pairs i j ∧ pairs i j ≤ 4 := by decide
  intro a b c d e f i j t hs
  simp only [sections, t] at hs
  obtain ⟨ha,hb,hc,hd,he⟩ := hs
  dsimp only [t]
  rw [ha,hb,hc,hd,he]
  exact reduced i j f

-- The form and tags matter only at order two. Higher-order edge counts
-- can be arbitrary since the cubic vanishes there.
structure Row where
  k : Fin 10
  w : Nat
  weight : Nat
  t : Form
  i : K
  j : K
  small : k < 2 → w = 0
  plane : k = 2 → sections t i j ∧ w = edges t

def win (r : Row) := (r.k == 2 && r.t.f != 0)
def factor (r : Row) (countPairs : Bool) : Nat :=
  if countPairs then pairs r.i r.j else 1

def statistic (r : Row) (countPairs : Bool) : Nat :=
  if countPairs then r.w else (r.w != 0).toNat

def cubic (k : Fin 10) : Int :=
  (1 + (-1 : Int)^k.val) * (4 - (k.val : Int)) * (6 - (k.val : Int)) * (8 - (k.val : Int))

def quartic (k : Fin 10) : Int := (2 - (k.val : Int)) * cubic k

theorem coefficients : ∀ k : Fin 10,
    cubic k = (if k = 0 then 384 else if k = 2 then 96 else 0) ∧
    quartic k = 768 * (k == 0).toNat := by decide

theorem rowCubic (r : Row) (b : Bool) :
    cubic r.k * statistic r b =
    96 * ((factor r b : Int) * (win r).toNat) := by
  rw [(coefficients r.k).1]
  by_cases h : r.k = 0
  · have hw := r.small (by rw [h]; decide)
    cases b <;> simp [h,hw,statistic,win]
  by_cases h2 : r.k = 2
  · obtain ⟨hs,hw⟩ := r.plane h2
    obtain ⟨he,hb,_⟩ := edgeCount r.t.a r.t.b r.t.c r.t.d r.t.e r.t.f r.i r.j hs
    cases b
    · simp [h2,statistic,hw,hb,win,factor]
    · simp [h2,statistic,hw,he,win,factor]
  · have hz : (r.k == 2) = false := by simp [h2]
    simp [h,h2,win,hz]

def weighted (xs : List Row) (f : Row → Int) :=
  (xs.map fun r => (r.weight : Int) * f r).sum

theorem scale (xs : List Row) (f g : Row → Int) (c : Int)
    (h : ∀ r, f r = c * g r) : weighted xs f = c * weighted xs g := by
  unfold weighted
  induction xs with
  | nil => simp
  | cons r xs ih =>
    simp only [List.map_cons,List.sum_cons,h r,ih,Int.mul_add]
    rw [Int.mul_left_comm (r.weight : Int) c]

theorem cubicSum (xs : List Row) (b : Bool) :
    weighted xs (fun r => cubic r.k * statistic r b) =
      96 * weighted xs (fun r => (factor r b : Int) * (win r).toNat) :=
  scale _ _ _ _ (fun r => rowCubic r b)

theorem quarticSum (xs : List Row) :
    weighted xs (fun r => quartic r.k) =
      768 * weighted xs (fun r => (r.k == 0).toNat) :=
  scale _ _ _ _ (fun r => (coefficients r.k).2)

#print axioms edgeCount
#print axioms coefficients
#print axioms cubicSum
#print axioms quarticSum
end Chapter14.Parity
