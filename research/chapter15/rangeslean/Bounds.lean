import Std

namespace Chapter15.Ranges

-- The normalized negative-prefix derivative order and the normalized restart extra.
def x (h : Nat) : Rat :=
  match h with
  | 0 => 0
  | 1 => 10/3
  | 2 => 28/9
  | 3 => 106/27
  | 4 => 262/81
  | n+5 => (x (n+4)+6+(if (n+4)%3 = 2 then 1+1/3^((n+4) - ((n+4+1)/3+1)) else 0))/3

theorem pow_lo {n m : Nat} (h : m ≤ n) : (3:Rat)^m ≤ 3^n := by
  induction h with
  | refl => exact Rat.le_refl
  | @step i _ hi =>
    rw [Rat.pow_succ]
    have : 0 < (3:Rat)^i := Rat.pow_pos (by decide)
    grind

theorem tight (n : Nat) : 3 < x (n+4) ∧ x (n+4) < 7/2 ∧ ((n+4)%3 = 2 → x (n+4) < 19/6) := by
  induction n with
  | zero => decide +kernel
  | succ n ih =>
    change 3 < x (n+5) ∧ x (n+5) < 7/2 ∧ ((n+5)%3 = 2 → x (n+5) < 19/6)
    simp only [x]
    split
    next h =>
      let p := (n+4)-((n+4+1)/3+1)
      have hi : (3:Rat)^2 ≤ 3^p := pow_lo (by unfold p; omega)
      have hpos : 0 < (3:Rat)^p := Rat.pow_pos (by decide)
      have hlo : (0:Rat) < 1/3^p := (Rat.lt_div_iff hpos).mpr (by grind)
      have hhi : (1:Rat)/3^p < 1/8 := (Rat.div_lt_iff hpos).mpr (by grind)
      have : (n+5)%3 ≠ 2 := by omega
      have := ih.2.2 h
      grind
    next => grind

def y (h : Nat) : Rat :=
  if h = 1 then 8
  else if h%3 = 1 then 3+1/3^(h-((h+2)/3+1))
  else 0

theorem ratios {h : Nat} (hh : 1 ≤ h) :
    3 < x h ∧ x h < 4 ∧ 0 ≤ y h ∧ y h ≤ 8 ∧
    (4 ≤ h → x h < 7/2 ∧ y h ≤ 10/3) ∧ (h = 3 → y h = 0) := by
  by_cases h4 : 4 ≤ h
  · obtain ⟨n, en⟩ : ∃ n, h = n+4 := ⟨h-4, by omega⟩
    have ht := tight n
    rw [← en] at ht
    have : h ≠ 1 := by omega
    simp only [y, if_neg this]
    split
    next =>
      let p := h-((h+2)/3+1)
      have hi : (3:Rat)^1 ≤ 3^p := pow_lo (by unfold p; omega)
      have hp : 0 < (3:Rat)^p := Rat.pow_pos (by decide)
      have hlo : (0:Rat) < 1/3^p := (Rat.lt_div_iff hp).mpr (by grind)
      have hhi : (1:Rat)/3^p ≤ 1/3 := by
        have : ¬ (1:Rat)/3 < 1/3^p := by rw [Rat.lt_div_iff hp]; grind
        grind
      grind
    next => grind
  · have : h = 1 ∨ h = 2 ∨ h = 3 := by omega
    rcases this with rfl|rfl|rfl <;> decide +kernel

def D (x y : Rat) (j : Nat) : Rat := 9 + 3*y/2 + (x-94/13-y/2)/3^j

theorem D_bounds {a b : Rat} (j : Nat) (xa : 3 < a) (xb : a < 4)
    (ya : 0 ≤ b) (yb : b ≤ 8) : 4 < D a b j ∧ D a b j < 21 := by
  let t := a-94/13-b/2
  have ht : t < 0 := by unfold t; grind
  have hp : 0 < (3:Rat)^j := Rat.pow_pos (by decide)
  have h1 : (1:Rat) ≤ 3^j := by simpa using (pow_lo (Nat.zero_le j))
  have hlo : t ≤ t/3^j := by
    have hl := Rat.mul_le_mul_of_nonneg_left h1 (show 0 ≤ -t by grind)
    have : ¬ t/3^j < t := by rw [Rat.div_lt_iff hp]; grind
    grind
  have hhi : t/3^j < 0 := (Rat.div_lt_iff hp).mpr (by grind)
  unfold D
  grind

theorem nine_mono {m n : Nat} (h : m ≤ n) : (9:Rat)^m ≤ 9^n := by
  induction h with
  | refl => exact Rat.le_refl
  | @step i _ hi =>
    rw [Rat.pow_succ]
    have : 0 < (9:Rat)^i := Rat.pow_pos (by decide)
    grind

theorem D_scaled {h j : Nat} (hh : 1 ≤ h) (h0 : j = 0 → 3 ≤ h) :
    0 < D (x h) (y h) j / 9^j ∧ D (x h) (y h) j / 9^j < 9 := by
  obtain ⟨hx,hx',hy,hy',hs,he⟩ := ratios hh
  obtain ⟨lo,hi⟩ := D_bounds j hx hx' hy hy'
  have hp : 0 < (9:Rat)^j := Rat.pow_pos (by decide)
  rw [Rat.lt_div_iff hp, Rat.div_lt_iff hp]
  by_cases hj : j = 0
  · have := h0 hj
    subst j
    unfold D
    simp only [Rat.pow_zero]
    grind
  · have : (9:Rat) ≤ 9^j := by simpa using (nine_mono (show 1 ≤ j by omega))
    grind

theorem decay {j k : Nat} {a b : Rat} (h : j < k) (ha : 4 < a) (hb : b < 21) :
    b/9^k < a/9^j := by
  have hp : 0 < (9:Rat)^j := Rat.pow_pos (by decide)
  have hq : 0 < (9:Rat)^k := Rat.pow_pos (by decide)
  have hm := nine_mono (show j+1 ≤ k from h)
  rw [Rat.pow_succ] at hm
  have hl := Rat.mul_lt_mul_of_pos_right ha hq
  have hu := Rat.mul_lt_mul_of_pos_right hb hp
  rw [Rat.div_lt_iff hq, Rat.mul_comm (a / _)]
  apply Rat.lt_of_mul_lt_mul_right _ (Rat.le_of_lt hp)
  rw [Rat.mul_assoc ((9:Rat)^k), Rat.div_mul_cancel (by grind)]
  grind

end Chapter15.Ranges
