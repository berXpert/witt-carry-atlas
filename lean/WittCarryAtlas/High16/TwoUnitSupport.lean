import WittCarryAtlas.High16.Derivative
import WittCarryAtlas.Ternary.FourBranches

/-! A safe two-unit tie that matches below 5m has two sparse responses. -/
noncomputable section
namespace WittCarryAtlas.High16
open Polynomial Witt
open Ternary hiding P Van
open Transport (Van P)
local notation "𝔽" => ZMod 3
variable {z y : List 𝔽} {a b c : 𝔽} {r : P}

theorem two_unit_derivatives (hs : Safe (z++[a]++[b])) (ha : a ≠ 0) (hb : b ≠ 0)
    (ht : tied (z++[a]++[b])) (hr : represents (z++[a]++[b]) r)
    (hc : derivative r = 0) (hd : matched (z++[a]++[b]) r) :
    let v := z++[a]++[b]
    let x := depth v/3
    Van (9*x-1) (derivative (delayedChild v)) ∧ Van (5*x-1) (derivative (A v)) := by
  let v := z++[a]++[b]
  let x := depth v/3
  have hu : unitEnd (z++[a]) := ⟨z,a,ha,rfl⟩
  obtain ⟨hm,he⟩ := before_tie hu hb ht
  change 2*depth v = _ at hm
  have hp := depth_pos v
  have hx : depth v = 3*x := by unfold x; omega
  have h := covered_safe hs ht
  have hk : 5*depth v ≤ 2*delay v := h.delay_bound hr hd
  have ht' : IsSign (trigger v) := sq_eq_one_iff.mp (unit_sq ht.trigger_ne)
  have hv : Van (8*x) (delayedChild v + C (trigger v)*A v^2 - A (z++[a])^3) := by
    have heq : delayedChild v = B v - C (trigger v)*A v^2 := U_append_sign v ht'
    rw [heq,sub_add_cancel]
    have hz : Safe (z++[a]) := hs.prefix
    have hscale := hu.scales.1
    exact hz.unit_cube hu hb (by omega) (by omega) (by omega)
  have vs : HasOrder (A v) (3*x) := hx ▸ (show HasOrder (A v) (depth v) from d_eq_natTrailingDegree _)
  have ve : HasOrder (delayedChild v) (delay v) := d_eq_natTrailingDegree _
  apply matched_derivatives (by omega) vs ve (by omega) ht.trigger_ne hc hv
  exact Van.lower hd (by change 15*x ≤ 5*depth v; omega)

/-- These cutoffs are strict. Each surviving monomial has exponent divisible by 3. -/
theorem two_unit_support (hs : Safe (z++[a]++[b])) (ha : a ≠ 0) (hb : b ≠ 0)
    (ht : tied (z++[a]++[b])) (hh : highStem (z++[a]++[b])) :
    let v := z++[a]++[b]
    let m := depth v
    (∀ i, i < 3*m → (delayedChild v).coeff i ≠ 0 → 3 ∣ i) ∧
    (∀ i, 3*i < 5*m → (A v).coeff i ≠ 0 → 3 ∣ i) := by
  let v := z++[a]++[b]
  have h := covered_safe hs ht
  have hm : 2*depth v = 3*depth (z++[a]) := (before_tie ⟨z,a,ha,rfl⟩ hb ht).1
  obtain ⟨r,hr,hc⟩ : ∃ r : P, represents v r ∧ derivative r = 0 := by
    by_cases hn : shortPrefix z
    · obtain ⟨y,c,rfl,hc,hy⟩ := hn
      refine ⟨_,short_represents hs hy hc ha hb ht,?_⟩
      rw [derivative_pow,show (↑(27:ℕ):𝔽) = 0 by decide,map_zero,zero_mul,zero_mul]
    · exact ⟨0,ordinary_represents hs ha hb ht hn,map_zero _⟩
  obtain ⟨he,hs'⟩ := two_unit_derivatives hs ha hb ht hr hc (h.high_matched hr hh)
  exact ⟨fun i hi => cube_support he (by change i < 3*depth v at hi; unfold v at *; omega),
    fun i hi => cube_support hs' (by change 3*i < 5*depth v at hi; unfold v at *; omega)⟩

end WittCarryAtlas.High16
