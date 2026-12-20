import WittCarryAtlas.Witt.Nonvanishing
import WittCarryAtlas.Ternary.RunWindows

/-! # Single-zero gaps. Keep empty blocks so two zeros break adjacency. -/

noncomputable section
open Polynomial

namespace WittCarryAtlas.Ternary
open Witt

/-- Newest block first, digits inside each block still in reading order. -/
def blocks (w : List (ZMod 3)) : List (List (ZMod 3)) :=
  w.foldl (fun l b => if b = 0 then [] :: l else (l.headD [] ++ [b]) :: l.tail) [[]]

def validBlocks (l : List (List (ZMod 3))) := ∀ R ∈ l, (0 : ZMod 3) ∉ R

/-- Reassemble the prefix, closing every block with one zero. -/
def baseWord : List (List (ZMod 3)) → List (ZMod 3)
  | [] => []
  | R::l => baseWord l ++ R ++ [0]

theorem blocks_spec (w : List (ZMod 3)) :
    validBlocks (blocks w) ∧ baseWord (blocks w) = w ++ [0] ∧ blocks w ≠ [] := by
  induction w using List.reverseRec with
  | nil => simp [blocks, baseWord, validBlocks]
  | append_singleton w b ih =>
    have ht : blocks (w ++ [b]) =
        if b = 0 then [] :: blocks w else ((blocks w).headD [] ++ [b]) :: (blocks w).tail := by
      simp [blocks, List.foldl_append]
    rw [ht]
    rcases ih with ⟨hv,he,hn⟩
    by_cases hb : b = 0
    · subst b; simp [validBlocks, baseWord, he]; exact hv
    · cases h : blocks w with
      | nil => contradiction
      | cons R l =>
        rw [h, baseWord] at he
        rw [h] at hv
        have hw := List.append_cancel_right he
        simp [hb, validBlocks, baseWord, List.headD, ← List.append_assoc, hw,
          Ne.symm hb] at hv ⊢
        exact hv

theorem base_boundary (l : List (List (ZMod 3))) : activeRun (baseWord l) = [] := by
  cases l with
  | nil => rfl
  | cons R l => exact (scan_zero _).2

theorem base_weight {R : List (ZMod 3)} (l : List (List (ZMod 3))) (hu : 0 ∉ R) :
    W (baseWord (R::l)) = W (baseWord l) * H R.length := by
  rw [baseWord, W_zero, W_run _ _ (base_boundary _) hu]

/-- The new block is paired with the most recent block across its delimiter. -/
abbrev paired (R : List (ZMod 3)) (l : List (List (ZMod 3))) :=
  posEven (l.headD []).length ∧ posEven R.length

def hasPair : List (List (ZMod 3)) → Prop
  | [] => False
  | R::l => paired R l ∨ hasPair l

def crossing (R : List (ZMod 3)) (l : List (List (ZMod 3))) : (ZMod 3)[X] :=
  if paired R l then
    C (-(l.headD []).headD 0) * A (baseWord l.tail) ^ H ((l.headD []).length+R.length+1)
  else 0

variable {R : List (ZMod 3)} {l : List (List (ZMod 3))} {N : ℕ}

theorem pair_weight (hv : validBlocks l) (hp : paired R l) :
    8 * (W (baseWord l.tail) * H ((l.headD []).length+R.length+1)) =
      9 * (W (baseWord l) * H R.length) := by
  have h := H_gap_pair hp.1 hp.2
  cases l with
  | nil => simp [paired, posEven] at hp
  | cons S l =>
    rw [base_weight l (hv S (by simp))]
    simp only [List.tail_cons, List.headD] at h ⊢
    rw [mul_left_comm 8, h]; ring

theorem ghost_crossing_wide (hv : validBlocks l) (hr : R ≠ [])
    (hN : 2*N < 3*(W (baseWord l) * H R.length)) :
    Through N (wordGhost (baseWord l) R.length) (crossing R l) := by
  have hj := List.length_pos_iff.mpr hr
  cases l with
  | nil =>
    rw [crossing, if_neg (by simp [paired, posEven]), baseWord]
    rw [show W (baseWord []) = 1 by rfl, one_mul] at hN
    exact ghost_empty_gap hj (by omega)
  | cons S l =>
    have hs := hv S (by simp)
    have h := pair_weight (R := R) hv
    rw [baseWord, W_zero] at hN
    rw [baseWord]
    apply Through.transfer _ (ghost_after_zero _ hj (by omega))
    rw [crossing]
    split
    · rename_i hp
      specialize h hp
      simp only [List.headD, List.tail_cons, baseWord, W_zero] at h
      have ht : posEven S.length ∧ posEven R.length := hp
      unfold posEven at ht
      simp only [List.headD, List.tail_cons, add_assoc] at h ⊢
      exact ghost_odd_window (base_boundary _) S (List.ne_nil_of_length_pos ht.1.1)
        hs (by omega) (by omega)
    · rename_i hp
      apply ghost_shift_gap _ _ _ (by omega)
      rw [(scan_run _ _ hs).2, base_boundary, List.nil_append]
      exact hp

theorem ghost_crossing (hv : validBlocks l) (hr : R ≠ [])
    (hN : 6*N < 7*(W (baseWord l) * H R.length)) :
    Through N (wordGhost (baseWord l) R.length) (crossing R l) := by
  exact ghost_crossing_wide hv hr (by omega)

/-- Includes the closing zero. Empty blocks simply preserve the window. -/
theorem block_window (hv : validBlocks l) (hr : R ≠ []) (hu : 0 ∉ R)
    (hN : 6*N < 7*(W (baseWord l) * H R.length)) :
    ∀ i ≤ N, (A (baseWord (R::l))).coeff i =
      (crossing R l + C (mu R) * A (baseWord l) ^ H R.length).coeff i := by
  have h := A_run_window (base_boundary _) R hr hu hN (ghost_crossing hv hr hN)
    (fun h => by rw [crossing, if_neg (by unfold paired posEven; omega)])
  intro i hi
  rw [baseWord, A_trailing_zero _ (N := N) (by rw [W_run _ _ (base_boundary _) hu]; omega) i hi]
  exact h i hi


theorem base_coeff (hr : R ≠ []) (hu : 0 ∉ R) :
    (A (baseWord (R::l))).coeff (W (baseWord (R::l))) =
      mu R * (A (baseWord l)).coeff (W (baseWord l)) ^ 2 := by
  rw [baseWord, coeff_W_zero, coeff_W_run _ _ (base_boundary _) hr hu]

theorem crossing_below (hv : validBlocks l) (h : 8*N < 9*(W (baseWord l) * H R.length)) :
    (crossing R l).coeff N = 0 := by
  rw [crossing]
  split
  · rename_i hp
    have he := pair_weight hv hp
    rw [coeff_C_mul, le_order_iff.mp (order_pow_ge (f := A (baseWord l.tail))
      (run_law _).1 _) N (by rw [mul_comm]; omega), mul_zero]
  · simp

private theorem scale_pow {x : (ZMod 3)[X]} {a b m : ℕ} (ha : 0 < a)
    (h : ∀ i, a*i < b*m → x.coeff i = 0) (k : ℕ)
    (hi : a*N < b*(m*k)) : (x^k).coeff N = 0 := by
  let t := (b*m+a-1)/a
  have he : (t : ℕ∞) ≤ x.trailingDegree := by
    refine le_order_iff.mpr fun i hit => h i ?_
    rw [Nat.mul_comm]
    have := (Nat.lt_div_iff_mul_lt ha).mp hit
    omega
  apply le_order_iff.mp (order_pow_ge he k)
  have ht : b*m ≤ t*a := by
    have hh := (Nat.div_lt_iff_lt_mul ha).mp (show (b*m+a-1)/a < t+1 from Nat.lt_succ_self _)
    rw [Nat.add_mul, one_mul] at hh
    omega
  apply lt_of_mul_lt_mul_left _ (Nat.zero_le a)
  calc
    _ < b * (m*k) := hi
    _ = b*m*k := by ring
    _ ≤ t*a*k := Nat.mul_le_mul_right _ ht
    _ = _ := by ring

private theorem blocks_gap (hv : validBlocks l) {a b : ℕ}
    (h : a = 8 ∧ b = 9 ∨ a = 6 ∧ b = 7 ∧ ¬hasPair l)
    (hc : (A (baseWord l)).coeff (W (baseWord l)) = 0) :
    ∀ i, a*i < b*W (baseWord l) → (A (baseWord l)).coeff i = 0 := by
  induction l with
  | nil =>
    have ht := coeff_W_all_zero 0
    change (A (baseWord [])).coeff (W (baseWord [])) = -1 at ht
    rw [ht] at hc
    simp at hc
  | cons R l ih =>
    have hu := hv R (by simp)
    have hv' : validBlocks l := fun S hs => hv S (List.mem_cons_of_mem _ hs)
    rw [hasPair] at h
    specialize ih hv' (by rcases h with h|⟨rfl,rfl,hn⟩
                          · exact .inl h
                          · exact .inr ⟨rfl,rfl,fun he => hn (.inr he)⟩)
    intro i hi
    have hw : 6*i < 7 * (W (baseWord l) * H R.length) := by
      rw [base_weight l hu] at hi
      rcases h with ⟨rfl,rfl⟩|⟨rfl,rfl,_⟩ <;> omega
    by_cases hr : R = []
    · subst R
      rw [baseWord, List.append_nil, coeff_W_zero] at hc
      rw [baseWord, List.append_nil, W_zero] at hi
      rw [show H (List.length ([] : List (ZMod 3))) = 1 from rfl, mul_one] at hw
      rw [baseWord, List.append_nil, A_trailing_zero _ (N := i) (by omega) i le_rfl]
      exact ih hc i hi
    rw [base_weight l hu] at hi
    have hz : (crossing R l).coeff i = 0 := by
      rcases h with ⟨rfl,rfl⟩|⟨_,_,hn⟩
      · exact crossing_below hv' hi
      · rw [crossing, if_neg (fun hp => hn (.inl hp)), coeff_zero]
    rw [block_window hv' hr hu hw i le_rfl, coeff_add, hz, zero_add, coeff_C_mul]
    rw [base_coeff hr hu, mul_eq_zero, sq_eq_zero_iff] at hc
    rcases hc with he|he
    · rw [he, zero_mul]
    · rw [scale_pow (by omega) (ih he) _ hi, mul_zero]

theorem A_gap (w : List (ZMod 3)) {a b : ℕ}
    (h : a = 8 ∧ b = 9 ∨ a = 6 ∧ b = 7 ∧ ¬hasPair (blocks w))
    (hc : (W w : ℕ∞) < d w) :
    ∀ i, a*i < b*W w → (A w).coeff i = 0 := by
  obtain ⟨hv,he,_⟩ := blocks_spec w
  have hh := blocks_gap hv h
  rw [he, coeff_W_zero, W_zero] at hh
  have hz : (A w).coeff (W w) = 0 := lt_order_iff.mp hc _ le_rfl
  intro i hi
  have ht : 2*i < 3*W w := by rcases h with ⟨rfl,rfl⟩|⟨rfl,rfl,_⟩ <;> omega
  rw [← A_trailing_zero w ht i le_rfl]
  exact hh hz i hi


private theorem d_gap_aux (w : List (ZMod 3)) {a b : ℕ}
    (h : a = 8 ∧ b = 9 ∨ a = 6 ∧ b = 7 ∧ ¬hasPair (blocks w))
    (hc : (W w : ℕ∞) < d w) : b*W w ≤ a*(A w).natTrailingDegree := by
  by_contra! ht
  exact (coeff_natTrailingDegree_ne_zero.mpr (A_ne_zero w)) (A_gap w h hc _ ht)

theorem d_gap (w : List (ZMod 3)) (hc : (W w : ℕ∞) < d w) :
    ↑(9*W w : ℕ) ≤ 8*d w := by
  rw [d_eq_natTrailingDegree, show (8 : ℕ∞) = ↑(8 : ℕ) by rfl, ← ENat.coe_mul, ENat.coe_le_coe]
  exact d_gap_aux w (.inl ⟨rfl,rfl⟩) hc

theorem d_gap_no_pair (w : List (ZMod 3)) (hc : (W w : ℕ∞) < d w)
    (hp : ¬hasPair (blocks w)) :
    ↑(7*W w : ℕ) ≤ 6*d w ∧ ↑(9*W w : ℕ) < 8*d w := by
  have h := d_gap_aux w (.inr ⟨rfl,rfl,hp⟩) hc
  have := W_pos w
  rw [d_eq_natTrailingDegree, show (6 : ℕ∞) = ↑(6 : ℕ) by rfl,
    show (8 : ℕ∞) = ↑(8 : ℕ) by rfl, ← ENat.coe_mul, ← ENat.coe_mul, ENat.coe_le_coe,
    ENat.coe_lt_coe]
  omega

end WittCarryAtlas.Ternary
