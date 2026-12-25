import WittCarryAtlas.Precision16.Fifth

/-! Numerically propagated exclusive ghost precision windows. -/
noncomputable section
open Polynomial
namespace WittCarryAtlas.Transport
open Witt Ternary

def lim : ℕ → ℕ
  | 0 => 9
  | 1 => 21
  | 2 => 27
  | j+3 => 9*lim j

theorem lim_two (j : ℕ) : 3*lim j ≤ lim (j+2) := by
  match j with
  | 0 => decide
  | 1 => decide
  | 2 => decide
  | j+3 =>
    have h := lim_two j
    rw [lim, show j+3+2 = j+2+3 by omega, lim]
    omega

def cap (b : ZMod 3) (j : ℕ) := if b = 0 then 3^(j+1) else lim j

theorem cap_two (b : ZMod 3) (j : ℕ) : 3*cap b j ≤ cap b (j+2) := by
  unfold cap
  split
  · rw [show j+2+1 = j+1+2 by omega, pow_add 3 (j+1) 2]
    omega
  · exact lim_two j

def winRev : List (ZMod 3) → ℕ → ℕ
  | [], j => min (lim j) (3^(j+1))
  | b::u, j => min (winRev u (j+1)) (cap b j * (A u.reverse).natTrailingDegree)

def win (w : List (ZMod 3)) := winRev w.reverse

theorem win_append (w : List (ZMod 3)) (b : ZMod 3) (j : ℕ) :
    win (w++[b]) j = min (win w (j+1)) (cap b j * (A w).natTrailingDegree) := by
  simp [win, winRev]

theorem win_two (w : List (ZMod 3)) (j : ℕ) : 3*win w j ≤ win w (j+2) := by
  unfold win
  generalize w.reverse = u
  induction u generalizing j with
  | nil =>
    simp only [winRev]
    rw [show j+2+1 = j+1+2 by omega, pow_add 3 (j+1) 2]
    have h := lim_two j
    omega
  | cons b u ih =>
    simp only [winRev]
    have h := Nat.mul_le_mul_right (A u.reverse).natTrailingDegree (cap_two b j)
    rw [mul_assoc] at h
    rw [show j+2+1 = j+1+2 by omega]
    have := ih (j+1)
    omega

def Windows (w : List (ZMod 3)) (d : ℕ) := 8*d ≤ win w 1 ∧ 12*d ≤ win w 2

theorem Windows.step {w : List (ZMod 3)} {b : ZMod 3} {d : ℕ}
    (h : Windows w d) (hb : IsSign b) (ha : HasOrder (A w) d)
    (ht : HasOrder (B w) (2*d)) (hd : 0 < d) :
    Windows (w++[0,b]) (2*d) := by
  have hn : b ≠ 0 := by rcases hb with he | he <;> simp [he]
  have hv : Van (2*d) (B w) := ht.ge
  have hx : HasOrder (A (w++[0])) d := by
    rw [A, U_append_zero]
    exact exact_add ha (hv.lower (by omega))
  have h1 : 3*win w 1 ≤ win w 3 := win_two w 1
  have h2 : 3*win w 2 ≤ win w 4 := win_two w 2
  obtain ⟨lo,hi⟩ := h
  rw [show w++[0,b] = (w++[0])++[b] by simp]
  simp only [Windows, win_append, cap, if_neg hn, if_true,
    natTrailingDegree_eq_of_trailingDegree_eq_some ha,
    natTrailingDegree_eq_of_trailingDegree_eq_some hx]
  norm_num [lim]
  omega

end WittCarryAtlas.Transport
