import WittCarryAtlas.High16.ThirdsGrid

/-! Identical final signs determine the entire triple. -/
noncomputable section
namespace WittCarryAtlas.High16.Thirds
open Polynomial Witt Entry
open Ternary hiding P Van
open Transport (P Van)
local notation "𝔽" => ZMod 3
variable {v : List 𝔽} {p a : 𝔽}

theorem Case.equal_tail (w : Case v p a a) (hh : highStem (stem v p a a)) :
    Van (5*depth v) (tail v p) := by
  have h := w.test hh
  rw [response,sub_self,mul_zero,zero_mul,add_zero] at h
  have vm : Van (2*depth v) (A (opened v p)) := (w.base.opening w.hp).1 ▸ (depth_first _).1
  have vz : Van (depth v) (zeroA v) := w.base.first_zero.ge
  by_contra hn
  obtain ⟨ho,hl⟩ := first_mismatch hn
  let d := (tail v p).natTrailingDegree
  have vj : Van d (tail v p) := ho.ge
  have hd : d < 5*depth v := hl
  have hx := (h.lower (by omega : 3*d+1 ≤ _)).sub
    ((((vm.pow 5).mul vj).scale (C a)).lower (by omega))
  have hx := hx.add ((((vm.pow 3).mul (vj.pow 2)).scale (C a*C (sign v p a))).lower (by omega))
  have hx := hx.add ((vz.pow 15).lower (by omega))
  have hv : Van (3*d+1) (tail v p^3) := by convert hx using 1; ring
  have hf : First (tail v p) d ((tail v p).coeff d) := ⟨vj,rfl,ho.coeff_ne_zero⟩
  exact ((hf.pow 3).order.coeff_ne_zero) (le_order_iff.mp hv _ (by omega))

theorem Case.equal_digits (w : Case v p a a) (hh : highStem (stem v p a a)) :
    p = -secondSign v ∧ a = secondSign v := by
  have h := w.test hh
  rw [response,sub_self,mul_zero,zero_mul,add_zero] at h
  have vm : Van (2*depth v) (A (opened v p)) := (w.base.opening w.hp).1 ▸ (depth_first _).1
  have vj := w.equal_tail hh
  have hv := h.add ((((vm.pow 3).mul (vj.pow 2)).scale (C a*C (sign v p a))).lower (by omega))
  have ht : Van (16*depth v) (tail v p^3+C a*(A (opened v p)^5*tail v p)-zeroA v^15) := by
    convert hv using 1; ring
  have := depth_pos v
  have hm := (w.base.first_open w.hp).pow 5
  have hx : First (zeroA v) (depth v) ((zeroA v).coeff (depth v)) :=
    ⟨w.base.first_zero.ge,rfl,w.base.first_zero.coeff_ne_zero⟩
  have hc := le_order_iff.mp ht (15*depth v) (by omega)
  rw [coeff_sub,coeff_add,(hx.pow 15).2.1,coeff_C_mul,
    show 15*depth v = 5*(2*depth v)+5*depth v by omega,
    coeff_mul_of_order_ge hm.1 vj,hm.2.1,← expand_cube,
    show 5*(2*depth v)+5*depth v = 3*(5*depth v) by omega,
    coeff_expand_mul' (by decide : 0 < 3)] at hc
  have he : a = -p :=
    (show ∀ p a j z : 𝔽, p ≠ 0 → a ≠ 0 → z ≠ 0 →
      j+a*((-p)^5*j)-z^15 = 0 → a = -p by decide) _ _ _ _ w.hp w.ha hx.2.2 hc
  have hz := w.sign_ne
  rw [sign,he] at hz
  have hp := (show ∀ p l : 𝔽, p ≠ 0 → l ≠ 0 → p+l-(-p) ≠ 0 → p = -l by decide)
    _ _ w.hp (second_first v).2.2 hz
  exact ⟨hp,by rw [he,hp,neg_neg]⟩

end WittCarryAtlas.High16.Thirds
