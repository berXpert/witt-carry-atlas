import WittCarryAtlas.Ratios.Four

/-! # Exact endpoint comparisons for an exit from a pattern

A point is a numerator and positive denominator. The expression tracked
between switches is A/x+B. Its numerator in the final switch is Ab+Ba.
-/
namespace WittCarryAtlas.Ratios.Descent

variable {P : ℚ → Prop} {x y : ℚ} {h i : ℕ} {e : Bool} {a b : ℤ}
set_option maxHeartbeats 1000000

abbrev Point := ℤ × ℤ
def val (p : Point) := frac p.1 p.2
def liftPoint (e : Bool) (p : Point) : Point :=
  if e then (p.1+28*p.2,6*p.2) else (p.1+8*p.2,3*p.2)
def endpoint (w : List Bool) (p : Point) := w.foldr liftPoint p
def lo (w : List Bool) := endpoint w (4,1)
def hi (w : List Bool) := endpoint w (28,5)

theorem lift_val (e : Bool) (p : Point) (hp : 0 < p.2) :
    0 < (liftPoint e p).2 ∧ val (liftPoint e p) = pull e (val p) := by
  cases e <;> norm_num [liftPoint,val,frac,pull] <;> constructor
    <;> first | positivity | field_simp

theorem endpoint_val (w : List Bool) (p : Point) (hp : 0 < p.2) :
    0 < (endpoint w p).2 ∧ val (endpoint w p) = w.foldr pull (val p) := by
  induction w with
  | nil => exact ⟨hp,rfl⟩
  | cons e w ih =>
    obtain ⟨ha,hb⟩ := lift_val e _ ih.1
    rw [ih.2] at hb
    exact ⟨ha,hb⟩

theorem pull_mono (w : List Bool) (h : x ≤ y) : w.foldr pull x ≤ w.foldr pull y := by
  induction w with
  | nil => exact h
  | cons e w ih =>
    cases e <;> simp only [List.foldr_cons,pull,if_true,if_false,Bool.false_eq_true] <;> linarith

theorem cylinder (w : List Bool) (hl : 4 ≤ x) (hu : x ≤ 28/5) :
    val (lo w) ≤ w.foldr pull x ∧ w.foldr pull x ≤ val (hi w) := by
  rw [lo,hi,(endpoint_val w (4,1) (by decide)).2,(endpoint_val w (28,5) (by decide)).2]
  exact ⟨pull_mono w (by norm_num [val,frac]; exact hl),
    pull_mono w (by norm_num [val,frac]; exact hu)⟩

def value (A B : ℤ) (x : ℚ) := (A:ℚ)/x+B
def top (A B : ℤ) (p : Point) := A*p.2+B*p.1
def inside (A B : ℤ) (p : Point) : Bool :=
  decide (4*p.1 < top A B p ∧ top A B p ≤ 6*p.1)
def exitTest (A B D : ℤ) (p : Point) : Bool :=
  decide (9*p.1 < 2*top A B p ∧ top A B p < 6*p.1 ∧
    0 < top A B p ∧ top A B p < D*p.2)

variable {A B D : ℤ} {p l u : Point}

theorem value_frac (ha : 0 < a) :
    value A B (frac a b) = frac (A*b+B*a) a := by
  unfold value frac
  push_cast
  field_simp

theorem inside_sound (hp : 0 < p.1) (ht : inside A B p) :
    Central (value A B (val p)) := by
  simp only [inside,decide_eq_true_eq,top] at ht
  rw [val,value_frac hp]
  have hn : (0:ℚ) < p.1 := by exact_mod_cast hp
  exact ⟨(lt_div_iff₀ hn).mpr (by exact_mod_cast ht.1),
    (div_le_iff₀ hn).mpr (by exact_mod_cast ht.2)⟩

theorem exit_sound (hp : 0 < p.1) (hq : 0 < p.2) (ht : exitTest A B D p) :
    Switch (value A B (val p)) ∧ 0 < A+(B:ℚ)*val p ∧ A+(B:ℚ)*val p < D := by
  simp only [exitTest,decide_eq_true_eq,top] at ht
  obtain ⟨h₁,h₂,h₃,h₄⟩ := ht
  have hn : (0:ℚ) < p.1 := by exact_mod_cast hp
  have hd : (0:ℚ) < p.2 := by exact_mod_cast hq
  rw [val,value_frac hp,show (A:ℚ)+B*frac p.1 p.2 = frac (A*p.2+B*p.1) p.2 by
    unfold frac; push_cast; field_simp]
  have hl : (9:ℚ)*p.1 < 2*(↑(A*p.2+B*p.1) : ℚ) := by exact_mod_cast h₁
  exact ⟨⟨(lt_div_iff₀ hn).mpr (by linarith),(div_lt_iff₀ hn).mpr (by exact_mod_cast h₂)⟩,
    div_pos (by exact_mod_cast h₃) hd,(div_lt_iff₀ hd).mpr (by exact_mod_cast h₄)⟩

theorem value_anti (hA : 0 ≤ A) (hx : 0 < x) (hy : x ≤ y) :
    value A B y ≤ value A B x :=
  add_le_add (div_le_div_of_nonneg_left (by exact_mod_cast hA) hx hy) le_rfl

theorem linear_window {l u : ℚ} (hl : l ≤ x) (hu : x ≤ u)
    (h₁ : 0 < A+(B:ℚ)*l ∧ A+(B:ℚ)*l < D)
    (h₂ : 0 < A+(B:ℚ)*u ∧ A+(B:ℚ)*u < D) :
    0 < A+(B:ℚ)*x ∧ A+(B:ℚ)*x < D := by
  rcases le_total 0 (B:ℚ) with h|h
  · have := mul_le_mul_of_nonneg_left hl h
    have := mul_le_mul_of_nonneg_left hu h
    constructor <;> linarith
  · have := mul_le_mul_of_nonpos_left hl h
    have := mul_le_mul_of_nonpos_left hu h
    constructor <;> linarith

end WittCarryAtlas.Ratios.Descent
