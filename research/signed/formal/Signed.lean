import Std

/-! Low-degree certificates for the signed twist experiments.
    All series and regulator residues are external inputs. -/
namespace Signed

def First (f : Nat → Int) (k : Nat) : Prop :=
  f k % 3 ≠ 0 ∧ ∀ j, j < k → f j % 3 = 0

def Matches (f : Nat → Int) (s : List Int) : Prop :=
  ∀ j, j < s.length → f j % 3 = s[j]?.getD 0 % 3

def checkFirst (s : List Int) (k : Nat) : Bool :=
  k < s.length && s[k]?.getD 0 % 3 != 0 &&
    (List.range k).all (fun j => s[j]?.getD 0 % 3 == 0)

theorem first_of_slice {f : Nat → Int} {s : List Int} {k : Nat}
    (h : Matches f s) (ok : checkFirst s k) : First f k := by
  simp [checkFirst] at ok
  refine ⟨?_, ?_⟩
  · rw [h k ok.1.1]
    exact ok.1.2
  · intro j hj
    rw [h j (Nat.lt_trans hj ok.1.1)]
    exact ok.2 j hj

theorem unique_first {f : Nat → Int} {i j : Nat}
    (a : First f i) (b : First f j) : i = j := by
  rcases Nat.lt_trichotomy i j with hij | hij | hij
  · exact False.elim (a.1 (b.2 _ hij))
  · exact hij
  · exact False.elim (b.1 (a.2 _ hij))

/-- The input relation on these coefficients is equality of residues
    modulo an arbitrary positive power of three. -/
theorem precise_slice {f : Nat → Int} {s : List Int} {k n : Nat}
    (h : ∀ j, j < s.length → (3:Int)^(n+1) ∣ f j - s[j]?.getD 0)
    (ok : checkFirst s k) : First f k := by
  apply first_of_slice _ ok
  intro j hj
  have hh := h j hj
  rw [Int.pow_succ] at hh
  have hm : (3:Int) ∣ f j - s[j]?.getD 0 :=
    Int.dvd_trans (Int.dvd_mul_left _ _) hh
  omega

structure Cut where
  pos : List Int
  neg : List Int
  kp : Nat
  kn : Nat

def Cut.valid (s : Cut) : Bool :=
  checkFirst s.pos s.kp && checkFirst s.neg s.kn

def e299 : Cut := ⟨[0,0,0,0,1,0,1,2,2], [0,0,1,0,1], 4, 2⟩
def e154 : Cut := ⟨[0,0,0,0,0,0,1,2,0], [0,0,1,0,2], 6, 2⟩
def e257 : Cut := ⟨[0,0,0,0,0,0,0,0,2], [0,0,2,2,2], 8, 2⟩
def e323 : Cut := ⟨[0,0,0,0,0,0,2,2,1], [0,0,0,0,2], 6, 4⟩

theorem checked_cuts : e299.valid ∧ e154.valid ∧ e257.valid ∧ e323.valid := by
  decide

theorem degrees {s : Cut} {p n : Nat → Int} (ok : s.valid)
    (hp : Matches p s.pos) (hn : Matches n s.neg) :
    First p s.kp ∧ First n s.kn := by
  obtain ⟨a,b⟩ := Bool.and_eq_true_iff.mp ok
  exact ⟨first_of_slice hp a, first_of_slice hn b⟩

theorem both_delayed {p n : Nat → Int}
    (hp : Matches p e323.pos) (hn : Matches n e323.neg) :
    First p 6 ∧ First n 4 :=
  degrees checked_cuts.2.2.2 hp hn

/-- If F-Q = T D U, collect the errors in degrees 2,3,4 from
    the first four terms of D and an arbitrary integral U. -/
structure Jet where
  a : Int
  b : Int
  c : Int

def addTail (v : Jet) (d₀ d₁ d₂ d₃ u₀ u₁ u₂ u₃ : Int) : Jet :=
  ⟨v.a + d₀*u₁ + d₁*u₀,
   v.b + d₀*u₂ + d₁*u₁ + d₂*u₀,
   v.c + d₀*u₃ + d₁*u₂ + d₂*u₁ + d₃*u₀⟩

theorem layer5 (v : Jet) (w x y z : Int) :
    let t := addTail v 27 2457 170352 8660925 w x y z
    t.a % 27 = v.a % 27 ∧ t.b % 9 = v.b % 9 ∧ t.c % 9 = v.c % 9 := by
  dsimp [addTail]
  omega

theorem layer4 (v : Jet) (w x y z : Int) :
    let t := addTail v 9 270 6129 100746 w x y z
    t.a % 9 = v.a % 9 ∧ t.b % 9 = v.b % 9 ∧ t.c % 9 = v.c % 9 := by
  dsimp [addTail]
  omega

theorem equal_valuation {a b c : Int}
    (ha : a%27 = 12) (hb : b%27 = 15) (hc : c%27 = 3) :
    (3 ∣ a ∧ ¬ 9 ∣ a) ∧ (3 ∣ b ∧ ¬ 9 ∣ b) ∧ (3 ∣ c ∧ ¬ 9 ∣ c) := by
  omega

def det (a b x y : Int) : Int := a*y-b*x

/-- The reflected cubic condition, with H the reflection exponent. -/
def reflects (m H a b : Int) : Prop := m ∣ 2*b-(H-2)*a

theorem reflect_iff (m H a b : Int) :
    m ∣ b - ((H-2)*a-b) ↔ reflects m H a b := by
  unfold reflects
  rw [show b - ((H-2)*a-b) = 2*b-(H-2)*a by omega]

/-- The signed exponent gap forces the raw cubic determinant. -/
theorem raw_cubic {m P N a b c d : Int} (x y : Int)
    (gap : m ∣ 2*(P-N)-1)
    (hp : reflects m P a c) (hn : reflects m N b d) :
    m ∣ 4*det c d x y - a*y - 2*(N-2)*det a b x y := by
  obtain ⟨r,hr⟩ := gap
  obtain ⟨s,hs⟩ := hp
  obtain ⟨t,ht⟩ := hn
  refine ⟨r*a*y+2*s*y-2*t*x, ?_⟩
  unfold det
  grind

theorem cubic_tie {m P N a b c d x y : Int}
    (gap : m ∣ 2*(P-N)-1) (hp : reflects m P a c) (hn : reflects m N b d)
    (tie : m ∣ det a b x y) : m ∣ 4*det c d x y - a*y := by
  have h := Int.dvd_add (raw_cubic x y gap hp hn)
    (Int.dvd_mul_of_dvd_right (b:=2*(N-2)) tie)
  rwa [Int.sub_add_cancel] at h

/-- Eight times the quartic coefficient after removing the individual
    twists Y^(H/2), using the reflected cubic relation. -/
def center8 (H a c : Int) : Int := 8*c - (H-2)*(H-4)*a

theorem quartic_formula {m H a b : Int} (c : Int) (h : reflects m H a b) :
    m ∣ 8*c - 4*H*b + H*(H+2)*a - 8*a - center8 H a c := by
  obtain ⟨q,hq⟩ := h
  refine ⟨-2*H*q, ?_⟩
  unfold center8
  grind

/-- Centering replaces the reflected cubic by minus the quadratic.
    In W=T²/Y the cubic correction disappears at the same time. -/
theorem center_cubic {m P N a b c d x y : Int}
    (hp : reflects m P a c) (hn : reflects m N b d)
    (tie : m ∣ det a b x y) :
    m ∣ det (2*c-P*a) (2*d-N*b) x y := by
  obtain ⟨r,hr⟩ := hp
  obtain ⟨s,hs⟩ := hn
  obtain ⟨t,ht⟩ := tie
  refine ⟨r*y-s*x-2*t, ?_⟩
  unfold det at *
  grind

/-- A triangular change arising from multiplication by a series of
    constant term one. The weight t j i multiplies the old degree i<j. -/
def lower (f w : Nat → Int) : Nat → Int
  | 0 => 0
  | j+1 => lower f w j + f j * w j

def change (t : Nat → Nat → Int) (f : Nat → Int) (j : Nat) : Int :=
  f j + lower f (t j) j

theorem lower_zero {f : Nat → Int} (w : Nat → Int) {j : Nat}
    (h : ∀ i, i < j → f i % 3 = 0) : (3:Int) ∣ lower f w j := by
  induction j with
  | zero => exact Int.dvd_zero _
  | succ j ih =>
    exact Int.dvd_add (ih (fun i hi => h i (by omega)))
      (Int.dvd_mul_of_dvd_left (Int.dvd_iff_emod_eq_zero.mpr (h j (by omega))))

theorem change_first {f : Nat → Int} {k : Nat} (h : First f k)
    (t : Nat → Nat → Int) : First (change t f) k := by
  have eq : ∀ j, j ≤ k → change t f j % 3 = f j % 3 := by
    intro j hj
    unfold change
    have hl := lower_zero (t j) (fun i hi => h.2 i (Nat.lt_of_lt_of_le hi hj))
    omega
  refine ⟨?_, fun j hj => (eq _ (Nat.le_of_lt hj)).trans (h.2 _ hj)⟩
  rw [eq k (Nat.le_refl _)]
  exact h.1

theorem unit_det {x y : Int} (hx : x%3 = 0) (hy : y%3 ≠ 0) (a b : Int) :
    det a b x y % 3 = 0 ↔ a%3 = 0 := by
  unfold det
  rw [Int.sub_emod, Int.mul_emod, Int.mul_emod b, hx]
  have h : y%3 = 1 ∨ y%3 = 2 := by omega
  rcases h with h|h <;> rw [h] <;> omega

theorem first_det {x y : Int} (hx : x%3 = 0) (hy : y%3 ≠ 0)
    {f : Nat → Int} {k : Nat} (h : First f k) (g : Nat → Int) :
    First (fun j => det (f j) (g j) x y) k :=
  ⟨mt (unit_det hx hy _ _).mp h.1,
   fun j hj => (unit_det hx hy _ _).mpr (h.2 j hj)⟩

/-- In particular the two branch multipliers need not agree. -/
theorem centered_degree {f : Nat → Int} {s : Cut} (ok : s.valid)
    (hf : Matches f s.pos) (g : Nat → Int) (u v : Nat → Nat → Int)
    {x y : Int} (hx : x%3 = 0) (hy : y%3 ≠ 0) :
    First (fun j => det (change u f j) (change v g j) x y) s.kp :=
  first_det hx hy (change_first (first_of_slice hf (Bool.and_eq_true_iff.mp ok).1) u)
    (change v g)

theorem primitive_division {x y : Int} (hx : 3*x % 729 = 234)
    (hy : 3*y % 729 = 69) : x%3 = 0 ∧ y%3 ≠ 0 := by omega

/-- This check uses the six-trit inputs from the independent arithmetic
    and analytic calculations. Coordinates are plus first. -/
structure Inputs where
  P : Int
  N : Int
  x : Int
  y : Int
  pos : Jet
  neg : Jet

def check (i : Inputs) (raw3 raw4 ctr4 : Int) : Bool :=
  let a := i.pos
  let b := i.neg
  let M := 729
  (2*(i.P-i.N)-1)%M == 0 &&
  (2*a.b-(i.P-2)*a.a)%M == 0 && (2*b.b-(i.N-2)*b.a)%M == 0 &&
  det a.a b.a i.x i.y % M == 0 &&
  det a.b b.b i.x i.y % M == raw3 &&
  det a.c b.c i.x i.y % M == raw4 &&
  (det (center8 i.P a.a a.c) (center8 i.N b.a b.c) i.x i.y - 8*ctr4) % M == 0

def i299 : Inputs := ⟨553,188,111,199,⟨444,579,700⟩,⟨67,399,694⟩⟩
def i154 : Inputs := ⟨475,110,687,203,⟨393,726,222⟩,⟨166,216,236⟩⟩
def i257 : Inputs := ⟨312,676,354,368,⟨354,195,150⟩,⟨368,86,299⟩⟩
def i323 : Inputs := ⟨194,558,234,69,⟨207,189,525⟩,⟨276,183,200⟩⟩

theorem six_trits :
    check i299 219 301 337 ∧ check i154 444 303 186 ∧
    check i257 492 384 612 ∧ check i323 108 360 630 := by decide

def agrees (a : Inputs) (h : Int) (p n : Jet) : Bool :=
  (4*(a.P-h)-3)%9 == 0 && (4*(a.N-h)-1)%9 == 0 &&
  a.pos.a % 27 == p.a && a.pos.b % 9 == p.b && a.pos.c % 9 == p.c &&
  a.neg.a % 9 == n.a && a.neg.b % 9 == n.b && a.neg.c % 9 == n.c

theorem symbol_overlap :
    agrees i299 1 ⟨12,3,7⟩ ⟨4,3,1⟩ ∧ agrees i154 4 ⟨15,6,6⟩ ⟨4,0,2⟩ ∧
    agrees i257 3 ⟨3,6,6⟩ ⟨8,5,2⟩ ∧ agrees i323 2 ⟨18,0,3⟩ ⟨6,3,2⟩ := by decide

theorem regulator_units :
    (i299.x % 3 = 0 ∧ i299.y % 3 ≠ 0) ∧
    (i154.x % 3 = 0 ∧ i154.y % 3 ≠ 0) ∧
    (i257.x % 3 = 0 ∧ i257.y % 3 ≠ 0) ∧
    (i323.x = 3*78 ∧ i323.y = 3*23 ∧ 78 % 3 = 0 ∧ 23 % 3 ≠ 0) := by decide

theorem quartic_valuations {a b c d : Int}
    (ha : a%729 = 337) (hb : b%729 = 186)
    (hc : c%729 = 612) (hd : d%729 = 630) :
    (¬ 3 ∣ a) ∧ (3 ∣ b ∧ ¬ 9 ∣ b) ∧ (9 ∣ c ∧ ¬ 27 ∣ c) ∧
    (9 ∣ d ∧ ¬ 27 ∣ d) := by omega

#print axioms first_of_slice
#print axioms unique_first
#print axioms precise_slice
#print axioms checked_cuts
#print axioms degrees
#print axioms both_delayed
#print axioms layer5
#print axioms layer4
#print axioms equal_valuation
#print axioms reflect_iff
#print axioms raw_cubic
#print axioms cubic_tie
#print axioms quartic_formula
#print axioms center_cubic
#print axioms lower_zero
#print axioms change_first
#print axioms unit_det
#print axioms first_det
#print axioms centered_degree
#print axioms primitive_division
#print axioms six_trits
#print axioms symbol_overlap
#print axioms regulator_units
#print axioms quartic_valuations

end Signed
