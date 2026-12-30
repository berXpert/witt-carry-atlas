import WittCarryAtlas.High16.Ordinary

/-! The ordinary comparison strictly below 15m/2 only needs the generic auxiliary bound. -/
noncomputable section
namespace WittCarryAtlas.High16.Ordinary
open Polynomial Witt
open Ternary hiding Van P
open Transport (Van P)
local notation "𝔽" => ZMod 3
variable {z : List 𝔽} {a b : 𝔽} {n : ℕ}

theorem fourth (ha : a ≠ 0) (he : 2*depth z ≤ secondDepth z) (hn : n ≤ 5*depth z) :
    Van n (B (z++[a]) - (auxC z+C a*A z^4)) := by
  have vm : Van (depth z) (A z) := (depth_first z).1
  have vh : Van (secondDepth z) (B z) := (second_first z).1
  have h := (vm.pow 5).lower hn
  have h := h.sub ((vm.pow 7).lower (by omega))
  have h := h.sub (((vm.pow 8).scale (C a)).lower (by omega))
  have h := h.add ((((vm.pow 2).mul (vh.pow 2)).scale (C a)).lower (by omega))
  have h := h.sub (((vm.pow 4).mul vh).lower (by omega))
  rw [B_append_sign z (sq_eq_one_iff.mp (unit_sq ha))]
  convert h using 1; ring

theorem fourth_cube (hs : Safe z) (hu : unitEnd z) (ha : a ≠ 0)
    (he : 2*depth z ≤ secondDepth z) (hn : 2*n ≤ 9*depth z+1) :
    Van n (B (z++[a]) - (A z^3+C a*A z^4)) := by
  have := depth_pos z
  have := hu.scales.1
  have hc : Van n (auxC z-A z^3) := hs.aux_window hu (by omega) (by omega)
  rw [← sub_sub,sub_right_comm]
  have h := fourth ha he (by omega : n ≤ _)
  rw [← sub_sub,sub_right_comm] at h
  have ht := h.add hc
  rwa [sub_add_sub_cancel] at ht

theorem square (h : Ordinary z a b) (hh : highStem (z++[a]++[b])) :
    Van (8*depth z) (A (z++[a])^3-C (digit z a)*A (z++[a]++[b])^2) := by
  have hu : unitEnd (z++[a]) := ⟨_,a,h.ha,rfl⟩
  have := hu.scales.1
  obtain ⟨_,_,hd,he⟩ := h.orders
  have ht := h.delay_bound hh
  rw [delayedChild,show A (z++[a]++[b]++[trigger (z++[a]++[b])]) = _
    from U_append_sign _ (sq_eq_one_iff.mp (unit_sq h.tie.trigger_ne)),h.trigger_eq] at ht
  have hc : Van (8*depth z) (B (z++[a]++[b])-A (z++[a])^3) :=
    (h.safe.unit h.ha).unit_cube hu h.hb (by omega) (by omega) (by omega)
  convert (ht.lower (by omega : 8*depth z ≤ _)).sub hc using 1; ring

private theorem response_id {m j n a b c : P} (hc : c^2 = 1) (hn : n = j+c*m^2) :
    Thirds.response m j a b c = n^3-c*(m^6-m^3*(a*m^4-b*n^2)) := by
  have h3 : (3 : P) = 0 := by exact_mod_cast (CharP.cast_eq_zero P 3)
  have hn3 : n^3 = j^3+c*m^6 := by
    rw [hn,add_pow_char,mul_pow,show c^3 = c by rw [pow_succ,hc,one_mul]]
    ring
  have hn2 : n^2 = j^2-c*m^2*j+m^4 := by
    rw [hn]
    linear_combination m^4*hc + c*m^2*j*h3
  rw [Thirds.response,hn3,hn2]
  linear_combination -b*m^5*j*hc

def errorTerm (z : List 𝔽) := auxC z-A z^3

theorem error_bound (h : Ordinary z a b) : Van ((9*depth z+1)/2) (errorTerm z) := by
  have := h.unit.scales.1
  have := h.orders.2.1
  have := depth_pos z
  exact h.safe.aux_window h.unit (by omega) (by omega)

theorem refined (h : Ordinary z a b) (hh : highStem (z++[a]++[b])) :
    Van (8*depth z) (Thirds.response (A z) (rest z) (C a) (C b) (C (digit z a))
      + C (digit z a)*A z^3*errorTerm z) := by
  obtain ⟨hs,he,hn,_⟩ := h.orders
  have vm : Van (depth z) (A z) := (depth_first z).1
  have vn : Van (2*depth z) (A (z++[a])) := hn ▸ (depth_first _).1
  have vs : Van (3*depth z) (A (z++[a]++[b])) := hs ▸ (depth_first _).1
  let l := C a*A z^4-C b*A (z++[a])^2+errorTerm z
  have vl : Van (4*depth z) l := (((vm.pow 4).scale (C a)).sub
    (((vn.pow 2).scale (C b)).lower (by omega))).add (h.error_bound.lower (by omega))
  have vy := (vm.pow 3).add (vl.lower (by omega))
  have hx : Van (5*depth z) (A (z++[a]++[b])-(A z^3+l)) := by
    unfold l errorTerm
    rw [show A (z++[a]++[b]) = _ from U_append_sign _ (sq_eq_one_iff.mp (unit_sq h.hb))]
    convert fourth h.ha he le_rfl using 1
    ring
  have hw := ((vs.powdiff vy hx 1).lower (by omega : 8*depth z ≤ _)).add
    ((vl.pow 2).lower (by omega))
  rw [response_id (by rw [← map_pow,unit_sq h.digit_ne,map_one]) h.child]
  have h3 : (3 : P) = 0 := by exact_mod_cast (CharP.cast_eq_zero P 3)
  convert (h.square hh).add (hw.scale (C (digit z a))) using 1
  unfold l
  linear_combination C (digit z a)*A z^3*(C a*A z^4-C b*A (z++[a])^2+errorTerm z)*h3

theorem comparison (h : Ordinary z a b) (hh : highStem (z++[a]++[b])) :
    Van ((15*depth z+1)/2)
      (Thirds.response (A z) (rest z) (C a) (C b) (C (digit z a))) := by
  have vm : Van (depth z) (A z) := (depth_first z).1
  have hx := ((vm.pow 3).scale (C (digit z a))).mul h.error_bound
  have hv := ((h.refined hh).lower (by omega : (15*depth z+1)/2 ≤ _)).sub (hx.lower (by omega))
  rwa [add_sub_cancel_right] at hv

end WittCarryAtlas.High16.Ordinary
