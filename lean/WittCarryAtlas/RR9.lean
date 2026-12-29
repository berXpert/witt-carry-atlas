import Std

/-! Mixed boxes over the ternary field. A true entry marks a two-point
unit coordinate; false marks a coordinate on the full field. -/
namespace WittCarryAtlas.RR9

abbrev T := Fin 3

def cap (b : Bool) : Nat := if b then 1 else 2

def top : List Bool → Int
  | [] => 0
  | b :: bs => (cap b : Int) + top bs

def size : List Bool → Nat
  | [] => 1
  | b :: bs => (cap b + 1) * size bs

/-- Cumulative count of reduced monomials by total degree. Choose the
first exponent in 0..cap, subtracting it from the available degree. -/
def count : List Bool → Int → Nat
  | [], d => if 0 ≤ d then 1 else 0
  | true :: bs, d => count bs d + count bs (d-1)
  | false :: bs, d => count bs d + count bs (d-1) + count bs (d-2)

theorem complementary (bs : List Bool) (d : Int) :
    count bs d + count bs (top bs - 1 - d) = size bs := by
  induction bs generalizing d with
  | nil =>
    simp only [top, count, size]
    split <;> split <;> omega
  | cons b bs ih =>
    have h0 := ih d
    have h1 := ih (d-1)
    have h2 := ih (d-2)
    cases b
    · simp only [top, count, size]
      generalize ht : (cap false : Int) + top bs - 1 - d = z
      have hc : cap false = 2 := rfl
      rw [hc] at ht ⊢
      rw [show z - 2 = top bs - 1 - d by omega,
          show z - 1 = top bs - 1 - (d-1) by omega,
          show z = top bs - 1 - (d-2) by omega]
      omega
    · simp only [top, count, size]
      generalize ht : (cap true : Int) + top bs - 1 - d = z
      have hc : cap true = 1 := rfl
      rw [hc] at ht ⊢
      rw [show z - 1 = top bs - 1 - d by omega,
          show z = top bs - 1 - (d-1) by omega]
      omega

def box := [true,true,false,false,false,false,false,false,false,false]

theorem box_counts (d : Int) : count box d + count box (17-d) = 26244 :=
  complementary box d

/-- Residual values are the extra independent readings, not counts
of residual observations. -/
theorem corrected (h r : Int → Nat)
    (split : ∀ d, h d = count box d + r d) (d : Int) :
    h d + h (17-d) = 26244 + r d + r (17-d) := by
  rw [split d, split (17-d)]
  have := box_counts d
  omega

/-- Once the residual contribution saturates, the residual term at the
smaller cutoff gives the entire correction to the point count. -/
theorem pooled (h r : Int → Nat) (split : ∀ d, h d = count box d + r d)
    (saturated : ∀ d, 6 ≤ d → r d = 132) (d : Int) :
    h d + h (17-d) = 26376 + r (min d (17-d)) := by
  rw [corrected h r split d]
  by_cases hs : d ≤ 17-d
  · rw [Int.min_eq_left hs, saturated (17-d) (by omega)]
    omega
  · rw [Int.min_eq_right (by omega : 17-d ≤ d), saturated d (by omega)]

/-- On a binary coordinate the weight at x is x. On a ternary
coordinate it is 1. -/
def moment (b : Bool) (e : Nat) : T :=
  if b then 1^e + 2 * 2^e else 0^e + 1^e + 2^e

theorem local_zero (b : Bool) (e : Nat) (h : e < cap b) : moment b e = 0 := by
  cases b <;> simp [cap] at h
  · have : e = 0 ∨ e = 1 := by omega
    rcases this with rfl | rfl <;> decide
  · subst e
    decide

theorem local_top : ∀ b, moment b (cap b) = 2 := by decide

/-- Sum over all points, with the product of binary coordinates as weight. -/
def weighted : List Bool → (List T → T) → T
  | [], f => f []
  | true :: bs, f => weighted bs (fun p => f (1::p)) + 2 * weighted bs (fun p => f (2::p))
  | false :: bs, f =>
    weighted bs (fun p => f (0::p)) + weighted bs (fun p => f (1::p)) +
      weighted bs (fun p => f (2::p))

theorem scalar (bs : List Bool) (a : T) (f : List T → T) :
    weighted bs (fun p => a * f p) = a * weighted bs f := by
  induction bs generalizing f with
  | nil => rfl
  | cons b bs ih =>
    cases b
    · simp only [weighted, ih]
      exact (by decide : ∀ t x y z : T, t*x+t*y+t*z = t*(x+y+z)) _ _ _ _
    · simp only [weighted, ih]
      exact (by decide : ∀ t x y : T, t*x+2*(t*y) = t*(x+2*y)) _ _ _

def monomial : List Nat → List T → T
  | [], [] => 1
  | e::es, v::vs => v^e * monomial es vs
  | _, _ => 0

/-- The factored weighted sum of a monomial on the product box. -/
def pairing : List Bool → List Nat → T
  | [], _ => 1
  | _ :: _, [] => 0
  | b :: bs, e :: es => moment b e * pairing bs es

theorem factor (bs : List Bool) (es : List Nat) (h : es.length = bs.length) :
    weighted bs (monomial es) = pairing bs es := by
  induction bs generalizing es with
  | nil =>
    cases es with
    | nil => rfl
    | cons e es => simp at h
  | cons b bs ih =>
    cases es with
    | nil => simp at h
    | cons e es =>
      simp only [List.length_cons, Nat.succ.injEq] at h
      cases b
      · simp only [weighted, monomial, scalar, ih es h, pairing, moment, Bool.false_eq_true,
          if_false]
        exact (by decide : ∀ a b c x : T, a*x+b*x+c*x = (a+b+c)*x) _ _ _ _
      · simp only [weighted, monomial, scalar, ih es h, pairing, moment, if_true]
        exact (by decide : ∀ a b x : T, a*x+2*(b*x) = (a+2*b)*x) _ _ _

theorem orthogonal (bs : List Bool) (es : List Nat)
    (h : (es.sum : Int) < top bs) : pairing bs es = 0 := by
  induction bs generalizing es with
  | nil =>
    simp only [top] at h
    omega
  | cons b bs ih =>
    cases es with
    | nil => rfl
    | cons e es =>
      simp only [top, List.sum_cons] at h
      rw [pairing]
      by_cases he : e < cap b
      · rw [local_zero b e he]
        exact (by decide : ∀ t : T, 0*t = 0) _
      · rw [ih es (by omega)]
        exact (by decide : ∀ t : T, t*0 = 0) _

theorem box_orthogonal (es : List Nat) (h : es.sum ≤ 17) : pairing box es = 0 := by
  apply orthogonal
  change (es.sum : Int) < 18
  omega

theorem weighted_zero (es : List Nat) (n : es.length = 10) (h : es.sum ≤ 17) :
    weighted box (monomial es) = 0 := by
  rw [factor box es n, box_orthogonal es h]

theorem box_top : pairing box (box.map cap) = 1 := by decide

end WittCarryAtlas.RR9
