import WittCarryAtlas.Ternary.Boundary

/-! # Closed digit criterion around the first cancelled run -/

namespace WittCarryAtlas.Ternary
open Witt

/-- Empty blocks record extra zeros and cannot cancel. -/
def survives (R : List (ZMod 3)) := R = [] ∨ mu R ≠ 0

/-- Lists of blocks are newest first. S is the first cancellation in
reading order. Only its immediate right block can cancel as well. -/
def neighborTest (S : List (ZMod 3)) (pre post : List (List (ZMod 3))) : Prop :=
  match post.reverse with
  | [] => paired S pre
  | R::more =>
      (∀ T ∈ more, survives T) ∧
      if paired R (S::pre) then (paired S pre → mu R ≠ S.headD 0)
      else paired S pre ∧ survives R

def boundaryDigits (l : List (List (ZMod 3))) : Prop :=
  ∃ post S pre, l = post ++ S::pre ∧ (∀ T ∈ pre, survives T) ∧
    ¬survives S ∧ neighborTest S pre post

variable {S R : List (ZMod 3)} {l pre post : List (List (ZMod 3))}

theorem blockSign_ne_iff (l : List (List (ZMod 3))) :
    blockSign l ≠ 0 ↔ ∀ T ∈ l, survives T := by
  induction l with
  | nil => simp [blockSign]
  | cons R l ih =>
    rw [blockSign, List.forall_mem_cons, survives]
    by_cases hr : R = []
    · simp [hr, ih]
    · simp [hr, ih]

private theorem first_cancel (h : blockSign l = 0) :
    ∃ post S pre, l = post ++ S::pre ∧ (∀ T ∈ pre, survives T) ∧ ¬survives S := by
  induction l with
  | nil => simp [blockSign] at h
  | cons R l ih =>
    by_cases hc : blockSign l = 0
    · obtain ⟨post,S,pre,hl,hp,hs⟩ := ih hc
      exact ⟨R::post,S,pre,by simp [hl],hp,hs⟩
    · exact ⟨[],R,l,rfl,(blockSign_ne_iff l).mp hc,fun hr =>
        (blockSign_ne_iff _).mpr (List.forall_mem_cons.mpr ⟨hr,(blockSign_ne_iff l).mp hc⟩) h⟩

private theorem after_cancel (h : blockSign l = 0) (R : List (ZMod 3)) :
    blockSign (R::l) = 0 := by simp [blockSign, h]

private theorem late_steps (post : List (List (ZMod 3))) (h : blockSign l = 0)
    (ht : blockSign l.tail = 0) :
    boundarySign (post ++ l) ≠ 0 ↔
      (∀ T ∈ post, survives T) ∧ boundarySign l ≠ 0 := by
  induction post generalizing l with
  | nil => simp
  | cons R post ih =>
    rw [List.cons_append]
    have hc : blockSign (post ++ l) = 0 ∧ blockSign (post ++ l).tail = 0 := by
      clear ih
      induction post with
      | nil => exact ⟨h,ht⟩
      | cons T post ih => exact ⟨after_cancel ih.1 T,ih.1⟩
    have hz : crossSign R (post ++ l) = 0 := by simp [crossSign, hc.2]
    rw [boundarySign, if_pos (after_cancel hc.1 R), hz, zero_add, List.forall_mem_cons]
    specialize ih h ht
    by_cases hr : R = []
    · simp [hr, survives, ih]
    · simp [hr, ih, survives, and_assoc]

private theorem head_unit (hu : 0 ∉ S) (hs : S ≠ []) : S.headD 0 ≠ 0 := by
  cases S with
  | nil => contradiction
  | cons a l => simpa [List.headD] using (show a ≠ 0 by intro h; subst a; simp at hu)

private theorem first_sign (hp : blockSign pre ≠ 0) (hs : ¬survives S) :
    boundarySign (S::pre) = if paired S pre then -(pre.headD []).headD 0 else 0 := by
  rw [survives, not_or, not_not] at hs
  have hc : blockSign (S::pre) = 0 := by simp [blockSign, hs.1, hs.2]
  rw [boundarySign, if_neg hs.1, if_pos hc, hs.2, zero_mul, add_zero, crossSign]
  have ht : blockSign pre.tail ≠ 0 := (blockSign_ne_iff _).mpr fun T h =>
    (blockSign_ne_iff _).mp hp T (List.mem_of_mem_tail h)
  rw [(show ∀ a : ZMod 3, a ≠ 0 → a^2 = 1 by decide) _ ht, mul_one]

private theorem neighbor_sign (hv : validBlocks pre) (hu : 0 ∉ S)
    (hp : blockSign pre ≠ 0) (hs : ¬survives S) (R : List (ZMod 3)) :
    boundarySign (R::S::pre) ≠ 0 ↔
      if paired R (S::pre) then (paired S pre → mu R ≠ S.headD 0)
      else paired S pre ∧ survives R := by
  have hc : blockSign (S::pre) = 0 := by
    rw [survives, not_or, not_not] at hs
    simp [blockSign, hs.1, hs.2]
  have hb := head_unit hu (fun he => hs (.inl he))
  have ht (h : paired S pre) : (pre.headD []).headD 0 ≠ 0 := by
    apply head_unit _ (List.ne_nil_of_length_pos h.1.1)
    cases pre with
    | nil => simp
    | cons T l => exact hv T (by simp)
  rw [boundarySign, if_pos (after_cancel hc R), first_sign hp hs, crossSign,
    List.tail_cons, (show ∀ a : ZMod 3, a ≠ 0 → a^2 = 1 by decide) _ hp, mul_one]
  by_cases hr : R = []
  · subst R
    have hn : ¬paired [] (S::pre) := by simp [paired, posEven]
    rw [if_pos rfl, if_neg hn]
    by_cases h : paired S pre
    · rw [if_pos h]; exact iff_of_true (neg_ne_zero.mpr (ht h)) ⟨h,.inl rfl⟩
    · simp [h]
  rw [if_neg hr]
  change (if paired R (S::pre) then -S.headD 0 else 0) + _ ≠ 0 ↔ _
  by_cases h : paired S pre
  · have hz := (show ∀ a : ZMod 3, a ≠ 0 → (-a)^2 = 1 by decide) _ (ht h)
    rw [if_pos h, hz, mul_one]
    by_cases hq : paired R (S::pre)
    · rw [if_pos hq, if_pos hq, add_comm, ← sub_eq_add_neg, sub_ne_zero]
      exact ⟨fun hn _ => hn, fun hn => hn h⟩
    · rw [if_neg hq, if_neg hq, zero_add]; rw [and_iff_right h, survives, or_iff_right hr]
  · rw [if_neg h, zero_pow (by decide : 2 ≠ 0), mul_zero, add_zero]
    by_cases hq : paired R (S::pre)
    · rw [if_pos hq, if_pos hq]
      exact iff_of_true (neg_ne_zero.mpr hb) (fun he => (h he).elim)
    · simp [h, hq]

theorem first_cancel_test (hv : validBlocks (post ++ S::pre))
    (hp : ∀ T ∈ pre, survives T) (hs : ¬survives S) :
    boundarySign (post ++ S::pre) ≠ 0 ↔ neighborTest S pre post := by
  have ht := (blockSign_ne_iff _).mpr hp
  have hu : 0 ∉ S := hv S (by simp)
  have hv' : validBlocks pre := fun T h => hv T (by simp [h])
  induction post using List.reverseRec with
  | nil =>
    rw [List.nil_append, first_sign ht hs, neighborTest]; simp only [List.reverse_nil]
    split
    · rename_i h
      refine iff_of_true (neg_ne_zero.mpr (head_unit ?_ (List.ne_nil_of_length_pos h.1.1))) h
      cases pre with
      | nil => simp
      | cons T l => exact hv' T (by simp)
    · rename_i h; exact iff_of_false (by simp) h
  | append_singleton more R _ =>
    have hc : blockSign (S::pre) = 0 := by
      rw [survives, not_or, not_not] at hs
      simp [blockSign, hs.1, hs.2]
    have h := late_steps more (after_cancel hc R) hc
    rw [neighbor_sign hv' hu ht hs R] at h
    simpa only [neighborTest, List.reverse_append, List.reverse_singleton, List.singleton_append,
      List.mem_reverse, List.append_assoc] using h

theorem boundary_digits_iff (w : List (ZMod 3)) :
    8*d w = ↑(9*W w : ℕ) ↔ boundaryDigits (blocks w) := by
  rw [boundary_iff]
  have hv := (blocks_spec w).1
  generalize blocks w = l at *
  constructor
  · intro hn
    have hc : blockSign l = 0 := by
      by_contra he
      exact hn (boundarySign_zero he)
    obtain ⟨post,S,pre,rfl,hp,hs⟩ := first_cancel hc
    exact ⟨post,S,pre,rfl,hp,hs,(first_cancel_test hv hp hs).mp hn⟩
  · rintro ⟨post,S,pre,rfl,hp,hs,he⟩
    exact (first_cancel_test hv hp hs).mpr he

/-- One cancelled block with two eligible neighbors and opposing signs. -/
def opposed (l : List (List (ZMod 3))) : Prop :=
  ∃ more R S pre, l = more ++ R::S::pre ∧ (∀ T ∈ pre, survives T) ∧
    ¬survives S ∧ survives R ∧ (∀ T ∈ more, survives T) ∧
    paired S pre ∧ paired R (S::pre) ∧ mu R = S.headD 0

private theorem opposed_cons (h : opposed l) (hr : survives R) : opposed (R::l) := by
  obtain ⟨more,T,S,pre,rfl,hp,hs,ht,hm,he⟩ := h
  exact ⟨R::more,T,S,pre,rfl,hp,hs,ht,List.forall_mem_cons.mpr ⟨hr,hm⟩,he⟩

private theorem crossing_late (hv : validBlocks l) (h : crossSign R l = 0)
    {i : ℕ} (hi : 6*i < 7*(W (baseWord l)*H R.length)) :
    (crossing R l).coeff i = 0 := by
  rw [crossing]
  split
  · rename_i hp
    have he := pair_weight hv hp
    have ht : validBlocks l.tail := fun S hs => hv S (List.mem_of_mem_tail hs)
    rw [crossSign, if_pos hp, mul_eq_zero, sq_eq_zero_iff] at h
    rw [Polynomial.coeff_C_mul]
    rcases h with hz|hz
    · rw [hz, zero_mul]
    have hc := blockSign_eq ht
    rw [hz] at hc
    have hh : ↑(W (baseWord l.tail)) < d (baseWord l.tail) := by
      apply lt_of_le_of_ne (run_law _).1
      intro eq
      exact HasOrder.coeff_ne_zero (f := A _) eq.symm hc
    have hg := d_gap _ hh
    rw [d_eq_natTrailingDegree, show (8 : ℕ∞) = ↑(8 : ℕ) by rfl, ← ENat.coe_mul,
      ENat.coe_le_coe] at hg
    have hk := Nat.mul_le_mul_right (H ((l.headD []).length+R.length+1)) hg
    rw [mul_assoc, mul_assoc 8] at hk
    have ho := (d_eq_natTrailingDegree (baseWord l.tail)).symm.le
    rw [le_order_iff.mp (order_pow_ge (f := A _) ho _) i (by rw [mul_comm]; omega), mul_zero]
  · simp

private theorem opposed_here (hv : validBlocks l) (hr : R ≠ [])
    (hc : blockSign (R::l) = 0) (hb : boundarySign (R::l) = 0)
    (hx : crossSign R l ≠ 0) : opposed (R::l) := by
  have h := hb
  rw [boundarySign, if_neg hr, if_pos hc] at h
  have hm : mu R ≠ 0 := by intro he; simp [he,hx] at h
  have ht : boundarySign l ≠ 0 := by intro he; simp [he,hx] at h
  have hl : blockSign l = 0 := by by_contra hn; exact ht (boundarySign_zero hn)
  cases l with
  | nil => contradiction
  | cons S pre =>
    have hq : paired R (S::pre) := by by_contra hn; simp [crossSign, hn] at hx
    have hp : blockSign pre ≠ 0 := by intro he; simp [crossSign, he] at hx
    have hs : ¬survives S := by
      intro he
      exact (blockSign_ne_iff _).mpr
        (List.forall_mem_cons.mpr ⟨he,(blockSign_ne_iff _).mp hp⟩) hl
    have he : paired S pre := by
      rw [first_sign hp hs] at ht
      by_contra hn
      rw [if_neg hn] at ht
      contradiction
    have hu : validBlocks pre := fun T hT => hv T (by simp [hT])
    refine ⟨[],R,S,pre,rfl,(blockSign_ne_iff _).mp hp,hs,.inr hm,by simp,he,hq,?_⟩
    by_contra hn
    apply (neighbor_sign hu (hv S (by simp)) hp hs R).mpr _ hb
    rw [if_pos hq]
    exact fun _ => hn

private theorem opposed_of_coeff (hv : validBlocks l) (hc : blockSign l = 0)
    (hb : boundarySign l = 0) {i : ℕ} (hi : 6*i < 7*W (baseWord l))
    (hn : (A (baseWord l)).coeff i ≠ 0) : opposed l := by
  induction l generalizing i with
  | nil => simp [blockSign] at hc
  | cons R l ih =>
    have hu := hv R (by simp)
    have hv' : validBlocks l := fun T hT => hv T (by simp [hT])
    by_cases hr : R = []
    · subst R
      rw [blockSign, if_pos rfl] at hc
      rw [boundarySign, if_pos rfl] at hb
      rw [baseWord, List.append_nil, W_zero] at hi
      rw [baseWord, List.append_nil, A_trailing_zero _ (N := i) (by omega) i le_rfl] at hn
      exact opposed_cons (ih hv' hc hb hi hn) (.inl rfl)
    by_cases hx : crossSign R l = 0
    · rw [base_weight _ hu] at hi
      rw [block_window hv' hr hu hi i le_rfl, Polynomial.coeff_add, crossing_late hv' hx hi,
        zero_add, Polynomial.coeff_C_mul] at hn
      have hm := left_ne_zero_of_mul hn
      rw [boundarySign, if_neg hr, if_pos hc, hx, zero_add, mul_eq_zero, sq_eq_zero_iff] at hb
      rw [blockSign, if_neg hr, mul_eq_zero, sq_eq_zero_iff] at hc
      apply opposed_cons _ (.inr hm)
      let v := baseWord l
      have ho := (d_eq_natTrailingDegree v).symm.le
      have hle : H R.length * (A v).natTrailingDegree ≤ i := by
        by_contra! hlt
        exact (right_ne_zero_of_mul hn) (le_order_iff.mp (order_pow_ge (f := A _) ho _) _ hlt)
      have hh : 6*(A v).natTrailingDegree < 7*W v := by
        apply lt_of_mul_lt_mul_right _ (Nat.zero_le (H R.length))
        rw [mul_assoc, mul_assoc, mul_comm (A v).natTrailingDegree]
        exact (Nat.mul_le_mul_left 6 hle).trans_lt hi
      exact ih hv' (hc.resolve_left hm) (hb.resolve_left hm) hh
        (Polynomial.coeff_natTrailingDegree_ne_zero.mpr (A_ne_zero v))
    · exact opposed_here hv' hr hc hb hx

theorem narrow_interval (w : List (ZMod 3))
    (hl : ↑(9*W w : ℕ) < 8*d w) (hu : 6*d w < ↑(7*W w : ℕ)) :
    opposed (blocks w) := by
  have hb := not_not.mp (mt (boundary_iff w).mpr hl.ne')
  rw [d_eq_natTrailingDegree, show (8 : ℕ∞) = ↑(8 : ℕ) by rfl,
    ← ENat.coe_mul, ENat.coe_lt_coe] at hl
  rw [d_eq_natTrailingDegree, show (6 : ℕ∞) = ↑(6 : ℕ) by rfl,
    ← ENat.coe_mul, ENat.coe_lt_coe] at hu
  have hc : blockSign (blocks w) = 0 := by
    rw [← blockSign_word]
    have h : HasOrder (A w) (A w).natTrailingDegree := d_eq_natTrailingDegree w
    exact (hasOrder_iff.mp h).1 _ (by omega)
  apply opposed_of_coeff (blocks_spec w).1 hc hb (i := (A w).natTrailingDegree)
  · rwa [(blocks_spec w).2.1, W_zero]
  · rw [(blocks_spec w).2.1, A_trailing_zero _ (N := (A w).natTrailingDegree)
      (by omega) _ le_rfl]
    exact Polynomial.coeff_natTrailingDegree_ne_zero.mpr (A_ne_zero w)

end WittCarryAtlas.Ternary
