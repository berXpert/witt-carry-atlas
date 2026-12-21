import WittCarryAtlas.Ternary.SignedCollision

/-! # Exact reduction of the signed discrepancy -/
noncomputable section
open Polynomial

namespace WittCarryAtlas.Ternary
open Witt
local notation "𝔽" => ZMod 3
local notation "𝒫" => Polynomial (ZMod 3)
variable {w : List 𝔽} {a b c u v i : 𝔽} {s n h : ℕ}
variable {j m k : ℕ}
variable {x y z t : 𝒫} {l : List 𝔽}
variable {N : ℕ} {g : 𝒫}

def R (w : List 𝔽) := B w^9 - A w^17
def excess17 (w : List 𝔽) := (R w).natTrailingDegree - 17*depth w
def sign17 (w : List 𝔽) := (R w).coeff (R w).natTrailingDegree

theorem At17.base_power (hw : At17 w) :
    let z := A (zz w)
    Van (A w^17-(z^17+z^16*B w)) (18*depth w) := by
  have he := hw.2
  have ha := (depth_first w).1
  have hz := hw.z_first.1
  have hh := (second_first w).1
  have ht : Van (A (zz w) - (A w+B w)) (3*depth w) := by
    rw [← show zeroA w = A w+B w from U_append_zero w]; exact hw.move
  have hv : Van (A (zz w)-A w) (secondDepth w) := by
    apply ((ht.cut (show secondDepth w ≤ 3*depth w by omega)).add hh).rewrite_poly
    ring
  have hs : Van (A w^2-(A (zz w)^2+A (zz w)*B w)) (3*depth w) := by
    apply (((hv.pow 2).cut (show 3*depth w ≤ 2*secondDepth w by omega)).add
      ((hz.mul ht).cut (by omega))).rewrite_poly
    grind only
  have h₀ := (((hv.raise ha (by omega) 4).cube).mul (ha.pow 2)).cut (m := 18*depth w) (by omega)
  apply ((((hz.pow 15).mul hs).cut (show 18*depth w ≤ 15*depth w+3*depth w by omega)).sub
    h₀).rewrite_poly
  ring

theorem At17.Q_cube (hw : At17 w) (hb : b ≠ 0) :
    let z := A (zz w)
    Van (sourceDiff (source17 w b) b^3 - C b*(z^243*B w^27+z^279*B w^9)) (297*depth w) := by
  have h₀ := (hw.Q_window hb).cube
  have h₁ := ((((hw.z_first.1.pow 243).mul hw.shift_window.cube.cube).left (C b))).cut
    (m := 297*depth w) (by omega)
  apply ((h₀.cut (show 297*depth w ≤ 3*(99*depth w) by omega)).add h₁).rewrite_poly
  rw [mul_pow (C b),cube_const,add_pow_char,add_pow_char]
  ring

theorem At17.mixed (hw : At17 w) (hb : b ≠ 0) :
    let z := A (zz w)
    let p := source17 w b
    Van (B p^12*zeroA p^3*A p*B p + C b*z^279*A p) (297*depth w) := by
  obtain ⟨hx,hy⟩ := hw.source_windows hb
  obtain ⟨hv,hd,he,_⟩ := hw.source_orders hb
  have hz := hw.z_first.1
  have h₀ : Van (B (source17 w b)-C b*A (zz w)^18) (24*depth w) := by
    apply ((hy.cut (show 24*depth w ≤ 27*depth w by omega)).add
      ((hz.pow 24).left (C b))).rewrite_poly
    ring
  have h₁ : Van (zeroA (source17 w b) - -(A (zz w)^15)) (17*depth w) := by
    apply ((((hx.cut (show 17*depth w ≤ 18*depth w by omega)).add (hz.pow 17)).sub
      ((hw.j_van.mul (hz.pow 12)).cut (by omega))).add ((second_first _).1.cut
        (show 17*depth w ≤ secondDepth (source17 w b) by omega))).rewrite_poly
    rw [show zeroA (source17 w b) = A (source17 w b)+B (source17 w b) from U_append_zero _]
    ring
  have ha := (depth_first (source17 w b)).1
  have hh := (second_first (source17 w b)).1
  have hu := (((hh.pow 13).mul h₁.cube).mul ha).cut (m := 297*depth w) (by omega)
  have ht := ((((h₀.raise ((hz.pow 18).left _) (by omega) 12).mul
    (hz.pow 45)).mul ha)).cut (m := 297*depth w) (by omega)
  apply (hu.sub ht).rewrite_poly
  rw [mul_pow (C b),← map_pow,show ∀ u : 𝔽, u^(12+1) = u by decide]
  ring

theorem At17.reduction (hw : At17 w) (hb : b ≠ 0) :
    let z := A (zz w)
    Van (D (end17 w b) - C b*(z^243*R w^3 + z^279*R w)) (297*depth w) := by
  obtain ⟨hv,hd,he,_⟩ := hw.source_orders hb
  have hz := hw.z_first.1
  have hx := (hw.source_windows hb).1
  have hm := (hv.repeat_disc hb).cut (m := 297*depth w) (by omega)
  have h₀ := ((hz.pow 279).mul hx).cut (m := 297*depth w) (by omega)
  have h₁ := ((hz.pow 291).mul hw.shift_window).cut (m := 297*depth w) (by omega)
  have h₂ := ((hz.pow 279).mul hw.base_power).cut (m := 297*depth w) (by omega)
  have h₃ := ((hz.pow 243).mul hw.base_power.cube).cut (m := 297*depth w) (by omega)
  apply (((hm.add (hw.Q_cube hb)).sub (hw.mixed hb)).add
    ((((h₀.sub h₁).add h₂).add h₃).left (C b))).rewrite_poly
  unfold end17 repeatAt R shift17
  rw [sub_pow_char,add_pow_char (A (zz w)^17)]
  grind only

theorem R_ne_zero (w : List 𝔽) : R w ≠ 0 := by
  intro h
  have he := congrArg natDegree (sub_eq_zero.mp h)
  rw [natDegree_pow,natDegree_pow,(B_top w).1,(A_top w).1,
    show w.length+2 = w.length+1+1 by rfl,pow_succ] at he
  have : 0 < 3^(w.length+1) := by positivity
  omega

theorem At17.R_edge (hw : At17 w) :
    Van (R w) (17*depth w) ∧ (R w).coeff (17*depth w) = secondSign w-lowSign w := by
  have ha := (depth_first w).pow 17
  have hh := (second_first w).pow 9
  rw [hw.2,show ∀ a : 𝔽, a^9 = a by decide] at hh
  rw [show ∀ a : 𝔽, a^17 = a by decide] at ha
  exact ⟨hh.1.sub ha.1,by rw [R,coeff_sub,hh.2.1,ha.2.1,lowSign]⟩

theorem At17.R_first (hw : At17 w) :
    First (R w) (17*depth w+excess17 w) (sign17 w) := by
  have h : 17*depth w ≤ (R w).natTrailingDegree :=
    ENat.coe_le_coe.mp (hw.R_edge.1.trans_eq (trailingDegree_eq_natTrailingDegree (R_ne_zero w)))
  rw [excess17,Nat.add_sub_of_le h]
  exact ⟨(trailingDegree_eq_natTrailingDegree (R_ne_zero w)).ge,rfl,
    coeff_natTrailingDegree_ne_zero.mpr (R_ne_zero w)⟩

theorem First.read_R (hf : First (R w) (17*depth w+k) a) :
    excess17 w = k ∧ sign17 w = a := by
  rw [excess17,sign17,natTrailingDegree_eq_of_trailingDegree_eq_some hf.order,
    Nat.add_sub_cancel_left]
  exact ⟨rfl,hf.2.1⟩

theorem At17.positive_iff (hw : At17 w) :
    0 < excess17 w ↔ lowSign w = secondSign w := by
  constructor
  · intro h
    have hh := le_order_iff.mp hw.R_first.1 (17*depth w) (by omega)
    rwa [hw.R_edge.2,sub_eq_zero,eq_comm] at hh
  · intro h
    by_contra! hn
    have hf := hw.R_first
    rw [show excess17 w = 0 by omega,add_zero] at hf
    exact hf.2.2 (hf.2.1.symm.trans (hw.R_edge.2.trans (sub_eq_zero.mpr h.symm)))

theorem At17.survives (hw : At17 w) (hb : b ≠ 0) (hr : excess17 w < depth w) :
    First (D (end17 w b)) (294*depth w+3*excess17 w) (b*lowSign w*sign17 w) ∧
    J (end17 w b) = 24*depth w + 3*excess17 w := by
  have hz := hw.z_first
  have hf := hw.R_first
  have hx := (((hz.pow 243).mul (hf.pow 3)).scale hb)
  rw [show lowSign w^243 = lowSign w from field_frob _ 5,
    show ∀ a : 𝔽, a^3 = a by decide,← mul_assoc b,
    show 243*depth w+3*(17*depth w+excess17 w) = 294*depth w+3*excess17 w by omega] at hx
  have ht := ((hz.1.pow 279).mul hf.1).left (C b)
  have hh : First (D (end17 w b)) (294*depth w+3*excess17 w) (b*lowSign w*sign17 w) := by
    apply hx.congr (m := 279*depth w+(17*depth w+excess17 w)) _ (by omega)
    apply (((hw.reduction hb).cut (by omega :
      279*depth w+(17*depth w+excess17 w) ≤ 297*depth w)).add ht).rewrite_poly
    ring
  have hd := (hw.end_orders hb).2.1
  exact ⟨hh,by rw [J,natTrailingDegree_eq_of_trailingDegree_eq_some hh.order,hd]; omega⟩

theorem At17.endpoint (hw : At17 w) (hb : b ≠ 0) (hr : depth w ≤ excess17 w) :
    Van (D (end17 w b)) (297*depth w) := by
  have hz := hw.z_first.1
  have hf := hw.R_first.1
  exact (hw.reduction hb).perturb ((((hz.pow 243).mul (hf.pow 3)).cut (by omega)).add
    (((hz.pow 279).mul hf).cut (by omega)) |>.left _) le_rfl

end WittCarryAtlas.Ternary
