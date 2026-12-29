import Symmetric

namespace Chapter14.Witness
open Chapter14.Planes Chapter14.Bounds Chapter14.Symmetric

set_option maxHeartbeats 15000000
set_option maxRecDepth 8192

def S {α : Type} (xs : List α) (f : α → Nat) := (xs.map f).sum

theorem add {α : Type} (xs : List α) (f g : α → Nat) :
    S xs (fun x => f x + g x) = S xs f + S xs g := by
  unfold S
  induction xs with
  | nil => rfl
  | cons x xs ih => simp only [List.map_cons, List.sum_cons, ih]; omega

theorem mul {α : Type} (xs : List α) (k : Nat) (f : α → Nat) :
    S xs (fun x => k * f x) = k * S xs f := by
  unfold S
  induction xs with
  | nil => simp
  | cons x xs ih => simp only [List.map_cons, List.sum_cons, ih, Nat.mul_add]

theorem mono {α : Type} (xs : List α) {f g : α → Nat} (h : ∀ x, f x ≤ g x) :
    S xs f ≤ S xs g := by
  unfold S
  induction xs with
  | nil => exact Nat.le_refl _
  | cons x xs ih => simpa using Nat.add_le_add (h x) ih

theorem swap {α β : Type} (xs : List α) (ys : List β) (f : α → β → Nat) :
    S xs (fun x => S ys (f x)) = S ys (fun y => S xs (fun x => f x y)) := by
  induction xs with
  | nil => induction ys with
    | nil => rfl
    | cons y ys ih => simp [S] at ih ⊢; exact ih
  | cons x xs ih =>
    have cons (g : α → Nat) : S (x::xs) g = g x + S xs g := by simp [S]
    simp only [cons, add, ih]

-- The pair order is af, be, cd. The first two bits in a view are a whole pair.
abbrev Pattern := Bool × Bool × Bool × Bool
abbrev View := Fin 15
def views := List.finRange 15
def patterns := choices.flatMap fun a => choices.flatMap fun b =>
  choices.flatMap fun c => choices.map fun d => (a,b,c,d)
def project (v : View) (t : Form) : Pattern :=
  let a := t.a != 0
  let b := t.b != 0
  let c := t.c != 0
  let d := t.d != 0
  let e := t.e != 0
  let f := t.f != 0
  match v.val with
  | 0 => (a,f,b,e)
  | 1 => (a,f,c,d)
  | 2 => (b,e,c,d)
  | 3 => (a,f,b,c)
  | 4 => (a,f,b,d)
  | 5 => (a,f,e,c)
  | 6 => (a,f,e,d)
  | 7 => (b,e,a,c)
  | 8 => (b,e,a,d)
  | 9 => (b,e,f,c)
  | 10 => (b,e,f,d)
  | 11 => (c,d,a,b)
  | 12 => (c,d,a,e)
  | 13 => (c,d,f,b)
  | _ => (c,d,f,e)

-- Four times the A scores, unchanged B scores, so the sum is 12R.
def cap (v : View) := if v.val < 3 then 32 else 14
def score (v : View) (p : Pattern) :=
  let (a,b,c,d) := p
  let x := a.toNat+b.toNat
  let y := c.toNat+d.toNat
  if v.val < 3 then
    match x,y with
    | 0,0 | 0,2 | 2,0 | 1,2 | 2,1 => 32
    | 1,1 => 4
    | _,_ => 0
  else
    match x,y with
    | 0,1 | 1,1 | 2,0 => 14
    | 0,2 | 2,2 => 8
    | _,_ => 0

def refMass (p : Pattern) :=
  let (a,b,c,d) := p
  2 ^ nz [a,b,c,d]
def rowScore (t : Form) := S views fun v => score v (project v t)
def refScore (v : View) := S patterns fun p => refMass p * score v p
def win (t : Form) := (decide (h t = 1)).toNat

theorem rowBound : ∀ a b c d e f : K, let t := Form.mk a b c d e f
    rowScore t ≤ 96 + 168 * win t ∧ win t ≤ (!singular t).toNat := by decide

theorem constants :
    S patterns refMass = 81 ∧ S views refScore = 10080 ∧ S views cap = 264 := by decide

theorem bounded : ∀ v : View, ∀ a b c d : Bool, score v (a,b,c,d) ≤ cap v := by decide
theorem point : ∀ v : View, ∀ a b c d : Bool,
    S patterns (fun p => (if (a,b,c,d) = p then 1 else 0) * score v p)
      = score v (a,b,c,d) := by decide

abbrev Law := List (Form × Nat)
def massN (l : Law) := S l Prod.snd
def hist (l : Law) (v : View) (p : Pattern) :=
  S l fun x => x.2 * (if project v x.1 = p then 1 else 0)
def deficit (l : Law) (v : View) :=
  S patterns fun p => massN l * refMass p - 81 * hist l v p
def sumScore (l : Law) (v : View) := S l fun x => x.2 * score v (project v x.1)
def successes (l : Law) := S l fun x => x.2 * win x.1

theorem mulR {α : Type} (xs : List α) (k : Nat) (f : α → Nat) :
    S xs f * k = S xs (fun x => f x * k) := by
  simpa only [Nat.mul_comm k] using (mul xs k f).symm

theorem sumHist (l : Law) (v : View) :
    S patterns (fun p => hist l v p * score v p) = sumScore l v := by
  unfold hist sumScore
  simp only [mulR]
  rw [swap]
  apply congrArg (S l)
  funext x
  simp only [Nat.mul_assoc, mul patterns x.2]
  cases eq : project v x.1 with
  | mk a p => obtain ⟨b,c,d⟩ := p; rw [point]

theorem oneView (l : Law) (v : View) (r : Nat) (hv : deficit l v ≤ r) :
    massN l * refScore v ≤ 81 * sumScore l v + r * cap v := by
  have hv' := Nat.mul_le_mul_right (cap v) hv
  apply Nat.le_trans _ (Nat.add_le_add_left hv' (81 * sumScore l v))
  unfold refScore deficit
  rw [← sumHist, Nat.mul_comm (S patterns _) (cap v), ← mul, ← mul, ← mul, ← add]
  apply mono
  rintro ⟨a,b,c,d⟩
  let p : Pattern := (a,b,c,d)
  have hi := Nat.mul_le_mul_right (score v p)
    (show massN l * refMass p ≤ 81 * hist l v p + (massN l * refMass p - 81 * hist l v p) by omega)
  rw [Nat.add_mul] at hi
  rw [← Nat.mul_assoc, ← Nat.mul_assoc 81]
  apply Nat.le_trans hi
  apply Nat.add_le_add_left
  rw [Nat.mul_comm (cap v)]
  exact Nat.mul_le_mul_left _ (bounded v a b c d)

theorem certificate (l : Law) (r : Nat) (hv : ∀ v, deficit l v ≤ r) :
    2304 * massN l ≤ 264 * r + 13608 * successes l := by
  have lower := mono views (fun v => oneView l v r (hv v))
  rw [mul, add, mul, mul, constants.2.1, constants.2.2] at lower
  have upper : S views (sumScore l) ≤ 96 * massN l + 168 * successes l := by
    unfold sumScore massN successes
    rw [swap, ← mul, ← mul, ← add]
    apply mono
    rintro ⟨t,n⟩
    rw [mul]
    have hi := Nat.mul_le_mul_left n (rowBound t.a t.b t.c t.d t.e t.f).1
    rw [Nat.mul_add, Nat.mul_comm n 96, Nat.mul_left_comm n 168] at hi
    exact hi
  omega

theorem witness (l : Law) (r : Nat) (hv : ∀ v, deficit l v ≤ r)
    (small : 297 * r < 32 * (81 * massN l)) : 0 < successes l := by
  have := certificate l r hv
  omega

-- Three times the class weights, divided by their class sizes, denominator 891.
def weight (t : Form) :=
  match size t, h t with
  | 0,0 => 3
  | 2,0 => 20
  | 3,0 => 12
  | 4,2 => 24
  | 5,2 => 76
  | 6,3 => 24
  | _,_ => 0

def boundary : Law := examples.map fun t => (t,weight t)
def goodN (l : Law) := S l fun x => x.2 * (!singular x.1).toNat

theorem dominates (l : Law) : successes l ≤ goodN l :=
  mono l fun x => Nat.mul_le_mul_left x.2
    (rowBound x.1.a x.1.b x.1.c x.1.d x.1.e x.1.f).2

theorem sharp : massN boundary = 891 ∧ goodN boundary = 0 ∧
    297 * 7776 = 32 * (81 * 891) := by decide

theorem distances : ∀ v, deficit boundary v = 7776 := by decide

#print axioms rowBound
#print axioms certificate
#print axioms witness
#print axioms dominates
#print axioms sharp
#print axioms distances
end Chapter14.Witness
