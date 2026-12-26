import Std

/-! Leading coefficients of ternary power series. The head is allowed to vanish. -/
namespace WittCarryAtlas.Descent16

abbrev F := Fin 3
abbrev Series := Nat → F

def Head (f : Series) (d : Nat) (a : F) : Prop :=
  (∀ i < d, f i = 0) ∧ f d = a

def Order (f : Series) (d : Nat) : Prop :=
  (∀ i < d, f i = 0) ∧ f d ≠ 0

def High (f : Series) (d : Nat) : Prop := ∀ i ≤ d, f i = 0

def plus (f g : Series) : Series := fun i => f i + g i
def sub (f g : Series) : Series := fun i => f i - g i
def scale (b : F) (f : Series) : Series := fun i => b * f i

def partialSum (f g : Series) (n : Nat) : Nat → F
  | 0 => f 0 * g n
  | k+1 => partialSum f g n k + f (k+1)*g (n-(k+1))

def mul (f g : Series) : Series := fun n => partialSum f g n n
def sq (f : Series) := mul f f
def cube (f : Series) := mul (sq f) f

variable {f g : Series} {d e : Nat} {a b : F}

theorem Head.plus (hf : Head f d a) (hg : Head g d b) :
    Head (Descent16.plus f g) d (a+b) := by
  exact ⟨fun i hi => by simp [Descent16.plus,hf.1 i hi,hg.1 i hi],
    by rw [Descent16.plus,hf.2,hg.2]⟩

theorem Head.sub (hf : Head f d a) (hg : Head g d b) :
    Head (Descent16.sub f g) d (a-b) := by
  exact ⟨fun i hi => by simp [Descent16.sub,hf.1 i hi,hg.1 i hi],
    by rw [Descent16.sub,hf.2,hg.2]⟩

theorem Head.scale (hf : Head f d a) (c : F) :
    Head (Descent16.scale c f) d (c*a) := by
  exact ⟨fun i hi => by simp [Descent16.scale,hf.1 i hi,show ∀ x : F, x*0 = 0 by decide],
    by rw [Descent16.scale,hf.2]⟩

private theorem term (hf : Head f d a) (hg : Head g e b)
    {n k : Nat} (hn : n ≤ d+e) (hk : k ≤ n) :
    f k*g (n-k) = if k = d ∧ n = d+e then a*b else 0 := by
  split
  · rename_i h
    rw [h.1,show n-d = e by omega,hf.2,hg.2]
  · by_cases h : k < d
    · simp [hf.1 k h,show ∀ x : F, 0*x = 0 by decide]
    · simp [hg.1 (n-k) (by omega),show ∀ x : F, x*0 = 0 by decide]

private theorem partial_head (hf : Head f d a) (hg : Head g e b)
    (n k : Nat) (hn : n ≤ d+e) (hk : k ≤ n) :
    partialSum f g n k = if d ≤ k ∧ n = d+e then a*b else 0 := by
  induction k with
  | zero =>
    have ht := term hf hg hn (Nat.zero_le n)
    simpa [partialSum,eq_comm (a:=0) (b:=d)] using ht
  | succ k ih =>
    rw [partialSum,ih (by omega),term hf hg hn hk]
    split <;> split <;> split <;> first | omega | simp

theorem Head.mul (hf : Head f d a) (hg : Head g e b) :
    Head (Descent16.mul f g) (d+e) (a*b) := by
  constructor
  · intro i hi
    rw [Descent16.mul,partial_head hf hg i i (by omega) (by omega),if_neg (by omega)]
  · rw [Descent16.mul,partial_head hf hg (d+e) (d+e) (by omega) (by omega),if_pos (by omega)]

theorem Head.sq (hf : Head f d a) : Head (Descent16.sq f) (2*d) (a*a) := by
  rw [show 2*d = d+d by omega]
  exact hf.mul hf

theorem Head.cube (hf : Head f d a) : Head (Descent16.cube f) (3*d) a := by
  have h := hf.sq.mul hf
  rw [show 2*d+d = 3*d by omega,(show ∀ x : F, x*x*x = x by decide) a] at h
  exact h

theorem Head.perturb (hf : Head f d a) (hg : High g d) :
    Head (Descent16.plus f g) d a := by
  have h := hf.plus (show Head g d 0 from ⟨fun i hi => hg i (by omega),hg d (by omega)⟩)
  simpa using h

theorem Head.compare (hf : Head f d a) (he : Order f e) :
    d ≤ e ∧ (d < e ↔ a = 0) := by
  have h : d ≤ e := Nat.le_of_not_lt (fun lt => he.2 (hf.1 e lt))
  refine ⟨h,fun lt => hf.2.symm.trans (he.1 d lt),?_⟩
  intro ha
  have hn : d ≠ e := by intro t; subst e; exact he.2 (hf.2.trans ha)
  omega

end WittCarryAtlas.Descent16
