import WittCarryAtlas.Transport.Word

/-! The skipped exit has predictable child orders by the unit identities. -/
noncomputable section
open Polynomial
namespace WittCarryAtlas.First16
open Witt Ternary
open Transport (P exact_add)

abbrev Word := List (ZMod 3)
variable {z : Word} {c : ZMod 3} {r m : ℕ}

theorem opposite (hc : IsSign c) : IsSign (-c) := by
  rcases hc with h | h <;> simp [h, IsSign]

theorem skipped_identity (z : Word) (hc : IsSign c) :
    A ((z ++ [-c]) ++ [-c]) = A z^2 * B z +
      (A ((z ++ [c]) ++ [-c]) + C c * (A z^4 - A z^8 + A z^2*B z^2)) := by
  have hn := opposite hc
  have h2 : (C c : P)^2 = 1 := by rw [← map_pow, sq_eq_one_iff.mpr hc, map_one]
  have h3 : (3 : P) = 0 := by exact_mod_cast (CharP.cast_eq_zero P 3)
  rw [show A (z ++ [-c] ++ [-c]) = _ from U_append_sign (z ++ [-c]) hn,
    show A (z ++ [c] ++ [-c]) = _ from U_append_sign (z ++ [c]) hn,
    show A (z ++ [-c]) = _ from U_append_sign z hn,
    show A (z ++ [c]) = _ from U_append_sign z hc,
    B_append_sign z hn, B_append_sign z hc, map_neg]
  linear_combination (4*A z^2*B z)*h2 +
    (A z^2*B z - C c*(A z^4 - A z^8 + A z^2*B z^2))*h3

structure Local (z : Word) (c : ZMod 3) (r m : ℕ) : Prop where
  unit : IsSign c
  pos : 0 < r
  low : 7*r < m
  x : HasOrder (A z) (2*r)
  y : HasOrder (B z) (3*r)
  delay : HasOrder (A ((z ++ [c]) ++ [-c])) m

theorem Local.skipped (h : Local z c r m) :
    HasOrder (A ((z ++ [-c]) ++ [-c])) (7*r) := by
  rw [skipped_identity z h.unit]
  have vx : Transport.Van (2*r) (A z) := h.x.ge
  have vy : Transport.Van (3*r) (B z) := h.y.ge
  have ve : Transport.Van m (A ((z ++ [c]) ++ [-c])) := h.delay.ge
  have hxy : HasOrder (A z^2 * B z) (7*r) := by
    rw [show 7*r = 2*(2*r)+3*r by omega]; exact h.x.sq.mul h.y
  have hp := h.pos
  apply exact_add hxy
  refine (ve.lower h.low).add (Transport.Van.scale ?_ _)
  exact (((vx.pow 4).lower (by omega)).sub ((vx.pow 8).lower (by omega))).add
    (((vx.pow 2).mul (vy.pow 2)).lower (by omega))

theorem fork {s k : ℕ} (hc : IsSign c) (hz : HasOrder (A z) s)
    (hk : 2*s < k) (hl : HasOrder (A (z ++ [-c])) k) :
    HasOrder (B z) (2*s) ∧ HasOrder (A (z ++ [c])) (2*s) := by
  have hn := opposite hc
  have hnz : -c ≠ 0 := by rcases hc with h | h <;> simp [h]
  have hs : HasOrder (B z - C (-c) * A z ^ 2) k := by
    rwa [A, U_append_sign _ hn] at hl
  have hc' : HasOrder (C (-c) * A z ^ 2) (2*s) := by
    unfold HasOrder
    rw [trailingDegree_mul, trailingDegree_C hnz, zero_add]
    exact hz.sq
  have hB : HasOrder (B z) (2*s) := by
    have h := exact_add hc' ((show Transport.Van k (B z - C (-c) * A z ^ 2) from hs.ge).lower hk)
    rwa [add_sub_cancel] at h
  have he : -c = (B z).coeff (2*s) :=
    (order_gt_iff hz hB hn).mp ((ENat.coe_lt_coe.mpr hk).trans_eq hs.symm)
  refine ⟨hB, ?_⟩
  rw [A, U_append_sign _ hc]
  apply order_of_other_sign hz hB hc
  rw [← he]
  rcases hc with h | h <;> rw [h] <;> decide

theorem Local.children (h : Local z c r m) {s : ZMod 3} (hs : IsSign s) :
    HasOrder (A (z ++ [s])) (3*r) := by
  have hp := h.pos
  rw [A, U_append_sign _ hs]
  have hh := order_of_ne h.x h.y (by omega) hs
  rwa [min_eq_left (by omega : 3*r ≤ 2*(2*r))] at hh

theorem Local.exit (h : Local z c r m) :
    HasOrder (B (z ++ [c])) (6*r) ∧ HasOrder (A ((z ++ [c]) ++ [c])) (6*r) := by
  have hl := h.low
  rw [show 6*r = 2*(3*r) by omega]
  exact fork h.unit (h.children h.unit) (by omega) h.delay

theorem Local.keep (h : Local z c r m) :
    HasOrder (B (z ++ [-c])) (6*r) ∧ HasOrder (A ((z ++ [-c]) ++ [c])) (6*r) := by
  have hp := h.pos
  rw [show 6*r = 2*(3*r) by omega]
  exact fork h.unit (h.children (opposite h.unit)) (by omega) h.skipped

end WittCarryAtlas.First16
