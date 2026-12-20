import WittCarryAtlas.Ternary.RunPowers

/-! # Signed residue at a possibly nonintegral boundary -/

noncomputable section
open Polynomial

namespace WittCarryAtlas.Ternary
open Witt

theorem boundary_divisibility (w : List (ZMod 3)) (h : 8*d w = ↑(9*W w : ℕ)) :
    16 ∣ W w ∧ 18 ∣ d w := by
  obtain ⟨_,hw⟩ := boundary_pair w h
  refine ⟨hw, ?_⟩
  obtain ⟨k,hk⟩ := hw
  rw [d_eq_natTrailingDegree, show (8 : ℕ∞) = ↑(8 : ℕ) by rfl, ← ENat.coe_mul,
    ENat.coe_inj] at h
  refine ⟨(k : ℕ∞), ?_⟩
  rw [d_eq_natTrailingDegree, show (18 : ℕ∞) = ↑(18 : ℕ) by rfl,
    ← ENat.coe_mul, ENat.coe_inj]
  omega

/-- Residue at m/8, with lower vanishing. Require a zero residue if
the endpoint is nonintegral so that powering cannot create a spurious tie. -/
def Boundary (x : (ZMod 3)[X]) (m : ℕ) (a : ZMod 3) : Prop :=
  (∀ i, 8*i ≤ m → x.coeff i = if 8*i = m then a else 0) ∧ (a ≠ 0 → 8 ∣ m)

variable {m n : ℕ} {a b : ZMod 3} {x y : (ZMod 3)[X]}

theorem Boundary.change (h : Boundary x m a)
    (he : ∀ i, 8*i ≤ m → y.coeff i = x.coeff i) : Boundary y m a :=
  ⟨fun i hi => (he i hi).trans (h.1 i hi), h.2⟩

theorem Boundary.zero (m : ℕ) : Boundary 0 m 0 := by simp [Boundary]

theorem Boundary.add (h : Boundary x m a) (k : Boundary y m b) :
    Boundary (x+y) m (a+b) := by
  constructor
  · intro i hi
    rw [coeff_add, h.1 i hi, k.1 i hi]
    split <;> simp
  · intro hab
    by_cases ha : a = 0
    · exact k.2 (by simpa [ha] using hab)
    exact h.2 ha

theorem Boundary.scale (h : Boundary x m a) (b : ZMod 3) :
    Boundary (C b*x) m (b*a) := by
  constructor
  · intro i hi
    rw [coeff_C_mul, h.1 i hi]; split <;> simp
  · exact fun he => h.2 (right_ne_zero_of_mul he)

theorem Boundary.at_order (h : (n : ℕ∞) ≤ x.trailingDegree) (he : x.coeff n = a) :
    Boundary x (8*n) a := by
  refine ⟨?_, fun _ => dvd_mul_right _ _⟩
  intro i hi
  split
  · rwa [show i = n by omega]
  · exact le_order_iff.mp h _ (by omega)

private theorem power_coeff (h : (n : ℕ∞) ≤ x.trailingDegree) (k : ℕ) :
    (x^k).coeff (k*n) = x.coeff n ^ k := by
  induction k with
  | zero => simp
  | succ k ih =>
    rw [pow_succ, Nat.succ_mul, coeff_mul_of_order_ge (order_pow_ge h k) h, ih, pow_succ]

theorem Boundary.pow (h : Boundary x m a) (k : ℕ) (hk : 0 < k) :
    Boundary (x^k) (m*k) (a^k) := by
  by_cases hd : 8 ∣ m
  · obtain ⟨n,rfl⟩ := hd
    have hn : (n : ℕ∞) ≤ x.trailingDegree := by
      apply le_order_iff.mpr
      intro i hi
      rw [h.1 i (by omega), if_neg (by omega)]
    rw [show 8*n*k = 8*(k*n) by ring]
    apply Boundary.at_order (order_pow_ge hn k)
    rw [power_coeff hn, h.1 _ le_rfl, if_pos rfl]
  · have ha := not_not.mp (mt h.2 hd)
    rw [ha, zero_pow hk.ne']
    apply (Boundary.zero _).change
    have ht : (↑(m/8+1 : ℕ) : ℕ∞) ≤ x.trailingDegree := by
      apply le_order_iff.mpr
      intro i hi
      rw [h.1 i (by omega), ha]; simp
    intro i hi
    rw [coeff_zero]
    apply le_order_iff.mp (order_pow_ge ht k)
    have hlt := Nat.mul_lt_mul_of_pos_right (show m < 8*(m/8+1) by omega) hk
    rw [mul_assoc, mul_comm (m/8+1)] at hlt
    omega

theorem Boundary.exact_iff {w : List (ZMod 3)} (h : Boundary (A w) m a) :
    8*d w = (m : ℕ∞) ↔ a ≠ 0 := by
  rw [d_eq_natTrailingDegree, show (8 : ℕ∞) = ↑(8 : ℕ) by rfl,
    ← ENat.coe_mul, ENat.coe_inj]
  constructor
  · intro he
    have hn := coeff_natTrailingDegree_ne_zero.mpr (A_ne_zero w)
    rw [h.1 _ he.le, if_pos he] at hn
    exact hn
  · intro ha
    obtain ⟨n,rfl⟩ := h.2 ha
    have he : HasOrder (A w) n := by
      apply hasOrder_iff.mpr
      exact ⟨fun i hi => by rw [h.1 i (by omega), if_neg (by omega)],
        by rw [h.1 n le_rfl, if_pos rfl]; exact ha⟩
    rw [natTrailingDegree_eq_of_trailingDegree_eq_some he]

/-- Weight coefficient and signed endpoint fold. Empty blocks leave both unchanged. -/
def blockSign : List (List (ZMod 3)) → ZMod 3
  | [] => -1
  | R::l => if R = [] then blockSign l else mu R * blockSign l ^ 2

def crossSign (R : List (ZMod 3)) (l : List (List (ZMod 3))) : ZMod 3 :=
  if paired R l then -(l.headD []).headD 0 * blockSign l.tail ^ 2 else 0

def boundarySign : List (List (ZMod 3)) → ZMod 3
  | [] => 0
  | R::l => if R = [] then boundarySign l else if blockSign (R::l) = 0 then
      crossSign R l + mu R * boundarySign l ^ 2 else 0

variable {l : List (List (ZMod 3))} {R : List (ZMod 3)}

theorem blockSign_eq (hv : validBlocks l) :
    (A (baseWord l)).coeff (W (baseWord l)) = blockSign l := by
  induction l with
  | nil => exact coeff_W_all_zero 0
  | cons R l ih =>
    specialize ih fun S hs => hv S (by simp [hs])
    rw [blockSign]
    split
    · subst R; rw [baseWord, List.append_nil, coeff_W_zero, ih]
    · rename_i hr; rw [base_coeff hr (hv R (by simp)), ih]

theorem crossing_signed (hv : validBlocks l) (R : List (ZMod 3)) :
    Boundary (crossing R l) (9*(W (baseWord l)*H R.length)) (crossSign R l) := by
  rw [crossing, crossSign]
  split
  · rename_i hp
    rw [← pair_weight hv hp, mul_comm (W _)]
    apply Boundary.scale
    have ht : validBlocks l.tail := fun S hs => hv S (List.mem_of_mem_tail hs)
    have hw := (run_law (baseWord l.tail)).1
    apply Boundary.at_order (order_pow_ge (f := A _) hw _)
    rw [power_coeff (x := A _) hw, blockSign_eq ht, pow_H]
  · exact Boundary.zero _

private theorem boundary_blocks (hv : validBlocks l) (hc : blockSign l = 0) :
    Boundary (A (baseWord l)) (9*W (baseWord l)) (boundarySign l) := by
  induction l with
  | nil => simp [blockSign] at hc
  | cons R l ih =>
    have hu := hv R (by simp)
    have hv' : validBlocks l := fun S hs => hv S (by simp [hs])
    specialize ih hv'
    by_cases hr : R = []
    · subst R
      rw [blockSign, if_pos rfl] at hc
      rw [boundarySign, if_pos rfl, baseWord, List.append_nil, W_zero]
      apply (ih hc).change
      intro i hi
      have := W_pos (baseWord l)
      exact A_trailing_zero _ (N := i) (by omega) i le_rfl
    rw [base_weight _ hu, boundarySign, if_neg hr, if_pos hc]
    have h : Boundary (C (mu R) * A (baseWord l) ^ H R.length)
        (9 * (W (baseWord l) * H R.length)) (mu R * boundarySign l ^ 2) := by
      by_cases hm : mu R = 0
      · rw [hm, map_zero, zero_mul, zero_mul]; exact Boundary.zero _
      rw [blockSign, if_neg hr, mul_eq_zero, sq_eq_zero_iff] at hc
      have he := (ih (hc.resolve_left hm)).pow (H R.length) (H_pos _)
      have hp : boundarySign l ^ H R.length = boundarySign l ^ 2 := by
        obtain ⟨n,hn⟩ := Nat.exists_eq_succ_of_ne_zero (List.length_pos_iff.mpr hr).ne'
        rw [hn, pow_H]
      rw [mul_assoc, hp] at he
      exact he.scale _
    apply ((crossing_signed hv' R).add h).change
    intro i hi
    have := Nat.mul_pos (W_pos (baseWord l)) (H_pos R.length)
    exact block_window hv' hr hu (N := i) (by omega) i le_rfl

theorem signed_boundary (w : List (ZMod 3)) (hc : blockSign (blocks w) = 0) :
    Boundary (A w) (9*W w) (boundarySign (blocks w)) := by
  have h := boundary_blocks (blocks_spec w).1 hc
  rw [(blocks_spec w).2.1, W_zero] at h
  apply h.change
  intro i hi
  have := W_pos w
  exact (A_trailing_zero w (N := i) (by omega) i le_rfl).symm

theorem blockSign_word (w : List (ZMod 3)) :
    (A w).coeff (W w) = blockSign (blocks w) := by
  have h := blockSign_eq (blocks_spec w).1
  rwa [(blocks_spec w).2.1, coeff_W_zero] at h

theorem boundarySign_zero (h : blockSign l ≠ 0) : boundarySign l = 0 := by
  induction l with
  | nil => rfl
  | cons R l ih =>
    rw [boundarySign]
    split
    · subst R; apply ih; simpa only [blockSign, if_pos rfl] using h
    · rfl

theorem boundary_iff (w : List (ZMod 3)) :
    8*d w = ↑(9*W w : ℕ) ↔ boundarySign (blocks w) ≠ 0 := by
  by_cases hc : blockSign (blocks w) = 0
  · exact (signed_boundary w hc).exact_iff
  have he : HasOrder (A w) (W w) :=
    hasOrder_iff.mpr ⟨A_below_W w, (blockSign_word w).trans_ne hc⟩
  rw [show d w = ↑(W w) from he, show (8 : ℕ∞) = ↑(8 : ℕ) by rfl,
    ← ENat.coe_mul, ENat.coe_inj, boundarySign_zero hc]
  have := W_pos w
  simp; omega

end WittCarryAtlas.Ternary
