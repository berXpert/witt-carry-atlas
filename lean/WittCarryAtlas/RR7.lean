import Std

/-! Finite ternary motion laws on mixed histories. The support identities
that connect these actions to formal substitutions are external inputs. -/
namespace WittCarryAtlas.RR7

abbrev T := Fin 3

/-- Every motion parameter occurs for a principal unit with α = 0. -/
theorem parameter : ∀ t : T, 2 * (2*t) + (0:T)^2 = t := by decide

/-- Joint A,B offset-27 invariant. -/
def joint (x s a b : T) : T := b - s*x*a

/-- B offsets 27 and 57, with the offset-51 coefficient q supplied. -/
def onlyB (s q b c : T) : T := c - s*q*b

theorem joint_motion : ∀ x s a b t : T, x ≠ 0 →
    joint x s (a+x*t) (b+s*t) = joint x s a b := by decide +kernel

theorem b_motion : ∀ s q b c t : T, s ≠ 0 →
    onlyB s q (b+s*t) (c+q*t) = onlyB s q b c := by decide +kernel

theorem joint_orbit : ∀ x s a b a' b' : T, x ≠ 0 →
    (joint x s a b = joint x s a' b' ↔ ∃ t : T, a' = a+x*t ∧ b' = b+s*t) := by
  decide +kernel

theorem b_orbit : ∀ s q b c b' c' : T, s ≠ 0 →
    (onlyB s q b c = onlyB s q b' c' ↔ ∃ t : T, b' = b+s*t ∧ c' = c+q*t) := by
  decide +kernel

/-- On the odd branch the two readings agree after orientation is changed. -/
theorem odd : ∀ x s e : T, s ≠ 0 → s * (e * (0-s*x)) = (0-x)*e := by
  decide

/-- When the raw census supplies q ≠ 0 and D = -s q K, the two even
branch tests and the observed coefficients agree. -/
theorem even : ∀ x s q d k : T, s ≠ 0 → q ≠ 0 → d = (0-s)*q*k →
    ((d = 0 ↔ k = 0) ∧ x*d = (0-x)*s*q*k) := by
  decide +kernel

/-- Eliminate a pivot with current coefficient r by the edit c = x*r. -/
theorem normalize : ∀ x r : T, x ≠ 0 → r + 2*x*(x*r) = 0 := by decide

def deep (s y z : T) : T := (0-s)*(y + (1-y^2)*z)

/-- The ternary polynomial selects the appropriate observed trit on all three branches. -/
theorem deep_split : ∀ x s y z : T, x ≠ 0 →
    ((y = x ∨ y = 0-x ∨ y = 0) ∧
      deep s y z = (if y = x then (0-x)*s else if y = 0-x then x*s else (0-s)*z)) := by
  decide +kernel

theorem deep_unit : ∀ s y z : T, s ≠ 0 → z ≠ 0 → deep s y z ≠ 0 := by decide

/-- Competing pivot offsets from A at 6534, 6714 and 7064. -/
def first (k : Nat) := 27*k-27
def second (k : Nat) := 153+9*k
def third (k : Nat) := 503+k

theorem pivot_order (k : Nat) :
    (2 ≤ k → k ≤ 9 → first k < second k ∧ first k < third k) ∧
    (k = 10 → first k = 243 ∧ second k = 243 ∧ 243 < third k) ∧
    (11 ≤ k → k ≤ 43 → second k < first k ∧ second k < third k) ∧
    (44 ≤ k → third k < first k ∧ third k < second k) := by
  unfold first second third
  omega

/-- All competing valuation bounds at a relative order of at least 44. -/
theorem tail_bounds (k : Int) (hk : 44 ≤ k) :
    503+k < 507+3*k ∧ 503+k < 153+9*k ∧ 503+k < -27+27*k ∧
    503+k < -81+81*k ∧ 503+k < -243+243*k ∧ 503+k < -729+729*k ∧
    503+k < -2187+2187*k := by omega

theorem pivot_cancel : ∀ x c : T, x*2*c + (0-x)*2*c = 0 := by decide

/-- Relative unit coefficients of orders 44 and up are indexed from zero.
A change at relative order 44+n first contributes at offset 547+n. -/
abbrev Seq := Nat → T

def SameBelow (p q : Seq) (n : Nat) : Prop := ∀ i, i < n → p i = q i

def Triangular (F : Seq → Seq) (u : T) : Prop :=
  ∀ p q n, SameBelow p q n → F p n = F q n + u * (p n - q n)

def stage (F : Seq → Seq) (u : T) (target : Seq) : Nat → Seq
  | 0 => fun _ => 0
  | n+1 =>
    let p := stage F u target n
    fun i => if i = n then p n + u*(target n - F p n) else p i

theorem stable (F : Seq → Seq) (u : T) (target : Seq) (i m n : Nat) (hi : i < m) (hm : m ≤ n) :
    stage F u target n i = stage F u target m i := by
  obtain ⟨d,rfl⟩ := Nat.exists_eq_add_of_le hm
  clear hm
  induction d with
  | zero => rfl
  | succ d ih =>
    rw [Nat.add_succ, stage]
    exact (if_neg (show i ≠ m + d by omega)).trans ih

/-- Under the triangular law and a unit diagonal every tail has a lift. -/
theorem lift (F : Seq → Seq) (u : T) (hu : u ≠ 0) (law : Triangular F u)
    (target : Seq) : ∃ p, F p = target := by
  let p := fun i => stage F u target (i+1) i
  refine ⟨p, ?_⟩
  funext n
  have h : SameBelow p (stage F u target n) n := by
    intro i hi
    exact (stable F u target i (i+1) n (by omega) (by omega)).symm
  have eval : p n = stage F u target n n + u * (target n - F (stage F u target n) n) := by
    simp only [p, stage, if_true]
  have solve : ∀ a b c d : T, a ≠ 0 → b + a * ((c + a*(d-b)) - c) = d := by decide
  rw [law _ _ _ h, eval]
  exact solve u _ _ _ hu

theorem lift_unique (F : Seq → Seq) (u : T) (hu : u ≠ 0) (law : Triangular F u)
    (p q : Seq) (he : F p = F q) : p = q := by
  have cancel : ∀ a b c d : T, a ≠ 0 → b = b + a*(c-d) → c = d := by decide
  funext n
  induction n using Nat.strongRecOn with
  | ind n ih =>
    have eq := law p q n ih
    rw [he] at eq
    exact cancel u _ _ _ hu eq

/-- The valuation-zero monomial at 7064 supplies the unit diagonal. -/
theorem tail_lift (F : Seq → Seq) (a : T) (ha : a ≠ 0) (law : Triangular F (2*a))
    (target : Seq) : ∃ p, F p = target ∧ ∀ q, F q = target → q = p := by
  have hu : 2*a ≠ 0 := (by decide : ∀ x : T, x ≠ 0 → 2*x ≠ 0) a ha
  obtain ⟨p,hp⟩ := lift F _ hu law target
  exact ⟨p, hp, fun q hq => lift_unique F _ hu law q p (hq.trans hp.symm)⟩

end WittCarryAtlas.RR7
