import WittCarryAtlas.High16.ThirdsModel

/-! The common prefix test, and the coefficient identifying the last-digit split. -/
noncomputable section
namespace WittCarryAtlas.High16.Thirds
open Polynomial Witt Entry
open Ternary hiding P Van
open Transport (P Van)
local notation "𝔽" => ZMod 3
variable {v : List 𝔽} {p a b : 𝔽} {r : ℕ}

theorem tail_close (h : Thirds v) (hp : p ≠ 0) :
    Van (5*depth v) (tail v p-delta v) := by
  have vz : Van (depth v) (zeroA v) := h.first_zero.ge
  have ht := ((h.tail_formula hp).lower (by omega : 5*depth v ≤ _)).add (vz.pow 5)
  have ht := ht.sub ((((vz.pow 2).scale (1+C p*C (secondSign v))).mul h.second_zero).lower (by omega))
  convert ht using 1
  ring

theorem Case.leading (w : Case v p a b) (hh : highStem (stem v p a b)) :
    Van (14*depth v+1) (delta v^3+C (sign v p a)*(C a-C b)*A (opened v p)^7) := by
  have := depth_pos v
  have vm : Van (2*depth v) (A (opened v p)) := (w.base.opening w.hp).1 ▸ (depth_first _).1
  have vz : Van (depth v) (zeroA v) := w.base.first_zero.ge
  have vj := w.base.tail_low w.hp
  have hc := (w.base.tail_close w.hp).pow 3
  rw [sub_pow_char] at hc
  have h := (w.test hh).lower (by omega : 14*depth v+1 ≤ _)
  have h := h.sub ((((vm.pow 5).mul vj).scale (C b)).lower (by omega))
  have h := h.add ((((vm.pow 3).mul (vj.pow 2)).scale (C b*C (sign v p a))).lower (by omega))
  have h := (h.add ((vz.pow 15).lower (by omega))).sub (hc.lower (by omega))
  unfold response at h
  convert h using 1
  ring

theorem Case.delta_bound (w : Case v p a b) (hh : highStem (stem v p a b))
    (hr : depth v = 3*r) : Van (14*r) (delta v) := by
  have vm : Van (2*depth v) (A (opened v p)) := (w.base.opening w.hp).1 ▸ (depth_first _).1
  have h := ((w.leading hh).lower (by omega : 14*depth v ≤ _)).sub
    (((vm.pow 7).scale (C (sign v p a)*(C a-C b))).lower (by omega))
  rw [add_sub_cancel_right,← expand_cube] at h
  apply le_order_iff.mpr
  intro i hi
  have ht := le_order_iff.mp h (3*i) (by omega)
  rwa [coeff_expand_mul' (by decide : 0 < 3)] at ht

theorem Case.grid (w : Case v p a b) (hh : highStem (stem v p a b))
    (hr : depth v = 3*r) : supported (zeroA v) 3 (5*r) := by
  have hz : First (zeroA v) (depth v) ((zeroA v).coeff (depth v)) :=
    ⟨w.base.first_zero.ge,rfl,w.base.first_zero.coeff_ne_zero⟩
  apply factor_support (g:=zeroA v) (q:=C (secondSign v)*B v) (n:=3*depth v) (by decide)
  · rw [expand_cube]; exact (hz.pow 3).order
  · rw [expand_cube,expand_cube,mul_pow,← map_pow,show ∀ l : 𝔽, l^3 = l by decide]
    have hc : (C (secondSign v):P)^2 = 1 := by rw [← map_pow,unit_sq (second_first v).2.2,map_one]
    have hf := ((w.delta_bound hh hr).scale (-C (secondSign v))).lower
      (by omega : 3*depth v+5*r ≤ _)
    unfold delta at hf
    convert hf using 1
    linear_combination -zeroA v^4*hc

theorem first_open (h : Thirds v) (hp : p ≠ 0) :
    First (A (opened v p)) (2*depth v) (-p) := by
  have hx : First (zeroA v) (depth v) ((zeroA v).coeff (depth v)) :=
    ⟨h.first_zero.ge,rfl,h.first_zero.coeff_ne_zero⟩
  have hz := (hx.pow 2).scale (neg_ne_zero.mpr hp)
  rw [unit_sq hx.2.2,mul_one] at hz
  have hv : Van (3*depth v) (A (opened v p)-C (-p)*zeroA v^2) := by
    rw [first_unit _ hp,map_neg,neg_mul,sub_neg_eq_add,sub_add_cancel]
    exact h.second_zero
  have := depth_pos v
  exact hz.congr hv (by omega)

theorem Case.split_coeff (w : Case v p a b) (hh : highStem (stem v p a b))
    (hr : depth v = 3*r) :
    (delta v).coeff (14*r) = if b = a then 0 else -secondSign v := by
  have hm := ((w.base.first_open w.hp).pow 7).2.1
  have ht := le_order_iff.mp (w.leading hh) (14*depth v) (by omega)
  rw [coeff_add,← expand_cube,← map_sub,← map_mul,coeff_C_mul,
    show 14*depth v = 7*(2*depth v) by omega,hm,show 7*(2*depth v) = 3*(14*r) by omega,
    coeff_expand_mul' (by decide : 0 < 3)] at ht
  rw [show (delta v).coeff (14*r) = -(sign v p a*(a-b)*(-p)^7) from eq_neg_of_add_eq_zero_left ht]
  exact (show ∀ p l a b : 𝔽, p ≠ 0 → l ≠ 0 → a ≠ 0 → b ≠ 0 → p+l-a ≠ 0 →
    -((p+l-a)*(a-b)*(-p)^7) = if b = a then 0 else -l by decide)
      _ _ _ _ w.hp (second_first v).2.2 w.ha w.hb w.sign_ne

end WittCarryAtlas.High16.Thirds
