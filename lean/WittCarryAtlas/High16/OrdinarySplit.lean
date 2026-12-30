import WittCarryAtlas.High16.OrdinaryLead

/-! A forced resonance and sign at opposite last digits, a lower bound at equal digits. -/
noncomputable section
namespace WittCarryAtlas.High16.Ordinary
open Polynomial Witt
open Ternary hiding Van P
open Transport (Van P)
local notation "𝔽" => ZMod 3
variable {z : List 𝔽} {a b : 𝔽}

theorem equal (h : Ordinary z a a) (hh : highStem (z++[a]++[a])) :
    5*depth z ≤ 2*excessDepth z := by
  obtain ⟨ho,hl⟩ := h.excess
  have vm : Van (depth z) (A z) := (depth_first z).1
  have vj : Van (excessDepth z) (rest z) := ho.ge
  have hf : First (rest z) (excessDepth z) ((rest z).coeff (excessDepth z)) :=
    ⟨vj,rfl,ho.coeff_ne_zero⟩
  by_contra! hn
  have ht := (h.comparison hh).lower (by omega : 3*excessDepth z+1 ≤ _)
  rw [Thirds.response,sub_self,mul_zero,zero_mul,add_zero] at ht
  have ht := ht.add ((((vm.pow 3).mul (vj.pow 2)).scale (C a*C (digit z a))).lower (by omega))
  have ht := ht.sub ((((vm.pow 5).mul vj).scale (C a)).lower (by omega))
  have hv : Van (3*excessDepth z+1) (rest z^3) := by convert ht using 1; ring
  exact (hf.pow 3).order.coeff_ne_zero (le_order_iff.mp hv _ (by omega))

theorem opposite (h : Ordinary z a b) (hh : highStem (z++[a]++[b])) (hne : b ≠ a) :
    3*excessDepth z = 7*depth z ∧
    (rest z).coeff (excessDepth z) = digit z a*a*lowSign z := by
  obtain ⟨ho,hl⟩ := h.excess
  have := depth_pos z
  have vm : Van (depth z) (A z) := (depth_first z).1
  have vj : Van (excessDepth z) (rest z) := ho.ge
  have hf : First (rest z) (excessDepth z) ((rest z).coeff (excessDepth z)) :=
    ⟨vj,rfl,ho.coeff_ne_zero⟩
  have ht := (h.comparison hh).lower (by omega : 7*depth z+1 ≤ _)
  have ht := ht.add ((((vm.pow 3).mul (vj.pow 2)).scale (C b*C (digit z a))).lower (by omega))
  have ht := ht.sub ((((vm.pow 5).mul vj).scale (C b)).lower (by omega))
  have hs := (show ∀ a b : 𝔽, a ≠ 0 → b ≠ 0 → b ≠ a → a-b = -a by decide)
    _ _ h.ha h.hb hne
  rw [Thirds.response,← map_sub,hs,map_neg] at ht
  have hv : Van (7*depth z+1) (rest z^3-C (digit z a*a)*A z^7) := by
    rw [map_mul]; convert ht using 1; ring
  have hg := ((depth_first z).pow 7).scale (mul_ne_zero h.digit_ne h.ha)
  have he : 3*excessDepth z = 7*depth z := by
    by_contra hn
    have hm := (hf.pow 3).order.sub_of_ne hg.order hn
    have := ENat.coe_le_coe.mp (hv.trans hm.le)
    omega
  have hc := (hf.pow 3).2.1
  rw [he] at hc
  have hi := le_order_iff.mp hv (7*depth z) (by omega)
  rw [coeff_sub,sub_eq_zero,hc,hg.2.1,
    show ∀ x : 𝔽, x^3 = x by decide,show ∀ x : 𝔽, x^7 = x by decide] at hi
  exact ⟨he,hi⟩

theorem split (h : Ordinary z a b) (hh : highStem (z++[a]++[b])) :
    (b = a ∧ 5*depth z ≤ 2*excessDepth z) ∨
    (b = -a ∧ 3*excessDepth z = 7*depth z ∧
      (rest z).coeff (excessDepth z) = digit z a*a*lowSign z) := by
  by_cases he : b = a
  · subst b; exact .inl ⟨rfl,h.equal hh⟩
  exact .inr ⟨(show ∀ a b : 𝔽, a ≠ 0 → b ≠ 0 → b ≠ a → b = -a by decide)
    _ _ h.ha h.hb he,h.opposite hh he⟩

end WittCarryAtlas.High16.Ordinary
