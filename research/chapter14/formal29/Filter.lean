import Reading

namespace Chapter14.OrderFilter
open Chapter14.Planes Chapter14.Reading

set_option maxHeartbeats 4000000
set_option maxRecDepth 8192

abbrev Order := Fin 10
def valid (t : Order) := [2,4,6,8].contains t.val
def width (t : Order) := 10 - t.val

-- On k ≥ t the only possible multiple of the modulus is zero.
theorem residue : ∀ t k : Order, t ≤ k →
    ((k.val - t.val) % width t = 0 ↔ k = t) := by decide

theorem minimal (t : Order) (b : Nat) (pos : 0 < b) (small : b < width t) :
    ∃ k : Order, t < k ∧ (k.val - t.val) % b = 0 := by
  unfold width at small
  refine ⟨⟨t.val+b, by omega⟩, ?_, ?_⟩
  · change t.val < t.val+b
    omega
  · change (t.val+b-t.val) % b = 0
    rw [Nat.add_sub_cancel_left, Nat.mod_self]

-- Coefficients of 1 and √2 in twice the cosine. The real-valued
-- interpretation of these four small tables is external.
def wave (b z : Nat) (irr : Bool) : Int :=
  let p : Int × Int := match b with
  | 8 => [(2,0),(0,1),(0,0),(0,-1),(-2,0),(0,-1),(0,0),(0,1)][z%8]!
  | 6 => [(2,0),(1,0),(-1,0),(-2,0),(-1,0),(1,0)][z%6]!
  | 4 => [(2,0),(0,0),(-2,0),(0,0)][z%4]!
  | 2 => [(2,0),(-2,0)][z%2]!
  | _ => (0,0)
  if irr then p.2 else p.1

def total {α : Type} (xs : List α) (f : α → Int) : Int := (xs.map f).sum

def term (t k : Order) (d irr : Bool) (j : Nat) : Int :=
  if t ≤ k ∧ d then wave (width t) (j * (k.val - t.val)) irr else 0

def hit (t k : Order) (d : Bool) := k == t && d

def scale (t : Order) (irr : Bool) : Int :=
  if irr then 0 else 2 * (width t : Int)

theorem orthogonal : ∀ t k : Order, valid t → ∀ d irr : Bool,
    total (List.range (width t)) (term t k d irr) =
      if hit t k d then scale t irr else 0 := by decide

theorem add {α : Type} (xs : List α) (f g : α → Int) :
    total xs (fun x => f x + g x) = total xs f + total xs g := by
  unfold total
  induction xs with
  | nil => rfl
  | cons x xs ih => simp only [List.map_cons, List.sum_cons, ih]; omega

variable {α : Type}

def spectrum (t : Order) (xs : List α) (k : α → Order) (d : α → Bool)
    (irr : Bool) (j : Nat) : Int :=
  total xs fun x => term t (k x) (d x) irr j

def combined (t : Order) (xs : List α) (k : α → Order) (d : α → Bool)
    (irr : Bool) : Int :=
  total (List.range (width t)) (spectrum t xs k d irr)

theorem filterSum (t : Order) (ht : valid t) (xs : List α) (k : α → Order)
    (d : α → Bool) (irr : Bool) :
    combined t xs k d irr =
      scale t irr * ((xs.filter fun x => hit t (k x) (d x)).length : Int) := by
  unfold combined spectrum
  induction xs with
  | nil =>
    have zero (js : List Nat) : total js (fun _ => (0 : Int)) = 0 := by
      unfold total
      induction js with
      | nil => rfl
      | cons j js ih => simp [ih]
    simpa [total] using zero (List.range (width t))
  | cons x xs ih =>
    have cons (f : α → Int) : total (x::xs) f = f x + total xs f := by simp [total]
    simp only [cons, add, orthogonal t (k x) ht, ih, List.filter_cons]
    split <;> simp [Int.mul_add, Int.add_comm]

def nonzero (f : α → K) (x : α) := f x != 0

theorem planeWitness (xs : List α) (k : α → Order) (f : α → K) :
    0 < combined 2 xs k (nonzero f) false ↔
      ∃ x ∈ xs, k x = 2 ∧
        ∀ u v : K, f x * v = 0 → f x * u = 0 → u = 0 ∧ v = 0 := by
  rw [filterSum 2 (by decide)]
  have h : scale 2 false = 16 := rfl
  rw [h]
  have pos (n : Nat) : 0 < 16 * (n : Int) ↔ 0 < n := by omega
  rw [pos, List.length_pos_iff_exists_mem]
  simp [hit,nonzero,correctedPlane]

-- The score is zero-extended below order two. No restriction on d at larger orders.
def moment (k : Order) (d : Bool) : Int :=
  if 2 ≤ k ∧ d then (4 - (k.val : Int)) * (1 + (-1 : Int)^k.val) else 0

theorem momentBound : ∀ k : Order, ∀ d : Bool,
    moment k d ≤ if hit 2 k d then (4 : Int) else 0 := by decide

theorem momentWitness (xs : List α) (k : α → Order) (d : α → Bool)
    (pos : 0 < total xs (fun x => moment (k x) (d x))) :
    ∃ x ∈ xs, k x = 2 ∧ d x = true := by
  induction xs with
  | nil => simp [total] at pos
  | cons x xs ih =>
    have step : moment (k x) (d x) + total xs (fun y => moment (k y) (d y)) > 0 := by
      simpa [total] using pos
    by_cases h : hit 2 (k x) (d x) = true
    · exact ⟨x, by simp, by simpa [hit] using h⟩
    · have bound := momentBound (k x) (d x)
      rw [if_neg h] at bound
      obtain ⟨y,hy,hk,hd⟩ := ih (by omega)
      exact ⟨y, List.mem_cons_of_mem _ hy, hk, hd⟩

theorem anyEdge (t : Form) (i j : K) (hs : sections t i j) :
    (!zero t) = true ↔ ∀ u v : K, t.f*v = 0 → t.f*u = 0 → u = 0 ∧ v = 0 := by
  obtain ⟨a,b,c,d,e,f⟩ := t
  rw [← correctedPlane]
  simp [(fourTail a b c d e f i j hs).1]

#print axioms momentBound
#print axioms momentWitness
#print axioms anyEdge

#print axioms residue
#print axioms minimal
#print axioms orthogonal
#print axioms filterSum
#print axioms planeWitness
end Chapter14.OrderFilter
