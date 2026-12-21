import WittCarryAtlas.Ratios.Intervals

/-! # Two switches with an affine route in between -/
namespace WittCarryAtlas.Ratios.Descent

variable {P : ℚ → Prop} {x y : ℚ} {h i : ℕ} {e : Bool} {a b : ℤ}
set_option maxHeartbeats 1000000

abbrev Route := List (Bool × ℕ)
abbrev Row := List Bool × Route × ℤ × ℤ × ℤ

def nextA (h : ℕ) (A : ℤ) := 3*2^h*A
def nextB (e : Bool) (h : ℕ) (B : ℤ) := 3*2^h*B+8-offset e*2^h

/-- Test both endpoints after each inverse. The forward bounds recover
the strict branch inequalities from the resulting central interval. -/
def testRoute (l u : Point) (C H D : ℤ) : Route → ℤ → ℤ → Bool
  | [], A, B => decide (A = C ∧ B = H) && exitTest A B D l && exitTest A B D u
  | (e,h)::r, A, B =>
    let V := nextA h A
    let W := nextB e h B
    decide (e = false ∨ 0 < h) && inside V W l && inside V W u &&
      testRoute l u C H D r V W

def startTest (p : Point) : Bool :=
  decide (0 < p.2 ∧ 9*p.2 < 2*p.1 ∧ p.1 < 6*p.2)

def valid (row : Row) : Bool :=
  let (w,r,C,H,D) := row
  startTest (lo w) && startTest (hi w) &&
    decide (1 ≤ r.length ∧ r.length ≤ 14 ∧ (D = 32 ∨ D = 64) ∧ D ∣ C+4*H ∧ D ∣ 8*H) &&
    testRoute (lo w) (hi w) C H D r 27 0

variable {A B C H D : ℤ} {l u : Point}

theorem start_sound (hs : startTest l) : 0 < l.1 ∧ 0 < l.2 ∧ Switch (val l) := by
  simp only [startTest,decide_eq_true_eq] at hs
  obtain ⟨hq,hl,hu⟩ := hs
  have ht : (0:ℚ) < l.2 := by exact_mod_cast hq
  have h : (9:ℚ)*l.2 < 2*l.1 := by exact_mod_cast hl
  exact ⟨by omega,hq,(lt_div_iff₀ ht).mpr (by linarith),(div_lt_iff₀ ht).mpr (by exact_mod_cast hu)⟩

theorem next_value (e : Bool) (h : ℕ) (A B : ℤ) (x : ℚ) :
    value (nextA h A) (nextB e h B) x = back e h (value A B x) := by
  unfold value nextA nextB back
  push_cast
  ring

theorem route_sound (hp : Closed P) (sl : startTest l) (su : startTest u)
    (hl : val l ≤ x) (hu : x ≤ val u) (r : Route)
    (ht : testRoute l u C H D r A B) (ha : 0 ≤ A) (hy : Bad P (value A B x)) :
    Bad P (27/value C H x) ∧ 0 < C+(H:ℚ)*x ∧ C+(H:ℚ)*x < D := by
  obtain ⟨pl,ql,dl,_⟩ := start_sound sl
  obtain ⟨pu,qu,_⟩ := start_sound su
  have hv : 0 < val l := by linarith
  have hx := hv.trans_le hl
  induction r generalizing A B with
  | nil =>
    simp only [testRoute,Bool.and_eq_true,decide_eq_true_eq] at ht
    obtain ⟨⟨⟨rfl,rfl⟩,tl⟩,tu⟩ := ht
    obtain ⟨h₁,h₂⟩ := exit_sound pl ql tl
    obtain ⟨h₃,h₄⟩ := exit_sound pu qu tu
    exact ⟨hy.swap hp ⟨h₃.1.trans_le (value_anti ha hx hu),(value_anti ha hv hl).trans_lt h₁.2⟩,
      linear_window hl hu h₂ h₄⟩
  | cons c r ih =>
    obtain ⟨e,h⟩ := c
    simp only [testRoute,Bool.and_eq_true,decide_eq_true_eq] at ht
    obtain ⟨⟨⟨he,tl⟩,tu⟩,tr⟩ := ht
    have hn : 0 ≤ nextA h A := by unfold nextA; positivity
    have hm : Central (value (nextA h A) (nextB e h B) x) :=
      ⟨(inside_sound pu tu).1.trans_le (value_anti hn hx hu),
        (value_anti hn hv hl).trans (inside_sound pl tl).2⟩
    apply ih tr hn
    rw [next_value] at hm ⊢
    exact hy.move hp he hm

theorem valid_window {w : List Bool} {r : Route} (hp : Closed P) (hx : Bad P x)
    (ht : valid (w,r,C,H,D)) (hl : val (lo w) ≤ x) (hu : x ≤ val (hi w)) :
    Bad P (27/value C H x) ∧ 0 < C+(H:ℚ)*x ∧ C+(H:ℚ)*x < D := by
  simp only [valid,Bool.and_eq_true] at ht
  obtain ⟨⟨⟨sl,su⟩,_⟩,hr⟩ := ht
  have hs : Switch x :=
    ⟨(start_sound sl).2.2.1.trans_le hl,hu.trans_lt (start_sound su).2.2.2⟩
  exact route_sound hp sl su hl hu r hr (by decide) (by simpa [value] using hx.swap hp hs)

end WittCarryAtlas.Ratios.Descent
