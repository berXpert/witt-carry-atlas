import Degrees

namespace Chapter15.Joint
open Chapter15.Increments

-- Offset cap for unequal placements. The argument is the smaller placement.
def cross (h : Nat) :=
  if h < 4 then 16 else if h = 4 then 172
  else if h%3 = 1 then a h - 4*3^(h-1) else 2*B h - a h + 2

theorem cross_large {h : Nat} (hh : 5 ≤ h) : cross h < B h := by
  have hp := prefix_bounds (h := h) (by omega)
  have hl := scale_low (h := h) (by omega)
  simp only [cross, if_neg (show ¬ h < 4 by omega), if_neg (show h ≠ 4 by omega)]
  split
  · obtain ⟨n, rfl⟩ : ∃ n, h = n+5 := ⟨h-5, by omega⟩
    have := prefix_bounds (h := n+4) (by omega)
    have hs : B (n+5) = 3 * B (n+4) := scale _
    have hn : (n+4)%3 ≠ 2 := by omega
    rw [a, if_neg hn, show n+5-1 = n+4 by omega]
    have : B (n+4) = 2*3^(n+4) := rfl
    omega
  · omega

theorem cross_bound {h k : Nat} (hh : 1 ≤ h) (hk : h+2 ≤ k) :
    3 * cross h ≤ 5 * B (k-1) := by
  have hs := scale_mono (h := h+1) (g := k-1) (by omega)
  rw [scale] at hs
  by_cases h5 : 5 ≤ h
  · have := cross_large h5
    omega
  · by_cases h4 : h = 4
    · subst h
      have : 3*cross 4 ≤ 15*B 4 := by decide
      omega
    · have := scale_low hh
      rw [cross, if_pos (by omega)]
      omega

-- A distinct pair at placements h and g with first differing degree j in z.
def ContactRule (k h g j : Nat) : Prop :=
  if h = g then j = degree h (k-h) else 6*j ≤ cross (min h g) + 2

def depth (k : Nat) := degree (k-1) 1

variable {k h g j : Nat}

theorem last_offset (hk : 2 ≤ k) :
    6 * depth k = first (k-1) + 2 :=
  exact_degree (h := k-1) (v := 1) (by omega) (by decide)

theorem other_contact (hh : 1 ≤ h) (hk : h < k) (hg : 1 ≤ g) (hl : g < k)
    (hc : ContactRule k h g j) (hn : ¬(h = k-1 ∧ g = k-1)) :
    18*j ≤ 5*B (k-1) + 6 := by
  unfold ContactRule at hc
  split at hc
  · subst g
    have hb := other_bound (v := k-h) hh (by omega)
    rw [show h+(k-h)-1 = k-1 by omega] at hb
    have he := exact_degree (v := k-h) hh (by omega)
    omega
  · have := cross_bound (h := min h g) (k := k) (by omega) (by omega)
    omega

theorem maximum (hh : 1 ≤ h) (hk : h < k) (hg : 1 ≤ g) (hl : g < k)
    (hc : ContactRule k h g j) :
    j ≤ depth k ∧ (j = depth k ↔ h = k-1 ∧ g = k-1) := by
  by_cases he : h = k-1 ∧ g = k-1
  · rw [he.1, he.2, ContactRule, if_pos rfl, show k-(k-1) = 1 by omega] at hc
    unfold depth
    omega
  · have := other_contact hh hk hg hl hc he
    have := first_bound (h := k-1) (by omega)
    have := last_offset (k := k) (by omega)
    omega

end Chapter15.Joint
