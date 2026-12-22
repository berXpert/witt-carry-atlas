import WittCarryAtlas.Witt.Experiment

/-! # Ternary response values at the two nonzero points -/

noncomputable section
open Polynomial WittVector

namespace WittCarryAtlas.Binomial
open Witt
local notation "𝔽" => ZMod 3
local notation "𝕎" => WittVector 3 𝔽

private def digits (w : List 𝔽) : 𝕎 :=
  WittVector.mk 3 fun i => w[i]?.getD 0

private theorem head_tail (a : 𝔽) (x : 𝕎) (i : ℕ) :
    (teichmuller 3 a + verschiebung x).coeff i =
      (teichmuller 3 a).coeff i + (verschiebung x).coeff i := by
  apply coeff_add_of_disjoint
  rintro (_ | n)
  · exact Or.inr (verschiebung_coeff_zero _)
  · exact Or.inl (teichmuller_coeff_pos _ _ _ (Nat.succ_pos n))

private theorem digits_cons (a : 𝔽) (w : List 𝔽) :
    digits (a :: w) = teichmuller 3 a + verschiebung (digits w) := by
  apply WittVector.ext
  rintro (_ | i)
  · rw [head_tail, teichmuller_coeff_zero, verschiebung_coeff_zero, add_zero]
    rfl
  · rw [head_tail, teichmuller_coeff_pos _ _ _ (Nat.succ_pos i), zero_add,
      verschiebung_coeff_succ]
    rfl

private theorem digits_pad (w : List 𝔽) : (digits w).coeff w.length = 0 := by
  change w[w.length]?.getD 0 = 0
  simp

private theorem eval_read (w : List 𝔽) (a : 𝔽) :
    (A w).eval a = (digits (1 :: w) + teichmuller 3 a).coeff (w.length+1) := by
  have he : WittVector.map (evalRingHom a) (input w) = digits (1 :: w) := by
    apply WittVector.ext
    rintro (_ | i)
    · rw [WittVector.map_coeff, input_zero, map_one]
      rfl
    · rw [WittVector.map_coeff, coe_evalRingHom]
      exact eval_C
  rw [A, U_eq_coeff, ← coe_evalRingHom, ← WittVector.map_coeff, map_add, he,
    map_teichmuller, coe_evalRingHom, eval_X]

private theorem neg_one : teichmuller 3 (-1 : 𝔽) = -1 := by
  have h : teichmuller 3 (-1 : 𝔽) ^ 2 = 1 := by rw [← map_pow, neg_sq, one_pow, map_one]
  refine (sq_eq_one_iff.mp h).resolve_left ?_
  intro e
  have h0 := congrArg (fun x : 𝕎 => x.coeff 0) e
  dsimp only at h0
  rw [teichmuller_coeff_zero, one_coeff_zero] at h0
  exact (by decide : (-1 : 𝔽) ≠ 1) h0

/-- At −1 the perturbation cancels the leading digit, leaving the padded tail. -/
theorem A_eval_neg_one (w : List 𝔽) : (A w).eval (-1) = 0 := by
  rw [eval_read, digits_cons, neg_one, map_one, add_right_comm, add_neg_cancel,
    zero_add, verschiebung_coeff_succ, digits_pad]

/-- The identity 1+1 = −1 + V(1) passes a unit carry to the tail. -/
private theorem pass (w : List 𝔽) :
    (digits (1 :: w) + 1).coeff (w.length+1) = (digits w + 1).coeff w.length := by
  have h : (1 : 𝕎) + 1 = teichmuller 3 (-1 : 𝔽) + verschiebung (1 : 𝕎) := by
    rw [neg_one, verschiebung_zmod]
    norm_num
  rw [digits_cons, map_one, add_right_comm, h, add_assoc, ← map_add, add_comm 1 (digits w),
    head_tail, teichmuller_coeff_pos _ _ _ (Nat.succ_pos _), zero_add, verschiebung_coeff_succ]

private theorem carry (w : List 𝔽) :
    (digits w + 1).coeff w.length = if ∀ x ∈ w, x = 1 then 1 else 0 := by
  induction w with
  | nil =>
    have hz : digits [] = 0 := by
      apply WittVector.ext
      intro i
      rw [zero_coeff]
      change ([] : List 𝔽)[i]?.getD 0 = 0
      simp
    simp [hz]
  | cons x w ih =>
    simp only [List.length_cons, List.forall_mem_cons]
    by_cases hx : x = 1
    · subst x
      simp only [pass, true_and, ih]
    rw [if_neg (fun h => hx h.1), digits_cons, add_right_comm]
    have h : x = 0 ∨ x = -1 := (by decide : ∀ x : 𝔽, x ≠ 1 → x = 0 ∨ x = -1) x hx
    rcases h with rfl | rfl
    · rw [teichmuller_zero, zero_add, ← map_one (teichmuller 3 : 𝔽 →* 𝕎), head_tail,
        teichmuller_coeff_pos _ _ _ (Nat.succ_pos _), zero_add, verschiebung_coeff_succ,
        digits_pad]
    · rw [neg_one, neg_add_cancel, zero_add, verschiebung_coeff_succ, digits_pad]

/-- A terminal carry at 1 survives exactly through a word of ones, including the empty word. -/
theorem A_eval_one (w : List 𝔽) : (A w).eval 1 = if ∀ x ∈ w, x = 1 then 1 else 0 := by
  rw [eval_read, map_one, pass, carry]

end WittCarryAtlas.Binomial
