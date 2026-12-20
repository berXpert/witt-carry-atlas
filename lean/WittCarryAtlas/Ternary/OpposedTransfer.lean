import WittCarryAtlas.Ternary.BoundaryDigits
import Mathlib.Tactic.LinearCombination
import Mathlib.LinearAlgebra.Matrix.Determinant.Basic

/-! # Transfer for the middle block. The newest appended pair is stored first. -/

noncomputable section
open Polynomial

namespace WittCarryAtlas.Ternary
open Witt
local notation "𝔽" => ZMod 3
local notation "𝒫" => Polynomial (ZMod 3)
local notation "Steps" => List (𝔽 × 𝔽)

local notation "Mat" => Matrix (Fin 2) (Fin 2) 𝒫

def endDigit (b : 𝔽) : Steps → 𝔽
  | [] => b
  | (_,c)::_ => c

def balance (a b : 𝔽) : Steps → 𝔽
  | [] => a-b
  | (_,c)::l => balance a b l - c

def middle (a b : 𝔽) : Steps → List 𝔽
  | [] => [a,b]
  | (h,c)::l => middle a b l ++ [h,c]

def validSteps (l : Steps) := ∀ p ∈ l, p.1 ≠ 0 ∧ p.2 ≠ 0

/-- The coefficient of z in the increment of V, with scalar labels u,t. -/
def increment (a b h m u t : 𝔽) (e v : 𝒫) : 𝒫 :=
  C ((b-h*m^2)*u+h*m*t) + C (h*m)*e - C (a*b)*v

def transferState (a b u t : 𝔽) : Steps → 𝒫 × 𝒫
  | [] => (0,0)
  | (h,c)::l =>
    let p := transferState a b u t l
    let v := p.2 + X * increment a (endDigit b l) h (balance a b l) u t p.1 p.2
    (p.1 - C (a*c) * v, v)

def stepMatrix (a b h c m : 𝔽) : Mat :=
  let r := C (h*m)*X
  let s := 1-C (a*b)*X
  !![1-C (a*c)*r, -C (a*c)*s; r, s]

def transfer (a b : 𝔽) : Steps → Mat
  | [] => 1
  | (h,c)::l => stepMatrix a (endDigit b l) h c (balance a b l) * transfer a b l

variable {a b h c : 𝔽} {l : Steps}

theorem middle_spec (a b : 𝔽) (l : Steps) :
    (middle a b l).length = 2*l.length+2 ∧ (middle a b l).headD 0 = a ∧
    (0 ∉ middle a b l ↔ a ≠ 0 ∧ b ≠ 0 ∧ validSteps l) ∧
    a - evenSum (middle a b l) = balance a b l := by
  induction l with
  | nil =>
    have he : evenSum [a,b] = b := by
      rw [show [a,b] = [a] ++ [b] by rfl, evenSum_append,
        show [a] = [] ++ [a] by rfl, evenSum_append]
      simp [evenSum]
    simp [middle, List.headD, he, balance, validSteps, ne_comm]
  | cons p l ih =>
    obtain ⟨h,c⟩ := p
    obtain ⟨hn,ht,hu,he⟩ := ih
    have hm : middle a b l ≠ [] := by intro e; rw [e] at hn; simp at hn
    rw [middle, show middle a b l ++ [h,c] = middle a b l ++ [h] ++ [c] by simp]
    refine ⟨by simp [hn]; omega, ?_, ?_, ?_⟩
    · apply Eq.trans _ ht
      generalize middle a b l = w at *
      cases w <;> simp_all [List.headD]
    · simp only [List.mem_append, List.mem_singleton, not_or, hu]
      simp only [validSteps, List.forall_mem_cons, ne_comm] at *
      tauto
    · rw [evenSum_append, evenSum_append, List.length_append, List.length_singleton, hn,
        if_neg (by omega), if_pos (by omega), add_zero, balance, ← he]; ring

theorem middle_mu (a b : 𝔽) (l : Steps) : mu (middle a b l) = balance a b l := by
  obtain ⟨hn,ht,_,he⟩ := middle_spec a b l
  rw [mu, hn, if_neg (by omega), ht, he]

private theorem sq_one (ha : a ≠ 0) : a^2 = 1 :=
  (show ∀ x : 𝔽, x ≠ 0 → x^2 = 1 by decide) a ha

theorem transfer_linear (ha : a ≠ 0) (b u t : 𝔽) (l : Steps) :
    let p := transferState a b u t l
    let M := transfer a b l
    let x := C (t-(a-b)*u)
    let y := C (-(a*u))
    p.1 + C t - C (balance a b l * u) = M 0 0*x + M 0 1*y ∧
    p.2 - C (a*u) = M 1 0*x + M 1 1*y := by
  have ha2 : (C a : 𝒫)^2 = 1 := by rw [← map_pow, sq_one ha, map_one]
  induction l with
  | nil => simp [transferState, transfer, balance, sub_eq_add_neg]
  | cons p l ih =>
    obtain ⟨h,c⟩ := p
    dsimp only at ih ⊢
    obtain ⟨hx,hy⟩ := ih
    simp [transferState, transfer, stepMatrix, Matrix.mul_apply, Fin.sum_univ_two, balance, increment] at hx hy ⊢
    constructor
    · linear_combination (1-C a*C c*(C h*C (balance a b l)*X))*hx -
        C a*C c*(1-C a*C (endDigit b l)*X)*hy +
        (C a*C c*C (endDigit b l)*X*C u - C c*C u)*ha2
    · linear_combination C h*C (balance a b l)*X*hx +
        (1-C a*C (endDigit b l)*X)*hy - C (endDigit b l)*X*C u*ha2

theorem transfer_det (a b : 𝔽) (l : Steps) (h c : 𝔽) :
    (transfer a b ((h,c)::l)).det =
      (1-C (a*endDigit b l)*X) * (transfer a b l).det := by
  rw [transfer, Matrix.det_mul, stepMatrix, Matrix.det_fin_two]
  simp; left; ring

theorem transfer_det_degree (ha : a ≠ 0) (hb : b ≠ 0) (hv : validSteps l) :
    (transfer a b l).det ≠ 0 ∧ (transfer a b l).det.natDegree = l.length := by
  induction l with
  | nil => simp [transfer]
  | cons p l ih =>
    obtain ⟨h,c⟩ := p
    obtain ⟨hn,hd⟩ := ih fun q hq => hv q (by simp [hq])
    have hu : endDigit b l ≠ 0 := by
      cases l with
      | nil => exact hb
      | cons q l => exact (hv q (by simp)).2
    have he : (1-C (a*endDigit b l)*X : 𝒫).natDegree = 1 := by
      rw [← natDegree_neg, neg_sub, ← map_one (C : 𝔽 →+* 𝒫), natDegree_sub_C,
        natDegree_C_mul_X _ (mul_ne_zero ha hu)]
    have hz : (1-C (a*endDigit b l)*X : 𝒫) ≠ 0 := by intro h; rw [h] at he; simp at he
    rw [transfer_det, natDegree_mul hz hn, he, hd, List.length_cons, add_comm]
    exact ⟨mul_ne_zero hz hn, rfl⟩


theorem transfer_bounds (a b u t : 𝔽) (l : Steps) :
    let p := transferState a b u t l
    p.1.natDegree ≤ l.length ∧ p.2.natDegree ≤ l.length ∧
    p.1.coeff 0 = 0 ∧ p.2.coeff 0 = 0 := by
  induction l with
  | nil => simp [transferState]
  | cons p l ih =>
    obtain ⟨h,c⟩ := p
    obtain ⟨he,hv,he0,hv0⟩ := ih
    simp only [transferState, List.length_cons]
    generalize transferState a b u t l = w at *
    have hd : (increment a (endDigit b l) h (balance a b l) u t w.1 w.2).natDegree ≤ l.length :=
      (natDegree_sub_le _ _).trans (max_le
        ((natDegree_add_le _ _).trans (max_le (by rw [natDegree_C]; omega) ((natDegree_C_mul_le _ _).trans he)))
        ((natDegree_C_mul_le _ _).trans hv))
    have hi := (natDegree_add_le w.2 (X * increment a (endDigit b l) h
      (balance a b l) u t w.1 w.2)).trans (max_le (hv.trans (Nat.le_succ _))
      ((natDegree_mul_le ..).trans (by rw [natDegree_X]; omega)))
    refine ⟨(natDegree_sub_le _ _).trans (max_le (he.trans (Nat.le_succ _))
      ((natDegree_C_mul_le _ _).trans hi)), hi, ?_, ?_⟩ <;> simp [he0,hv0]

private theorem undo {u t : 𝔽} (hac : a*c ≠ 0)
    (he : (transferState a b u t ((h,c)::l)).1 = 0) :
    (transferState a b u t ((h,c)::l)).2.natDegree ≤ l.length := by
  rw [← natDegree_C_mul_of_isUnit (isUnit_iff_ne_zero.mpr hac)]
  rw [transferState, sub_eq_zero] at he
  rw [transferState, ← he]
  exact (transfer_bounds a b u t l).1

/-- The two actual label trajectories have determinant a times the transfer
determinant, even away from cancellation. -/
theorem label_det (ha : a ≠ 0) (b : 𝔽) (l : Steps) :
    let p := transferState a b 1 0 l
    let q := transferState a b 0 1 l
    (p.1-C (balance a b l))*q.2 - (q.1+1)*(p.2-C a) = C a * (transfer a b l).det := by
  have hu := transfer_linear ha b 1 0 l
  have ht := transfer_linear ha b 0 1 l
  simp at hu ht
  dsimp only
  rw [hu.1, hu.2, ht.1, ht.2, Matrix.det_fin_two]
  ring

theorem label_nonzero (ha : a ≠ 0) (hb : b ≠ 0) (hv : validSteps l) (hn : l ≠ []) :
    (transferState a b 1 0 l).1 ≠ 0 ∨ (transferState a b 0 1 l).1 ≠ 0 := by
  by_contra! he
  have hd := (transfer_det_degree ha hb hv).2
  have ht := label_det ha b l
  dsimp only at ht
  rw [he.1, he.2, zero_sub, zero_add, one_mul, ← map_neg] at ht
  cases l with
  | nil => contradiction
  | cons p l =>
    obtain ⟨h,c⟩ := p
    have hac := mul_ne_zero ha (hv (h,c) (by simp)).2
    have hu := undo hac he.1
    have hq := undo hac he.2
    have hh := (natDegree_sub_le _ _).trans (max_le
      ((natDegree_C_mul_le (-(balance a b ((h,c)::l))) _).trans hq)
      (show ((transferState a b 1 0 ((h,c)::l)).2-C a).natDegree ≤ l.length by
        rw [natDegree_sub_C]; exact hu))
    rw [ht, natDegree_C_mul_of_isUnit (isUnit_iff_ne_zero.mpr ha), hd, List.length_cons] at hh
    omega

/-- U is tested before T at each index. -/
def selected (g f : 𝒫) (j : ℕ) (family : ℕ) (x : 𝔽) :=
  x ≠ 0 ∧ (∀ i < j, g.coeff i = 0 ∧ f.coeff i = 0) ∧
  (family = 1 ∧ g.coeff j = x ∨ family = 2 ∧ g.coeff j = 0 ∧ f.coeff j = x)

theorem selected_unique {g f : 𝒫} {j k r s : ℕ} {x y : 𝔽}
    (h : selected g f j r x) (h' : selected g f k s y) :
    j = k ∧ r = s ∧ x = y := by
  rcases lt_trichotomy j k with hl|rfl|hl
  · obtain ⟨hg,hf⟩ := h'.2.1 _ hl
    rcases h with ⟨hx,_,⟨_,he⟩|⟨_,_,he⟩⟩ <;> simp_all
  · rcases h with ⟨hx,_,⟨rfl,he⟩|⟨rfl,hg,he⟩⟩ <;>
      rcases h' with ⟨hy,_,⟨rfl,he'⟩|⟨rfl,hg',he'⟩⟩ <;> simp_all
  · obtain ⟨hg,hf⟩ := h.2.1 _ hl
    rcases h' with ⟨hx,_,⟨_,he⟩|⟨_,_,he⟩⟩ <;> simp_all

theorem selected_exists (ha : a ≠ 0) (hb : b ≠ 0) (hv : validSteps l) (hn : l ≠ []) :
    ∃ j r x, 1 ≤ j ∧ j ≤ l.length ∧
      selected (transferState a b 1 0 l).1 (transferState a b 0 1 l).1 j r x := by
  have ⟨hg,_,hg0,_⟩ := transfer_bounds a b 1 0 l
  have ⟨hf,_,hf0,_⟩ := transfer_bounds a b 0 1 l
  have he := label_nonzero ha hb hv hn
  generalize (transferState a b 1 0 l).1 = g at *
  generalize (transferState a b 0 1 l).1 = f at *
  have hex : ∃ j, g.coeff j ≠ 0 ∨ f.coeff j ≠ 0 := by
    by_contra! h
    exact he.elim (fun e => e (Polynomial.ext fun i => by simp [(h i).1]))
      (fun e => e (Polynomial.ext fun i => by simp [(h i).2]))
  let j := Nat.find hex
  have hj : g.coeff j ≠ 0 ∨ f.coeff j ≠ 0 := Nat.find_spec hex
  have h1 : 1 ≤ j := by by_contra! h; simp [show j=0 by omega,hg0,hf0] at hj
  have h2 : j ≤ l.length := by
    by_contra! h
    simp [natDegree_le_iff_coeff_eq_zero.mp hg j h,
      natDegree_le_iff_coeff_eq_zero.mp hf j h] at hj
  have h0 : ∀ i < j, g.coeff i = 0 ∧ f.coeff i = 0 := by
    intro i hi
    simpa using Nat.find_min hex hi
  by_cases hz : g.coeff j = 0
  · exact ⟨j,2,_,h1,h2,hj.resolve_left (not_not.mpr hz),h0,.inr ⟨rfl,hz,rfl⟩⟩
  exact ⟨j,1,_,h1,h2,hz,h0,.inl ⟨rfl,rfl⟩⟩


/-- Two four-digit centers agree in the T-first correction only after
the U coefficient has been checked. -/
theorem transfer_four :
    (transferState 1 (-1) 1 0 [(1,-1)]).1 = X ∧
    (transferState 1 (-1) 0 1 [(1,-1)]).1 = -X ∧
    (transferState 1 (-1) 1 0 [(-1,-1)]).1 = 0 ∧
    (transferState 1 (-1) 0 1 [(-1,-1)]).1 = X := by
  norm_num [transferState, increment, balance, endDigit,
    show (1 : 𝔽) - -1 = -1 by decide, show (-1 : 𝔽) - 1 = 1 by decide]
  ring_nf
  simp [show (5 : 𝔽) = -1 by decide, show (2 : 𝔽) = -1 by decide,
    show (3 : 𝔽) = 0 by decide]

end WittCarryAtlas.Ternary
