import Division

namespace Chapter15.Units
open Chapter15.Cartier

structure Models where
  minus : Series
  pos : Series

def readings (l r : Series) : Models := ⟨diff l r, plus l r⟩

def L (q : Models) : Series := fun i => 0 - (q.pos i + q.minus i)
def R (q : Models) : Series := fun i => q.minus i - q.pos i
def H (q : Models) := ratio (L q) (R q)

def factor (q : Models) (u : Series) : Models := ⟨mul q.minus u, mul q.pos u⟩

def Rel (n : Nat) (q t : Models) : Prop :=
  ∃ u, IsUnit u ∧ Agree n (mul q.minus u) t.minus ∧ Agree n (mul q.pos u) t.pos

theorem recover_L (l r : Series) : L (readings l r) = l := by
  funext i
  exact (show ∀ x y : K, 0-((x+y)+(x-y)) = x by decide) _ _

theorem recover_R (l r : Series) : R (readings l r) = r := by
  funext i
  exact (show ∀ x y : K, (x-y)-(x+y) = y by decide) _ _

theorem labelled (q : Models) : readings (L q) (R q) = q := by
  cases q with
  | mk a b =>
    unfold readings
    congr
    · funext i
      exact (show ∀ x y : K, (0-(y+x))-(x-y) = x by decide) _ _
    · funext i
      exact (show ∀ x y : K, (0-(y+x))+(x-y) = y by decide) _ _

theorem factor_readings (l r u : Series) :
    factor (readings l r) u = readings (mul l u) (mul r u) := by
  simp only [factor, readings, mul_diff, mul_plus]

theorem R_factor (q : Models) (u : Series) :
    R (factor q u) = mul (R q) u := mul_diff q.minus q.pos u |>.symm

theorem H_factor {q : Models} {u : Series} (hr : IsUnit (R q)) (hu : IsUnit u) :
    H (factor q u) = H q := by
  have hl : L (factor q u) = mul (L q) u := by
    conv => lhs; rw [← labelled q, factor_readings, recover_L]
  unfold H
  rw [hl, R_factor, ratio_mul hr hu]

theorem model_criterion {l r a b : Series} (n : Nat) (hr : IsUnit r) (hb : IsUnit b) :
    Rel n (readings l r) (readings a b) ↔ Agree n (ratio l r) (ratio a b) := by
  rw [← section_criterion n hr hb]
  simp only [Rel, readings, mul_diff, mul_plus]
  constructor
  · rintro ⟨u, hu, hm, hp⟩
    have he : ∀ i, i < n → mul l u i = a i ∧ mul r u i = b i := by
      intro i hi
      exact (show ∀ x y z w : K, x-y = z-w → x+y = z+w → x=z ∧ y=w by decide)
        _ _ _ _ (hm i hi) (hp i hi)
    exact ⟨u, hu, fun i hi => (he i hi).1, fun i hi => (he i hi).2⟩
  · rintro ⟨u, hu, hl, hr'⟩
    refine ⟨u, hu, ?_, ?_⟩
    · intro i hi
      unfold diff
      rw [hl i hi, hr' i hi]
    · intro i hi
      unfold plus
      rw [hl i hi, hr' i hi]

theorem criterion {q t : Models} (n : Nat) (hq : IsUnit (R q)) (ht : IsUnit (R t)) :
    Rel n q t ↔ Agree n (H q) (H t) := by
  have he := model_criterion (l := L q) (a := L t) n hq ht
  rw [labelled, labelled] at he
  exact he

theorem factor_unit {q : Models} {u : Series} (hr : IsUnit (R q)) (hu : IsUnit u) :
    IsUnit (R (factor q u)) := by
  rw [R_factor]
  exact product_nonzero _ _ hr hu

end Chapter15.Units
