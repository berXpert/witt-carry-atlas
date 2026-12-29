import Std

/-! RR19. Common transverse values in the two halves of a grid. -/
namespace WittCarryAtlas.RR19

abbrev T := Fin 3
abbrev Point (ι : Type) := ι → T

/-- B,C moments are (0,j), (b,k), (-b,-j-k). The last two cells
have q values r and s and the B component of the qu moment is one. -/
structure Half where
  j : T
  b : T
  k : T
  r : T
  s : T
  hj : j ≠ 0
  hb : b ≠ 0
  unit : r*b + s*(-b) = 1

structure Values (ι : Type) where
  single : Point ι
  left : Point ι
  right : Point ι

variable {ι : Type}

def B (h : Half) (v : Values ι) : Point ι :=
  fun i => h.b*v.left i + (-h.b)*v.right i

def C (h : Half) (v : Values ι) : Point ι :=
  fun i => h.j*v.single i + h.k*v.left i + (-h.j-h.k)*v.right i

def qB (h : Half) (v : Values ι) : Point ι :=
  fun i => h.r*h.b*v.left i + h.s*(-h.b)*v.right i

def constant (p : Point ι) : Values ι := ⟨p,p,p⟩

theorem separate (p n : Point ι) (total : ∀ i, p i + n i = 0)
    (signed : ∀ i, p i - n i = 0) : (∀ i, p i = 0) ∧ (∀ i, n i = 0) := by
  have scalar : ∀ a b : T, a+b=0 → a-b=0 → a=0 ∧ b=0 := by decide
  exact ⟨fun i => (scalar _ _ (total i) (signed i)).1,
         fun i => (scalar _ _ (total i) (signed i)).2⟩

theorem half (h : Half) (v : Values ι)
    (u : ∀ i, B h v i = 0) (w : ∀ i, C h v i = 0) :
    v = constant (qB h v) := by
  have eq : ∀ a x y : T, a ≠ 0 → a*x+(-a)*y=0 → x=y := by decide
  have same : ∀ a b x y : T, a ≠ 0 → a*x+b*y+(-a-b)*y=0 → x=y :=
    by decide +kernel
  have unit : ∀ a b x : T, a+b=1 → a*x+b*x=x := by decide
  obtain ⟨x,y,z⟩ := v
  have yz : y=z := funext fun i => eq h.b _ _ h.hb (u i)
  subst z
  have xy : x=y := funext fun i => same h.j h.k _ _ h.hj (w i)
  subst x
  have q : qB h ⟨y,y,y⟩ = y := funext fun i => unit _ _ _ h.unit
  rw [q]
  rfl

/-- The five vector equations leave exactly one free transverse vector. -/
theorem compatible (p n : Half) (v w : Values ι) :
    ((∀ i, B p v i + B n w i = 0) ∧ (∀ i, B p v i - B n w i = 0) ∧
     (∀ i, C p v i + C n w i = 0) ∧ (∀ i, C p v i - C n w i = 0) ∧
     (∀ i, qB p v i + qB n w i = 0)) ↔
    ∃ t : Point ι, v = constant t ∧ w = constant (fun i => -t i) := by
  constructor
  · rintro ⟨bt,bs,ct,cs,q⟩
    obtain ⟨bp,bn⟩ := separate _ _ bt bs
    obtain ⟨cp,cn⟩ := separate _ _ ct cs
    have neg : ∀ x y : T, x+y=0 → y = -x := by decide
    have hw : qB n w = fun i => -qB p v i := funext fun i => neg _ _ (q i)
    exact ⟨qB p v, half p v bp cp, (half n w bn cn).trans (congrArg constant hw)⟩
  · rintro ⟨t,rfl,rfl⟩
    have b : ∀ a x : T, a*x+(-a)*x=0 := by decide
    have c : ∀ a b x : T, a*x+b*x+(-a-b)*x=0 := by decide
    have u : ∀ a b x : T, a+b=1 → a*x+b*x=x := by decide
    refine ⟨?_,?_,?_,?_,?_⟩
    · intro i; simp only [B,constant,b]; decide
    · intro i; simp only [B,constant,b]; decide
    · intro i; simp only [C,constant,c]; decide
    · intro i; simp only [C,constant,c]; decide
    · intro i
      have neg : ∀ x : T, x + (-x) = 0 := by decide
      simp only [qB,constant,u _ _ _ p.unit,u _ _ _ n.unit,neg]

end WittCarryAtlas.RR19
