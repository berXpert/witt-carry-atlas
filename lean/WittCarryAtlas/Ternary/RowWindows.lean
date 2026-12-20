import WittCarryAtlas.Ternary.RowAgreement

/-! # Inclusive windows. At index k ≥ 1 we store the actual cutoff r·4^(k−1). -/
noncomputable section
open Polynomial

namespace WittCarryAtlas.Ternary
open Witt
local notation "𝔽" => ZMod 3
local notation "𝒫" => Polynomial (ZMod 3)
variable {w : List 𝔽} {b a : 𝔽} {N k i j s t h n m : ℕ}

abbrev evenRows (w : List 𝔽) (k : ℕ) := wordGhost w (2*k)
abbrev oddRows (w : List 𝔽) (k : ℕ) := wordGhost w (2*k+1)

/-- The two scale factors give the cutoffs at k=1. The even family may
start later. No assertion is made at k=0. -/
def windows (w : List 𝔽) (s r u : ℕ) :=
  (∀ k ≥ s, rowAgree w (2*k) (r*4^(k-1))) ∧
  (∀ k ≥ 1, rowAgree w (2*k+1) (u*4^(k-1)))

variable {r u v : ℕ}

private theorem spacing_cut (b : 𝔽) (hj : 3 ≤ j) : 3*2^(j+1) < cutoff b j := by
  unfold cutoff
  split
  · rw [pow_succ 3,mul_comm 3, mul_lt_mul_iff_left₀ (by decide : 0 < (3 : ℕ))]
    induction j,hj using Nat.le_induction with
    | base => decide
    | succ j hj ih => rw [pow_succ 2, pow_succ 3]; omega
  · exact tripling_spacing_bound hj

private theorem even_cut (b : 𝔽) (hk : 2 ≤ k) : 24*4^(k-1) < cutoff b (2*k) := by
  have he := spacing_cut b (j := 2*k) (by omega)
  rw [show 2*k+1 = 2*(k-1)+3 by omega,pow_add, pow_mul] at he
  change 3*(4^(k-1)*8) < _ at he
  omega

private theorem odd_cut (b : 𝔽) (hk : 1 ≤ k) : 48*4^(k-1) < cutoff b (2*k+1) := by
  have he := spacing_cut b (j := 2*k+1) (by omega)
  rw [show 2*k+1+1 = 2*(k-1)+4 by omega,pow_add,pow_mul] at he
  change 3*(4^(k-1)*16) < _ at he
  omega

private theorem window_cut {c : ℕ} (hh : c*4^(k-1) < cutoff b j)
    (hr : r ≤ c*depth w) : r*4^(k-1) < cutoff b j*depth w := by
  apply lt_of_le_of_lt (Nat.mul_le_mul_right _ hr)
  rw [mul_right_comm]
  exact Nat.mul_lt_mul_of_pos_right hh (depth_pos w)

theorem windows.shift (ha : windows w s r u) (hs : s ≤ 2)
    (ht : 1 ≤ t) (hm : m ≤ u) (hn : n ≤ 4*r)
    (hx : m ≤ 24*depth w) (hy : n ≤ 48*depth w) :
    windows (w++[b]) t m n := by
  constructor
  · intro k hk
    apply rowAgree.shift ((ha.2 k (by omega)).mono (Nat.mul_le_mul_right _ hm))
    by_cases he : k = 1
    · subst k
      exact window_cut (c := 24) (by unfold cutoff; split <;> decide) hx
    exact window_cut (even_cut _ (by omega)) hx
  · intro k hk
    apply rowAgree.shift _ (window_cut (odd_cut _ hk) hy)
    rw [show 2*k+1+1 = 2*(k+1) by omega]
    apply (ha.1 _ (by omega)).mono
    apply (Nat.mul_le_mul_right _ hn).trans
    rw [mul_comm 4 r,mul_assoc,← pow_succ',Nat.sub_add_cancel hk,Nat.add_sub_cancel]

theorem windows.initial : windows [] 1 12 24 := by
  have h (b : 𝔽) (k : ℕ) (hk : 1 ≤ k) : 12*4^(k-1) < cutoff b (2*k) := by
    by_cases he : k = 1
    · subst k; unfold cutoff; split <;> decide
    have := even_cut b (k := k) (by omega)
    omega
  constructor
  · intro k hk
    exact rowAgree.initial (h 1 k hk) (h 0 k hk)
  · intro k hk
    have ho (b : 𝔽) : 24*4^(k-1) < cutoff b (2*k+1) := by have := odd_cut b hk; omega
    exact rowAgree.initial (ho 1) (ho 0)

/-- The extra comparison in the exceptional O case begins at index zero. -/
def wideOdd (w : List 𝔽) (h : ℕ) :=
  ∀ k, rowAgree w (2*k+1) (4*h*3^(k+1))

theorem windows.to_wideOdd (ha : windows w 1 (12*h) (24*h)) (hx : 4*h < 3*depth w) :
    wideOdd (w++[0]) h := by
  intro k
  apply rowAgree.shift
  · rw [show 2*k+1+1 = 2*(k+1) by omega]
    apply (ha.1 _ (by omega)).mono
    rw [Nat.add_sub_cancel,pow_succ]
    have hh := Nat.mul_le_mul_left (12*h) (Nat.pow_le_pow_left (by decide : 3 ≤ 4) k)
    ring_nf at hh ⊢; exact hh
  · change _ < 3^(2*k+1+1)*depth w
    rw [show 2*k+1+1 = k+1+(k+1) by omega,pow_add 3 (k+1) (k+1)]
    rw [mul_comm (4*h),mul_assoc]
    apply Nat.mul_lt_mul_of_pos_left _ (by positivity)
    have hp := Nat.pow_le_pow_right (by decide : 0 < 3) (show 1 ≤ k+1 by omega)
    have := Nat.mul_le_mul_right (depth w) hp
    omega


theorem AtWeight.expand_three {f : ℚ[X]} (ha : AtWeight f n a) :
    AtWeight (expand ℚ 3 f) (n*3) a := by
  intro i hi
  rw [coeff_expand (by decide : 0 < 3)]
  split
  · obtain ⟨z,hz,he⟩ := ha (i/3) (by omega)
    exact ⟨z,hz,by rw [he]; split_ifs <;> first | rfl | omega⟩
  · exact ⟨0,by simp,by rw [if_neg (by omega)]; simp⟩

theorem wideOdd.unit (ha : wideOdd w h) (hb : b ≠ 0) (hx : 4*h < 3*depth w)
    (hn : n ≤ 4*h) (hf : AtWeight (wordGhost (w++[b]) 0) n a) (k : ℕ) :
    AtWeight (evenRows (w++[b]) k) (n*3^k) a := by
  induction k with
  | zero => simpa [evenRows] using hf
  | succ k ih =>
    rw [evenRows,Nat.mul_succ,pow_succ,← mul_assoc]
    apply ih.expand_three.congr
    apply rowAgree.shift ((ha k).mono (by rw [mul_assoc,← pow_succ]; exact Nat.mul_le_mul_right _ hn))
    rw [cutoff,if_neg hb]
    have ht := Nat.mul_le_mul_right (depth w) (tripling_parity_bound k).1
    apply lt_of_lt_of_le _ ht
    have hh := Nat.mul_lt_mul_of_pos_right (show 3*n < 9*depth w by omega) (show 0 < 3^k by positivity)
    ring_nf at hh ⊢; exact hh

end WittCarryAtlas.Ternary
