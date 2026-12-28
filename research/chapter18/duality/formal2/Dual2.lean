import Std

namespace Dual2
abbrev K := Fin 3
abbrev Jet (n : Nat) := Fin n → K
variable {n m : Nat}

def basis (i : Fin n) : Jet n := fun j => if i = j then 1 else 0

def pair : {n : Nat} → Jet n → Jet n → K
  | 0, _, _ => 0
  | _+1, v, b => v 0 * b 0 + pair (fun i => v i.succ) (fun i => b i.succ)

theorem laws : (∀ x : K, 0 * x = 0 ∧ 1 * x = x ∧ 0 + x = x ∧ x + 0 = x)
    ∧ (∀ x y z : K, (x + y) * z = x*z + y*z)
    ∧ (∀ x y z w : K, x+y+(z+w) = x+z+(y+w)) := by decide

theorem zeroPair (b : Jet n) : pair (fun _ => 0) b = 0 := by
  induction n with
  | zero => rfl
  | succ n ih => rw [pair, ih, (laws.1 _).1, (laws.1 _).2.2.1]

theorem eval (i : Fin n) (b : Jet n) : pair (basis i) b = b i := by
  induction n with
  | zero => exact Fin.elim0 i
  | succ n ih =>
    cases i using Fin.cases with
    | zero =>
      rw [pair, show (fun j : Fin n => basis 0 j.succ) = (fun _ => 0) by funext j; simp [basis, Fin.ext_iff, Fin.succ],
          zeroPair, (laws.1 _).2.2.2]
      simp [basis, (laws.1 _).2.1]
    | succ i =>
      rw [pair, show (fun j : Fin n => basis i.succ j.succ) = basis i by funext j; simp [basis],
          ih, show basis i.succ 0 = 0 by simp [basis, Fin.ext_iff, Fin.succ], (laws.1 _).1, (laws.1 _).2.2.1]

def Additive (L : Jet n → K) := ∀ v w, L (fun i => v i + w i) = L v + L w

theorem additive (b : Jet n) : Additive (fun v => pair v b) := by
  induction n with
  | zero => intro v w; rfl
  | succ n ih =>
    intro v w
    simp only [pair, laws.2.1]
    refine Eq.trans (congrArg (v 0 * b 0 + w 0 * b 0 + ·) (ih (fun i => b i.succ) (fun i => v i.succ) (fun i => w i.succ))) ?_
    exact laws.2.2 _ _ _ _

def tailIn (v : Jet n) : Jet (n+1) := Fin.cases 0 v

theorem rep (L : Jet n → K) (h : Additive L) (v : Jet n) :
    L v = pair v (fun i => L (basis i)) := by
  induction n with
  | zero =>
    have he : (fun i => v i + v i) = v := funext fun i => Fin.elim0 i
    have hh := h v v
    rw [he] at hh
    exact (show ∀ a : K, a = a+a → a = 0 by decide) _ hh
  | succ n ih =>
    let T := fun u : Jet n => L (tailIn u)
    have ht : Additive T := by
      intro u w
      unfold T
      rw [← h]
      apply congrArg L
      funext i
      cases i using Fin.cases <;> rfl
    let y : Jet n := fun i => v i.succ
    let x : Jet (n+1) := fun i => v 0 * basis 0 i
    have split : v = fun i => x i + tailIn y i := by
      funext i
      cases i using Fin.cases with
      | zero => exact (show ∀ a : K, a = a*1+0 by decide) _
      | succ j =>
        change v j.succ = v 0 * basis 0 j.succ + v j.succ
        rw [show basis 0 j.succ = 0 by simp [basis, Fin.ext_iff, Fin.succ]]
        exact (show ∀ a b : K, a = b*0+a by decide) _ _
    have hx : L x = v 0 * L (basis 0) := by
      generalize hv : v 0 = a
      unfold x
      rw [hv]
      have ha : a = 0 ∨ a = 1 ∨ a = 2 := (show ∀ b : K, b = 0 ∨ b = 1 ∨ b = 2 by decide) _
      rcases ha with rfl | rfl | rfl
      · have hh := h (fun _ => 0) (fun _ => 0)
        simp only [(laws.1 _).1]
        exact (show ∀ a : K, a = a+a → a = 0 by decide) _ hh
      · simp only [(laws.1 _).2.1]
      · simp only [show ∀ a : K, 2*a = a+a by decide]; exact h _ _
    have hb : (fun i : Fin n => T (basis i)) = fun i => L (basis i.succ) := by
      funext i
      apply congrArg L
      funext j
      cases j using Fin.cases with
      | zero => change 0 = basis i.succ 0; simp [basis, Fin.ext_iff, Fin.succ]
      | succ j => change basis i j = basis i.succ j.succ; simp [basis]
    have hy := ih T ht y
    rw [hb] at hy
    conv => lhs; rw [split, h, hx]
    exact congrArg (v 0 * L (basis 0) + ·) hy

theorem unique (a b : Jet n) (h : ∀ v, pair v a = pair v b) : a = b := by
  funext i
  simpa only [eval] using h (basis i)

def liftIndex (i : Fin ((n+2)/3)) : Fin n := ⟨3*i.val, by omega⟩

def cube (v : Jet ((n+2)/3)) : Jet n :=
  fun j => if j.val % 3 = 0 then v ⟨j.val/3, by omega⟩ else 0

def cartier (b : Jet n) : Jet ((n+2)/3) := fun i => b (liftIndex i)

theorem cubeBasis (i : Fin ((n+2)/3)) :
    cube (n:=n) (basis i) = basis (liftIndex i) := by
  funext j
  simp only [cube, basis, Fin.ext_iff, liftIndex]
  split <;> split <;> first | rfl | omega | split <;> first | rfl | omega

theorem adjoint (v : Jet ((n+2)/3)) (b : Jet n) :
    pair (cube v) b = pair v (cartier b) := by
  have h : Additive (fun w => pair (cube w) b) := by
    intro x y
    refine Eq.trans ?_ (additive b (cube x) (cube y))
    apply congrArg (fun z => pair z b)
    funext j
    unfold cube
    split <;> rfl
  simpa only [cubeBasis, eval, cartier] using rep _ h v

theorem annihilator (b : Jet n) :
    (∀ v, pair (cube v) b = 0) ↔ (∀ i, cartier b i = 0) := by
  constructor
  · intro h i
    simpa only [adjoint, eval] using h (basis i)
  · intro h v
    rw [adjoint, rep _ (additive (cartier b))]
    simp only [eval, h]
    clear h
    generalize (n+2)/3 = k at v
    induction k with
    | zero => rfl
    | succ k ih => rw [pair, ih]; exact (show ∀ x : K, x*0+0 = 0 by decide) _

theorem graph (a : Jet ((n+2)/3)) (b : Jet n) :
    (∀ v, pair v a - pair (cube v) b = 0) ↔ a = cartier b := by
  simp only [adjoint, show ∀ x y : K, x-y = 0 ↔ x=y by decide]
  exact ⟨unique _ _, fun h v => by rw [h]⟩

def cut (h : m ≤ n) (v : Jet n) : Jet m := fun i => v (i.castLE h)
def extend (_h : m ≤ n) (b : Jet m) : Jet n :=
  fun j => if hj : j.val < m then b ⟨j.val, hj⟩ else 0

theorem forgetAdjoint (h : m ≤ n) (v : Jet n) (b : Jet m) :
    pair (cut h v) b = pair v (extend h b) := by
  refine Eq.trans (rep (fun w => pair (cut h w) b) (fun x y => additive b (cut h x) (cut h y)) v) ?_
  apply congrArg (pair v)
  funext j
  unfold extend
  split
  next hj =>
    have e : cut h (basis j) = basis (⟨j.val,hj⟩ : Fin m) := by
      funext i
      simp [cut, basis, Fin.ext_iff]
    rw [e, eval]
  next hj =>
    have e : cut h (basis j) = (fun _ => 0) := by
      funext i
      simp [cut, basis, Fin.ext_iff]
      omega
    rw [e, zeroPair]

def move (d : Nat) (s : K) (v : Jet n) : Jet (n+d) :=
  fun j => if h : d ≤ j.val then s * v ⟨j.val-d, by omega⟩ else 0

theorem scale (s : K) (v b : Jet n) :
    pair (fun i => s * v i) b = s * pair v b := by
  induction n with
  | zero => exact (show ∀ x : K, 0 = x*0 by decide) _
  | succ n ih =>
    rw [pair, pair, ← show s * pair (fun i => v i.succ) (fun i => b i.succ) =
      pair (fun i => s * v i.succ) (fun i => b i.succ) from (ih _ _).symm]
    exact (show ∀ x y z w : K, x*y*z+x*w = x*(y*z+w) by decide) _ _ _ _

theorem moveAdjoint (d : Nat) (s : K) (v : Jet n) (b : Jet (n+d)) :
    pair (move d s v) b = pair v (fun i => s * b ⟨i.val+d, by omega⟩) := by
  have h : Additive (fun w : Jet n => pair (move d s w) b) := by
    intro x y
    refine Eq.trans ?_ (additive b (move d s x) (move d s y))
    apply congrArg (fun z => pair z b)
    funext j
    unfold move
    split
    · exact (show ∀ a c e : K, a*(c+e) = a*c+a*e by decide) _ _ _
    · rfl
  refine Eq.trans (rep _ h v) ?_
  apply congrArg (pair v)
  funext i
  let k : Fin (n+d) := ⟨i.val+d, by omega⟩
  have e : move d s (basis i) = fun j => s * basis k j := by
    funext j
    simp only [move, basis, Fin.ext_iff, k]
    split <;> split <;> first | rfl | omega | split <;> first | rfl | omega
  rw [e, scale, eval]

end Dual2
#print axioms Dual2.eval
#print axioms Dual2.rep
#print axioms Dual2.unique
#print axioms Dual2.adjoint
#print axioms Dual2.annihilator
#print axioms Dual2.graph
#print axioms Dual2.forgetAdjoint
#print axioms Dual2.moveAdjoint
