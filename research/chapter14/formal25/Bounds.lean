import Counts

namespace Chapter14.Bounds
open Chapter14.Planes

def blank (x : K) : Nat := (x == 0).toNat
def active (x y : K) : Nat := (x != 0 && y != 0).toNat
def h (t : Form) := active t.a t.f + active t.b t.e + active t.c t.d

-- Keep U signed: at three active matchings U = -3.
def u4 (t : Form) : Int :=
  let n : Int := h t
  4 * (n - n * (n - 1))

def v4 (t : Form) : Int :=
  let x := blank t.a + blank t.f
  let y := blank t.b + blank t.e
  let z := blank t.c + blank t.d
  Int.ofNat (active t.a t.f * y * z + active t.b t.e * x * z + active t.c t.d * x * y)

def b15 (t : Form) : Int :=
  let z := blank t.a + blank t.b + blank t.c + blank t.d + blank t.e + blank t.f
  Int.ofNat (z * (z-1) * (z-2) * (z-3) / 24)

def single (t : Form) : Int := if h t = 1 then 1 else 0

set_option maxHeartbeats 8000000 in
theorem row : ∀ a b c d e f : K, let t := Form.mk a b c d e f
    u4 t ≤ 4 * single t ∧ v4 t ≤ 4 * single t ∧
    single t ≤ (if singular t then (0 : Int) else 1) ∧
    (if zero t then (15 : Int) else 0) ≤ b15 t := by decide

def total (f : Form → Int) (l : List Form) := (l.map f).sum
def best (l : List Form) := max (total u4 l) (total v4 l)

theorem separate (l : List Form) :
    total u4 l ≤ 4 * (good l : Int) ∧ total v4 l ≤ 4 * (good l : Int) ∧
    15 * (zeros l : Int) ≤ total b15 l := by
  unfold total good zeros
  induction l with
  | nil => decide
  | cons t l ih =>
    have ht := row t.a t.b t.c t.d t.e t.f
    change u4 t ≤ 4 * single t ∧ v4 t ≤ 4 * single t ∧
      single t ≤ (if singular t then (0 : Int) else 1) ∧
      (if zero t then (15 : Int) else 0) ≤ b15 t at ht
    cases s : singular t <;> cases z : zero t <;>
      simp [s,z] at ht ⊢ <;> omega

theorem joint (l : List Form) :
    best l ≤ 4 * (good l : Int) ∧ 15 * (zeros l : Int) ≤ total b15 l := by
  obtain ⟨hu,hv,hb⟩ := separate l
  unfold best
  omega

-- Five times the upper bound on the sum of kernel lines.
def upper5 (n : Nat) (u v b : Int) : Int := 20 * (n : Int) - 5 * max u v + 12 * b

theorem upper (l : List Form) :
    5 * (lineSum l : Int) ≤ upper5 l.length (total u4 l) (total v4 l) (total b15 l) := by
  have hs := (totals l).1
  have hj := joint l
  unfold best at hj
  unfold upper5
  omega

theorem sufficient (l : List Form) (margin : 12 * total b15 l < 5 * best l) :
    lineSum l < 4 * l.length ∧ planeSum l < 49 * l.length ∧ 0 < good l := by
  have hs := joint l
  have hg : 9 * zeros l < good l := by omega
  have hl := (threshold l).2.mpr hg
  exact ⟨hl,(threshold l).1.mp hl,by omega⟩

#print axioms row
#print axioms joint
#print axioms upper
#print axioms sufficient
end Chapter14.Bounds
