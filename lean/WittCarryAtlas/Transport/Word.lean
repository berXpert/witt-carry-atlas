import WittCarryAtlas.Transport.Step

/-! Genuine ternary Witt transition with local precision hypotheses. -/
noncomputable section
open Polynomial
namespace WittCarryAtlas.Transport
open Witt Ternary

private theorem finish (v : List (ZMod 3)) {b : ZMod 3} {r k : ℕ}
    (hb : IsSign b) (hv : HasOrder (A v) r) (hk : 2*r < k)
    (hl : HasOrder (A (v ++ [b])) k) :
    HasOrder (B v) (2*r) ∧ HasOrder (A (v ++ [-b])) (2*r) := by
  have hn : b ≠ 0 := by rcases hb with h | h <;> simp [h]
  have hc : HasOrder (C b * A v ^ 2) (2*r) := by
    unfold HasOrder
    rw [trailingDegree_mul, trailingDegree_C hn, zero_add]
    exact hv.sq
  have hs : HasOrder (B v - C b * A v ^ 2) k := by
    rwa [A, U_append_sign _ hb] at hl
  have hB : HasOrder (B v) (2*r) := by
    have h := exact_add hc ((show Van k (B v - C b * A v ^ 2) from hs.ge).lower hk)
    rwa [add_sub_cancel] at h
  have he : b = (B v).coeff (2*r) :=
    (order_gt_iff hv hB hb).mp ((ENat.coe_lt_coe.mpr hk).trans_eq hs.symm)
  have hneg : IsSign (-b) := by rcases hb with h | h <;> simp [h, IsSign]
  refine ⟨hB, ?_⟩
  rw [A, U_append_sign _ hneg]
  apply order_of_other_sign hv hB hneg
  rw [← he]
  rcases hb with h | h <;> rw [h] <;> decide

/-- One zero-sign block. The input order m is that of the opposite
child. Equality m=2d covers resetting, strict inequality preservation. -/
theorem block (w : List (ZMod 3)) {b : ZMod 3} {d m : ℕ}
    (hb : IsSign b) (ha : HasOrder (A w) d) (ht : HasOrder (B w) (2*d))
    (he : HasOrder (A (w ++ [-b])) m)
    (hm : 2*d ≤ m) (hu : m < 4*d)
    (hs : Van (2*d+m+1) (auxC w - A w^3 + A w^5))
    (hz : Van (8*d) (auxC (w ++ [0]) - B w^3)) :
    let v := w ++ [0,b]
    HasOrder (A v) (2*d) ∧ HasOrder (B v) (4*d) ∧
    HasOrder (A (v ++ [b])) (4*d+m) ∧ HasOrder (A (v ++ [-b])) (4*d) := by
  let z := w ++ [0]
  have hx : A z = A w + B w := U_append_zero w
  have hs' : Van (2*d+m+1) (B z - A w^3 + A w*B w*A z + A w^5) := by
    rw [hx, show B z = _ from B_append_zero w,
      show auxC w - A w * B w * (A w + B w) - A w ^ 3 + A w * B w * (A w + B w) =
        auxC w - A w ^ 3 by ring]
    exact hs
  have hc : (C b : P)^2 = 1 := by rw [← map_pow, sq_eq_one_iff.mpr hb, map_one]
  have hneg : IsSign (-b) := by rcases hb with h | h <;> simp [h, IsSign]
  have he' : HasOrder (B w + C b * A w ^ 2) m := by
    rwa [A, U_append_sign _ hneg, map_neg, neg_mul, sub_neg_eq_add] at he
  obtain ⟨hX,hY,err⟩ := head_error ha ht hc he' hm hu hx hs' hz
  have hv : HasOrder (A (z ++ [b])) (2*d) := by
    rw [A, U_append_sign _ hb]
    have h := order_of_ne hX hY (by omega) hb
    rwa [min_eq_right (by omega : 2*d ≤ 3*d)] at h
  have hdel : HasOrder (A ((z ++ [b]) ++ [b])) (4*d+m) := by
    have h := exact_add (head_exact ha he' hm) err
    rw [add_sub_cancel] at h
    rw [List.append_assoc, show [b] ++ [b] = [b,b] by rfl, A_repeat_sign z hb]
    exact h
  obtain ⟨hB,hfast⟩ := finish _ hb hv (by omega) hdel
  rw [show 2*(2*d) = 4*d by omega] at hB hfast
  have hword : w ++ [0,b] = z ++ [b] := by simp [z]
  simp only [hword]
  exact ⟨hv,hB,hdel,hfast⟩

end WittCarryAtlas.Transport
