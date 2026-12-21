import WittCarryAtlas.Ratios.ExitSound

/-! # Locating a pattern in a walk on unreduced numerators -/
namespace WittCarryAtlas.Ratios.Descent

variable {P : ℚ → Prop} {x y : ℚ} {h i : ℕ} {e : Bool} {a b : ℤ}
set_option maxHeartbeats 1000000

def Walk (Q : ℤ → Prop) (b : ℤ) : ℤ → List Bool → Prop
  | a, [] => Q a
  | a, e::w => Q a ∧ Walk Q b (jump e a b) w

variable {Q : ℤ → Prop} {w : List Bool}

theorem walk_exists (step : ∀ z, Q z → ∃ e, Q (jump e z b)) (ha : Q a) (n : ℕ) :
    ∃ w : List Bool, w.length = n ∧ Walk Q b a w := by
  induction n generalizing a with
  | zero => exact ⟨[],rfl,ha⟩
  | succ n ih =>
    obtain ⟨e,he⟩ := step _ ha
    obtain ⟨w,hl,hw⟩ := ih he
    exact ⟨e::w,by simp [hl],ha,hw⟩

theorem Walk.drop (l : List Bool) (hw : Walk Q b a (l++w)) :
    ∃ z, Walk Q b z w := by
  induction l generalizing a with
  | nil => exact ⟨a,hw⟩
  | cons e l ih =>
    rw [List.cons_append,Walk] at hw
    exact ih hw.2

theorem Walk.start (hw : Walk Q b a w) : Q a := by
  cases w with
  | nil => exact hw
  | cons => rw [Walk] at hw; exact hw.1

theorem Walk.segment (hb : 0 < b) (m : List Bool) (hw : Walk Q b a (m++w)) :
    ∃ z, Q z ∧ frac a b = m.foldr pull (frac z b) := by
  induction m generalizing a with
  | nil => exact ⟨a,hw.start,rfl⟩
  | cons e m ih =>
    rw [List.cons_append,Walk] at hw
    obtain ⟨z,hz,he⟩ := ih hw.2
    exact ⟨z,hz,by rw [List.foldr_cons,← he,pull_jump hb]⟩

theorem Walk.locate (hb : 0 < b) (band : ∀ z, Q z → 4 ≤ frac z b ∧ frac z b ≤ 28/5)
    (l m r : List Bool) (hw : Walk Q b a (l++m++r)) :
    ∃ z, Q z ∧ val (lo m) ≤ frac z b ∧ frac z b ≤ val (hi m) := by
  rw [List.append_assoc] at hw
  obtain ⟨z,hz⟩ := hw.drop l
  obtain ⟨t,ht,he⟩ := hz.segment hb m
  refine ⟨z,hz.start,?_⟩
  rw [he]
  exact cylinder m (band _ ht).1 (band _ ht).2

end WittCarryAtlas.Ratios.Descent
