import WittCarryAtlas.Ternary.RunLaw
import WittCarryAtlas.Ternary.Recurrence

/-! The one-run case of the run law classifies every zero-free tie. -/
open Polynomial
namespace WittCarryAtlas.Sign16
open Witt Ternary

abbrev Word := List (ZMod 3)
def beta (w : Word) := w.headD 0 - evenSum w

variable {w : Word} {p : ZMod 3} {k : ℕ}

private theorem unit (hp : IsSign p) : p ≠ 0 := by
  rcases hp with rfl | rfl <;> simp

private theorem head (hw : 0 ∉ w) (hn : w ≠ []) : w.headD 0 ≠ 0 := by
  cases w with
  | nil => contradiction
  | cons a l => simp only [List.headD]; intro h; subst a; simp at hw

private theorem extend (hw : 0 ∉ w) (hp : IsSign p) : 0 ∉ w ++ [p] := by
  simp [hw, (unit hp).symm]

private theorem single (hw : 0 ∉ w) (hn : w ≠ []) :
    (H w.length : ℕ∞) ≤ (A w).trailingDegree ∧ (A w).coeff (H w.length) = mu w := by
  have ht := W_run [] w rfl hw
  have hc := runs_run [] w rfl hn hw
  rw [List.nil_append, show W [] = 1 by rfl, one_mul] at ht
  rw [List.nil_append] at hc
  have h := run_law w
  rw [ht, hc, runSign_append, show runSign (runs []) ^ 2 = 1 by decide, mul_one] at h
  exact h

theorem odd_head (hw : 0 ∉ w) (hl : w.length = 2*k+1) :
    HasOrder (A w) (2*3^k) ∧ (A w).coeff (2*3^k) = -w.headD 0 := by
  have hn : w ≠ [] := by intro e; simp [e] at hl
  obtain ⟨h,c⟩ := single hw hn
  rw [mu, if_pos (by omega), hl, H_odd] at c
  rw [hl, H_odd] at h
  exact ⟨hasOrder_iff.mpr ⟨le_order_iff.mp h,c.trans_ne (neg_ne_zero.mpr (head hw hn))⟩,c⟩

theorem child (hw : 0 ∉ w) (hl : w.length = 2*k+1) (hp : IsSign p) :
    ((4*3^k : ℕ) : ℕ∞) ≤ (A (w++[p])).trailingDegree ∧
    (A (w++[p])).coeff (4*3^k) = beta w - p := by
  obtain ⟨h,c⟩ := single (extend hw hp) (by simp)
  have he : (w++[p]).length = 2*k+2 := by simp [hl]
  have ht : (w++[p]).headD 0 = w.headD 0 := by
    cases w <;> simp_all [List.headD]
  rw [mu, if_neg (by omega), ht, evenSum_append, if_pos (by omega), he, H_even] at c
  rw [he,H_even] at h
  exact ⟨h,by rw [c,beta,sub_add_eq_sub_sub]⟩

theorem odd_B (hw : 0 ∉ w) (hl : w.length = 2*k+1) :
    ((4*3^k : ℕ) : ℕ∞) ≤ (B w).trailingDegree ∧
    (B w).coeff (4*3^k) = beta w := by
  have ha := (odd_head hw hl).1
  obtain ⟨h,c⟩ := child hw hl (p:=1) (Or.inl rfl)
  have he : B w = A (w++[1]) + A w^2 := by
    rw [show A (w++[1]) = _ from U_append_sign w (Or.inl rfl),map_one,one_mul,sub_add_cancel]
  have hs := ha.sq.ge
  have hc := ha.coeff_sq
  rw [show 2*(2*3^k) = 4*3^k by omega] at hs hc
  have hu : (A w).coeff (2*3^k) ^ 2 = 1 := ZMod.pow_card_sub_one_eq_one ha.coeff_ne_zero
  rw [he,coeff_add,c,hc,hu,sub_add_cancel]
  exact ⟨order_add_ge h hs,rfl⟩

theorem odd_tie (hw : 0 ∉ w) (hl : w.length = 2*k+1) :
    HasOrder (B w) (2*(2*3^k)) ↔ beta w ≠ 0 := by
  obtain ⟨h,c⟩ := odd_B hw hl
  rw [show 2*(2*3^k) = 4*3^k by omega,hasOrder_iff,c]
  exact and_iff_right (le_order_iff.mp h)

theorem delayed (hw : 0 ∉ w) (hl : w.length = 2*k+1) (hp : IsSign p) :
    ((4*3^k : ℕ) : ℕ∞) < (A (w++[p])).trailingDegree ↔ p = beta w := by
  obtain ⟨h,c⟩ := child hw hl hp
  constructor
  · intro e
    exact (sub_eq_zero.mp (c.symm.trans (coeff_eq_zero_of_lt_trailingDegree e))).symm
  · intro e
    apply lt_of_le_of_ne h
    intro he
    have ho : HasOrder (A (w++[p])) (4*3^k) := he.symm
    exact ho.coeff_ne_zero (by rw [c,e,sub_self])

theorem ordinary (hw : 0 ∉ w) (hl : w.length = 2*k+1) (hp : IsSign p)
    (hn : p ≠ beta w) : HasOrder (A (w++[p])) (4*3^k) := by
  obtain ⟨h,c⟩ := child hw hl hp
  exact hasOrder_iff.mpr ⟨le_order_iff.mp h,c.trans_ne (sub_ne_zero.mpr hn.symm)⟩

end WittCarryAtlas.Sign16
