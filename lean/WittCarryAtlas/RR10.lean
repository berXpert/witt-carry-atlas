import Std

/-! Tensor tests for the RR10 grid. Coordinates outside the displayed
axes are held fixed. The formal input is the product grid. -/
namespace WittCarryAtlas.RR10

abbrev T := Fin 3

inductive Axis where
  | diff (a b : T) (ne : a ≠ b)
  | full

def order : Axis → Nat
  | .diff _ _ _ => 1
  | .full => 2

def weight : Axis → T
  | .diff a b _ => b-a
  | .full => 2

def tensor : List Axis → (List T → T) → T
  | [], f => f []
  | .diff a b _ :: ds, f => tensor ds (fun p => f (b::p)) - tensor ds (fun p => f (a::p))
  | .full :: ds, f =>
    tensor ds (fun p => f (0::p)) + tensor ds (fun p => f (1::p)) + tensor ds (fun p => f (2::p))

theorem scalar (ds : List Axis) (t : T) (f : List T → T) :
    tensor ds (fun p => t * f p) = t * tensor ds f := by
  induction ds generalizing f with
  | nil => rfl
  | cons d ds ih =>
    cases d
    · simp only [tensor, ih]
      exact (by decide : ∀ a b c : T, a*b-a*c = a*(b-c)) _ _ _
    · simp only [tensor, ih]
      exact (by decide : ∀ a b c d : T, a*b+a*c+a*d = a*(b+c+d)) _ _ _ _

theorem additive (ds : List Axis) (f g : List T → T) :
    tensor ds (fun p => f p + g p) = tensor ds f + tensor ds g := by
  induction ds generalizing f g with
  | nil => rfl
  | cons d ds ih =>
    cases d
    · simp only [tensor, ih]
      exact (by decide : ∀ a b c d : T, a+b-(c+d) = a-c+(b-d)) _ _ _ _
    · simp only [tensor, ih]
      exact (by decide : ∀ a b c d e f : T, a+b+(c+d)+(e+f) = a+c+e+(b+d+f)) _ _ _ _ _ _

def mono : List Nat → List T → T
  | [], [] => 1
  | i::is, x::xs => x^i * mono is xs
  | _, _ => 0

def moment : Axis → Nat → T
  | .diff a b _, i => b^i-a^i
  | .full, i => 0^i+1^i+2^i

theorem step (d : Axis) (ds : List Axis) (i : Nat) (es : List Nat) :
    tensor (d::ds) (mono (i::es)) = moment d i * tensor ds (mono es) := by
  cases d
  · simp only [tensor, mono, scalar, moment]
    exact (by decide : ∀ a b c : T, a*c-b*c = (a-b)*c) _ _ _
  · simp only [tensor, mono, scalar, moment]
    exact (by decide : ∀ a b c d : T, a*d+b*d+c*d = (a+b+c)*d) _ _ _ _

theorem low (d : Axis) (i : Nat) (h : i < order d) : moment d i = 0 := by
  cases d with
  | diff a b ne =>
    have : i = 0 := by simp [order] at h; exact h
    subst i
    rfl
  | full =>
    simp only [order] at h
    have : i = 0 ∨ i = 1 := by omega
    rcases this with rfl | rfl <;> decide

theorem leading (d : Axis) : moment d (order d) = weight d ∧ weight d ≠ 0 := by
  cases d with
  | diff a b ne =>
    have test : ∀ x y : T, x ≠ y → y^1-x^1 = y-x ∧ y-x ≠ 0 := by decide
    exact test a b ne
  | full => decide

/-- All monomials of degree at most the tensor order are killed
except the single multi-index of matching orders. -/
theorem triangular (ds : List Axis) (es : List Nat) (hl : es.length = ds.length)
    (hs : es.sum ≤ (ds.map order).sum) (hne : es ≠ ds.map order) :
    tensor ds (mono es) = 0 := by
  induction ds generalizing es with
  | nil =>
    cases es <;> simp_all
  | cons d ds ih =>
    cases es with
    | nil => simp at hl
    | cons i es =>
      simp only [List.length_cons, Nat.succ.injEq] at hl
      simp only [List.map_cons, List.sum_cons] at hs
      rw [step]
      by_cases h : i < order d
      · rw [low d i h]
        exact (by decide : ∀ x : T, 0*x = 0) _
      · have hn : es ≠ ds.map order := by
          intro eq
          subst es
          exact hne (congrArg (fun t => t :: ds.map order) (by omega : i = order d))
        rw [ih es hl (by omega) hn]
        exact (by decide : ∀ x : T, x*0 = 0) _

theorem diagonal (ds : List Axis) : tensor ds (mono (ds.map order)) ≠ 0 := by
  induction ds with
  | nil => decide
  | cons d ds ih =>
    rw [List.map_cons, step, (leading d).1]
    exact (by decide : ∀ a b : T, a ≠ 0 → b ≠ 0 → a*b ≠ 0) _ _ (leading d).2 ih

inductive Cubic (n : Nat) : (List T → T) → Prop where
  | term (es : List Nat) (hl : es.length = n) (hs : es.sum ≤ 3) : Cubic n (mono es)
  | add {f g} : Cubic n f → Cubic n g → Cubic n (fun p => f p + g p)
  | scale {f} (t : T) : Cubic n f → Cubic n (fun p => t * f p)

theorem kill_cubics (ds : List Axis) (h : (ds.map order).sum = 4)
    {f : List T → T} (hf : Cubic ds.length f) : tensor ds f = 0 := by
  induction hf with
  | term es hl hs =>
    apply triangular ds es hl (by omega)
    intro eq
    rw [eq] at hs
    omega
  | add _ _ ha hb => rw [additive, ha, hb]; rfl
  | scale t _ ht =>
    rw [scalar, ht]
    exact (by decide : ∀ x : T, x*0 = 0) _

theorem four_differences (a b c d e f g h : T)
    (ab : a ≠ b) (cd : c ≠ d) (ef : e ≠ f) (gh : g ≠ h) :
    let ds := [Axis.diff a b ab, .diff c d cd, .diff e f ef, .diff g h gh]
    (∀ F, Cubic 4 F → tensor ds F = 0) ∧
      tensor ds (mono [1,1,1,1]) = (b-a)*((d-c)*((f-e)*(h-g))) := by
  intro ds
  constructor
  · exact fun _ hF => kill_cubics ds rfl hF
  · unfold ds
    rw [step, step, step, step]
    have power : ∀ x : T, x^1 = x := by decide
    have one : ∀ x : T, x*1 = x := by decide
    simp only [moment, power, tensor, mono, one]

theorem two_differences_sum (a b c d : T) (ab : a ≠ b) (cd : c ≠ d) :
    let ds := [Axis.diff a b ab, .diff c d cd, .full]
    (∀ F, Cubic 3 F → tensor ds F = 0) ∧
      tensor ds (mono [1,1,2]) = (b-a)*((d-c)*2) := by
  intro ds
  constructor
  · exact fun _ hF => kill_cubics ds rfl hF
  · unfold ds
    rw [step, step, step]
    have power : ∀ x : T, x^1 = x := by decide
    have full : moment Axis.full 2 * tensor [] (mono []) = 2 := by decide
    rw [full]
    simp only [moment, power]

/-- Number of reduced monomials of degree d in n ternary variables. -/
def ways : Nat → Int → Nat
  | 0, d => if d = 0 then 1 else 0
  | n+1, d => ways n d + ways n (d-1) + ways n (d-2)

theorem grid_counts :
    ways 8 3 = 112 ∧ ways 8 2 = 36 ∧
    2 * ways 8 3 = 224 ∧ ways 8 3 + ways 8 2 = 148 ∧
    3 * ways 8 3 + ways 8 2 = 372 := by decide +kernel

end WittCarryAtlas.RR10
