import Bounds

namespace Chapter15.Ranges

inductive Band where
  | one | two | three | four | five | six
  deriving DecidableEq

def band (v : Nat) : Band :=
  if v = 1 then .one else if v = 2 then .two else if v = 3 then .three
  else if (v-4)%3 = 0 then .four else if (v-4)%3 = 1 then .five else .six

def width : Band → Nat → Nat
  | .one, _ => 1
  | .two, _ => 2
  | .three, _ => 3
  | .four, j => 4+3*j
  | .five, j => 5+3*j
  | .six, j => 6+3*j

theorem restore {v : Nat} (hv : 1 ≤ v) : width (band v) ((v-4)/3) = v := by
  unfold band
  repeat' first | split | (simp only [width]; omega)

def lower : Band → Rat
  | .one => -1/3
  | .two => -1/9
  | .three => 11/27
  | .four => 1/13
  | .five => 1/39
  | .six => 4/9 + 1/117

def upper : Band → Rat
  | .one => -1/6
  | .two => -1/18
  | .three => 23/54
  | .four => lower .four + 9/81
  | .five => lower .five + 9/243
  | .six => lower .six + 9/729

theorem separated (b c : Band) :
    b = c ∨ upper b < lower c ∨ upper c < lower b := by
  cases b <;> cases c <;> decide +kernel

def scaled (h j : Nat) : Rat := D (x h) (y h) j / 9^j

-- The six cases of the closed formula, normalized by q.
def score (h j : Nat) : Band → Rat
  | .one => (x h-4)/3
  | .two => (x h-4)/9
  | .three => (x h+8)/27
  | .four => lower .four + scaled h j / 81
  | .five => lower .five + scaled h j / 243
  | .six => lower .six + scaled h j / 729

theorem in_band {h j : Nat} {b : Band} (hh : 1 ≤ h) (hk : 9 ≤ h + width b j) :
    lower b < score h j b ∧ score h j b < upper b := by
  have hj : j = 0 → 3 ≤ h := by
    cases b <;> simp only [width] at hk <;> omega
  have ds : 0 < scaled h j ∧ scaled h j < 9 := D_scaled hh hj
  obtain ⟨hx, _, _, _, hs, _⟩ := ratios hh
  cases b <;> simp only [width, lower, upper, score] at * <;> grind

theorem scaled_decreases {h g j k : Nat} (hh : 1 ≤ h) (hg : 1 ≤ g) (hj : j < k) :
    scaled g k < scaled h j := by
  obtain ⟨xa, xb, ya, yb, _⟩ := ratios hh
  obtain ⟨xc, xd, yc, yd, _⟩ := ratios hg
  exact decay hj (D_bounds j xa xb ya yb).1 (D_bounds k xc xd yc yd).2

theorem same_width {h g j k : Nat} {b : Band} (hh : 1 ≤ h) (hg : 1 ≤ g)
    (he : score h j b = score g k b) : width b j = width b k := by
  by_cases hj : j = k
  · rw [hj]
  have hs : scaled h j ≠ scaled g k := by
    rcases Nat.lt_or_gt_of_ne hj with lt|gt
    · have := scaled_decreases hh hg lt
      grind
    · have := scaled_decreases hg hh gt
      grind
  cases b <;> simp only [width, score] at * <;> grind

def z (k h : Nat) : Rat := score h ((k-h-4)/3) (band (k-h))

theorem large {k h g : Nat} (hk : 9 ≤ k)
    (hh : 1 ≤ h) (hk₁ : h < k) (hg : 1 ≤ g) (hk₂ : g < k)
    (he : z k h = z k g) : h = g := by
  have wh := restore (v := k-h) (by omega)
  have wg := restore (v := k-g) (by omega)
  have rh := in_band (b := band (k-h)) (j := (k-h-4)/3) hh (by omega)
  have rg := in_band (b := band (k-g)) (j := (k-g-4)/3) hg (by omega)
  unfold z at he
  rcases separated (band (k-h)) (band (k-g)) with eq|lt|gt
  · rw [eq] at he wh
    have := same_width hh hg he
    omega
  · grind
  · grind

end Chapter15.Ranges
