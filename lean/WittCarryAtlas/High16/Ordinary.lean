import WittCarryAtlas.High16.ThirdsUnique

/-! Entry data for ordinary stems z a b with z ending in at least two units. -/
noncomputable section
namespace WittCarryAtlas.High16
open Polynomial Witt
open Ternary hiding Van P
open Transport (Van P)
local notation "𝔽" => ZMod 3

structure Ordinary (z : List 𝔽) (a b : 𝔽) : Prop where
  safe : Safe z
  unit : unitEnd z
  long : ¬shortPrefix z
  ha : a ≠ 0
  hb : b ≠ 0
  tie : tied (z++[a]++[b])

namespace Ordinary

def rest (z : List 𝔽) := B z-C (trigger z)*A z^2
def digit (z : List 𝔽) (a : 𝔽) := trigger z-a

variable {z : List 𝔽} {a b : 𝔽}

theorem stem_safe (h : Ordinary z a b) : Safe (z++[a]++[b]) :=
  (h.safe.unit h.ha).unit h.hb

theorem orders (h : Ordinary z a b) :
    depth (z++[a]++[b]) = 3*depth z ∧ 2*depth z ≤ secondDepth z ∧
    depth (z++[a]) = 2*depth z ∧ secondDepth (z++[a]) = 3*depth z := by
  obtain ⟨hd,he⟩ := two_before h.unit h.ha h.hb h.tie
  obtain ⟨hf,hg⟩ := before_tie ⟨_,a,h.ha,rfl⟩ h.hb h.tie
  omega

theorem trigger_eq (h : Ordinary z a b) :
    trigger (z++[a]++[b]) = digit z a := by
  have h1 := (before_tie ⟨z,a,h.ha,rfl⟩ h.hb h.tie).2
  have hc := ((after_unit z h.ha).three_halves h.hb h1).2.2
  have ho : HasOrder (A z) (depth z) := d_eq_natTrailingDegree _
  rw [hc,lowSign,h.orders.2.2.1,
    show A (z++[a]) = _ from U_append_sign _ (sq_eq_one_iff.mp (unit_sq h.ha)),
    coeff_sub,coeff_C_mul,ho.coeff_sq,unit_sq ho.coeff_ne_zero,mul_one]
  rfl

theorem digit_ne (h : Ordinary z a b) : digit z a ≠ 0 :=
  h.trigger_eq ▸ h.tie.trigger_ne

theorem child (h : Ordinary z a b) : A (z++[a]) = rest z+C (digit z a)*A z^2 := by
  rw [show A (z++[a]) = _ from U_append_sign _ (sq_eq_one_iff.mp (unit_sq h.ha)),
    rest,digit,map_sub]
  ring

theorem above (he : 2*depth z < secondDepth z) :
    trigger z = 0 ∧ rest z = B z := by
  have hc : trigger z = 0 := le_order_iff.mp (second_first _).1 _ he
  exact ⟨hc,by rw [rest,hc,map_zero,zero_mul,sub_zero]⟩

theorem at_tie (ht : tied z) : rest z = delayedChild z :=
  (show delayedChild z = B z-C (trigger z)*A z^2 from
    U_append_sign _ (sq_eq_one_iff.mp (unit_sq ht.trigger_ne))).symm

def excessDepth (z : List 𝔽) := if 2*depth z < secondDepth z then secondDepth z else delay z

theorem excess (h : Ordinary z a b) :
    HasOrder (rest z) (excessDepth z) ∧ 2*depth z < excessDepth z := by
  unfold excessDepth
  split
  · rename_i he
    rw [(above he).2]
    exact ⟨e_eq_natTrailingDegree _,he⟩
  · rename_i he
    have ht : tied z := le_antisymm (le_of_not_gt he) h.orders.2.1
    rw [at_tie ht]
    exact ⟨d_eq_natTrailingDegree _,(cancelsAt_iff.mpr ⟨ht,rfl⟩).2⟩

theorem delay_bound (h : Ordinary z a b) (hh : highStem (z++[a]++[b])) :
    Van (9*depth z) (delayedChild (z++[a]++[b])) := by
  have hd := ordinary_high (clear_of_safe h.stem_safe) h.ha h.hb h.tie h.long hh
  rw [h.orders.1] at hd
  exact (ENat.coe_le_coe.mpr (show 9*depth z ≤ delay (z++[a]++[b]) by omega)).trans
    (d_eq_natTrailingDegree _).ge

theorem response_derivative (h : Ordinary z a b) (hh : highStem (z++[a]++[b])) :
    Van (5*depth z-1) (derivative (A (z++[a]++[b]))) := by
  have hr := ordinary_represents h.stem_safe h.ha h.hb h.tie h.long
  have hv := (two_unit_derivatives h.stem_safe h.ha h.hb h.tie hr (map_zero _)
    ((covered_safe h.stem_safe h.tie).high_matched hr hh)).2
  rwa [h.orders.1,Nat.mul_div_cancel_left _ (by decide : 0 < 3)] at hv

end Ordinary
end WittCarryAtlas.High16
