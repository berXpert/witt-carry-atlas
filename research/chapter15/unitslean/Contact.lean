import Even

namespace Chapter15.Units
open Chapter15.Cartier

-- The ordered pair (Q₋, Q₊) from the one-point Cartier calculation.
def models (a : Series) : Models := ⟨Q a 0 2, Q a 0 1⟩
def quotient (a : Series) (c : Nat) : Series :=
  ratio (evenPart (L (align c (models a)))) (evenPart (R (align c (models a))))

theorem aligned_L (a : Series) (c i : Nat) :
    L (align c (models a)) i = left a (c+i) := (recover_pair a (c+i)).1.symm

theorem aligned_R (a : Series) (c i : Nat) :
    R (align c (models a)) i = right a (c+i) := (recover_pair a (c+i)).2.symm

variable {a b u v : Series} {c d j : Nat}

theorem denom (hp : First (euler a) (3*c+1)) : IsUnit (R (align c (models a))) := by
  unfold IsUnit
  rw [aligned_R, Nat.add_zero, right]
  exact active hp

theorem quotient_s (ha : Even a) (hp : First (euler a) (3*c+1)) :
    H (align c (models a)) = expand (quotient a c) := by
  have hc : c%2 = 1 := by
    by_cases h : c%2 = 1
    · exact h
    · exact False.elim (active hp (ha _ (by omega)))
  apply even_ratio _ _ (denom hp)
  · intro i hi
    rw [aligned_L, left_pos a (by omega)]
    apply ha
    omega
  · intro i hi
    rw [aligned_R, right]
    apply ha
    omega

theorem observed_orders (hp : First (euler a) (3*c+1)) (hu : IsUnit u) (m : Nat) :
    First (observe m u (models a)).minus (m+c) ∧
    First (observe m u (models a)).pos (m+c) := by
  obtain ⟨hp1, hm1, _⟩ := (opposite_heads a c).mp hp
  exact ⟨observed_head hm1 hu m, observed_head hp1 hu m⟩

theorem observed_quotient (ha : Even a) (hp : First (euler a) (3*c+1))
    (hu : IsUnit u) (m : Nat) :
    H (align (m+c) (observe m u (models a))) = expand (quotient a c) := by
  obtain ⟨hp1, hm1, _⟩ := (opposite_heads a c).mp hp
  rw [observed_align (q := models a) hm1 hp1, H_factor (denom hp) hu, quotient_s ha hp]

theorem reading_criterion (ha : Even a) (hp : First (euler a) (3*c+1))
    (hb : Even b) (hs : First (euler b) (3*d+1))
    (hu : IsUnit u) (hv : IsUnit v) (m l n : Nat) :
    Rel n (align (m+c) (observe m u (models a))) (align (l+d) (observe l v (models b))) ↔
      Agree ((n+1)/2) (quotient a c) (quotient b d) := by
  obtain ⟨hp1, hm1, _⟩ := (opposite_heads a c).mp hp
  obtain ⟨tp1, tm1, _⟩ := (opposite_heads b d).mp hs
  rw [shifted_criterion (q := models a) (t := models b) hm1 hp1 (denom hp)
    tm1 tp1 (denom hs) hu hv, quotient_s ha hp, quotient_s hb hs, expand_agree]

theorem sharp (ha : Even a) (hp : First (euler a) (3*c+1))
    (hb : Even b) (hs : First (euler b) (3*d+1))
    (hu : IsUnit u) (hv : IsUnit v) (hf : First (diff (quotient a c) (quotient b d)) j)
    (m l n : Nat) :
    Rel n (align (m+c) (observe m u (models a))) (align (l+d) (observe l v (models b))) ↔
      n ≤ 2*j := by
  rw [reading_criterion ha hp hb hs hu hv, exact_cut hf]
  omega

theorem signed_contact (ha : Even a) (hp : First (euler a) (3*c+1))
    (hb : Even b) (hs : First (euler b) (3*d+1))
    (hu : IsUnit u) (hv : IsUnit v) (hf : First (diff (quotient a c) (quotient b d)) j)
    (m l : Nat) :
    let error := diff (H (align (m+c) (observe m u (models a))))
                      (H (align (l+d) (observe l v (models b))))
    First error (2*j) ∧ error (2*j) = diff (quotient a c) (quotient b d) j := by
  dsimp only
  rw [observed_quotient ha hp hu, observed_quotient hb hs hv]
  have h := (expand_agree (quotient a c) (quotient b d) (2*j)).mpr
    ((exact_cut hf _).mpr (by omega))
  refine ⟨⟨?_, ?_⟩, ?_⟩
  · intro i hi
    unfold diff
    rw [h i hi]
    grind
  · unfold diff
    rw [expand_at, expand_at]
    exact hf.2
  · unfold diff
    rw [expand_at, expand_at]

end Chapter15.Units
