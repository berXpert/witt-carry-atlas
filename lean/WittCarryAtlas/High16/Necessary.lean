import WittCarryAtlas.High16.HighThreshold

/-! A necessary comparison between the delayed child and the ghost defect. -/
noncomputable section
namespace WittCarryAtlas.High16
open Polynomial Witt
open Ternary hiding Van P
open Transport (Van P repeatExpr shift_bound)
open Companion16
local notation "𝔽" => ZMod 3

private theorem compare_repeat {m k : ℕ} {a f x j u c : P}
    (va : Van m a) (vf : Van (2*m) f) (hc : c^2 = 1)
    (ve : Van k (f+c*a^2)) (hk : 5*m ≤ 2*k) (hx : x = a+f)
    (vr : Van (4*m) (j-a^3+a*f*x)) (vu : Van (8*m) (u-f^3)) :
    Van (7*m) (repeatExpr x j u c - a^2*(a^2*(f+c*a^2)-(j-a^3+a*f*x))) := by
  have vx : Van m x := by rw [hx]; exact va.add (vf.lower (by omega))
  have vxa : Van (2*m) (x-a) := by rw [hx,add_sub_cancel_left]; exact vf
  have vj : Van (4*m) (j-a^3) := by
    have h := vr.sub (((va.mul vf).mul vx).lower (by omega))
    rwa [add_sub_cancel_right] at h
  have vl : Van (4*m) (j-a^3+a^2*f) := vj.add (((va.pow 2).mul vf).lower (by omega))
  have vy : Van (3*m) j := by
    have h := (vj.lower (by omega : 3*m ≤ 4*m)).add (va.pow 3)
    rwa [sub_add_cancel] at h
  rw [Transport.expand a f x j u c hc hx]
  have d := ((vx.powdiff va vxa 1).mul vr).lower (by omega : 7*m ≤ _)
  have h := (ve.pow 3).lower (by omega : 7*m ≤ _)
  have h := h.add (vu.lower (by omega))
  have h := h.sub ((((va.pow 5).mul ve).scale c).lower (by omega))
  have h := h.add ((va.mul (vf.pow 4)).lower (by omega))
  have h := h.add (((vx.pow 2).mul (vf.pow 3)).lower (by omega))
  have h := (h.sub d).sub (vx.pow 7)
  have h := h.add ((((va.pow 3).mul vl).scale c).lower (by omega))
  have h := h.sub (((vj.pow 2).scale c).lower (by omega))
  have h := h.sub (((vx.pow 8).scale c).lower (by omega))
  have h := h.add ((((vx.pow 2).mul (vy.pow 2)).scale c).lower (by omega))
  have h := h.sub (((vx.powdiff va vxa 3).mul (va.pow 3)).lower (by omega))
  have h := h.sub (((vx.pow 4).mul vj).lower (by omega))
  convert h using 1
  ring

variable {w : List 𝔽}

theorem high_match (hw : clear w) (hu : unitEnd w) (ht : tied w) (hh : highStem w) :
    Van (5*depth w) (A w^2 * A (w++[trigger w]) - (auxC w - A w^3)) := by
  have t := tie_of_clear hw hu ht
  have hb : IsSign (trigger w) := sq_eq_one_iff.mp (unit_sq ht.trigger_ne)
  have pair : Separation _ _ (depths w (depth w)).d (depths w (depth w)).g _ _ :=
    from_stem t.stem t.window (t.branches hb) (word_order _) (word_order _)
  have hd : 7*depth w ≤ (depths w (depth w)).d := by
    by_contra! h
    have := pair.depth.1 (.inl h)
    unfold highStem at hh
    omega
  have vd : Van (7*depth w) (A (w++[0,-trigger w,-trigger w])) :=
    (ENat.coe_le_coe.mpr hd).trans (d_eq_natTrailingDegree _).ge
  let c : P := C (-trigger w)
  have hc : c^2 = 1 := by
    rw [show c = C (-trigger w) by rfl,← map_pow,sq_eq_one_iff.mpr (neg_sign hb),map_one]
  have he : A (w++[trigger w]) = B w + c*A w^2 := by
    rw [A,U_append_sign w hb,show c = C (-trigger w) by rfl,map_neg,neg_mul,sub_eq_add_neg]
  have ve : Van (delay w) (B w+c*A w^2) := by rw [← he]; exact (d_eq_natTrailingDegree _).ge
  have hv : Van (4*depth w) (auxC w - A w^3) := by
    have hc := t.correct
    unfold Transport.Correct at hc
    have va : Van (depth w) (A w) := t.first.ge
    have v := (hc.lower (by omega : 4*depth w ≤ _)).sub ((va.pow 5).lower (by omega))
    rwa [add_sub_cancel_right] at v
  have hx : A (w++[0]) = A w + B w := U_append_zero w
  have hj : B (w++[0]) - A w^3 + A w*B w*A (w++[0]) = auxC w - A w^3 := by
    rw [B_append_zero,hx]; ring
  have h := compare_repeat (a:=A w) (f:=B w) (m:=depth w) (j:=B (w++[0]))
    t.first.ge t.second.ge hc ve (high_delay hw hu ht hh) hx (hj.symm ▸ hv)
    (shift_bound w _ t.windows t.first t.second)
  rw [hj,← he] at h
  rw [show w++[0,-trigger w,-trigger w] = (w++[0])++[-trigger w,-trigger w] by simp,
    A_repeat_sign _ (neg_sign hb)] at vd
  change Van _ (repeatExpr (A (w++[0])) (B (w++[0])) (auxC (w++[0])) c) at vd
  have h' := vd.sub h
  rw [sub_sub_cancel] at h'
  unfold Van at h' ⊢
  rw [trailingDegree_mul,show (A w^2).trailingDegree = ↑(2*depth w) from t.first.sq,show 7*depth w = 2*depth w+5*depth w by omega,
    ENat.coe_add,ENat.add_le_add_iff_left (ENat.coe_ne_top _)] at h'
  exact h'

end WittCarryAtlas.High16
