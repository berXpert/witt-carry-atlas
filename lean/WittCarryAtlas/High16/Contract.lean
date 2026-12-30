import WittCarryAtlas.High16.TwoUnitSupport

/-! Contract the short test through its boundary coefficient. -/
noncomputable section
namespace WittCarryAtlas.High16
open Polynomial Witt
open Ternary hiding P Van
open Transport (Van P)
local notation "𝔽" => ZMod 3
variable {n : ℕ} {s e f g : P}

theorem supported_contract (h : ∀ i, i < n → f.coeff i ≠ 0 → 3 ∣ i) :
    Van n (f - (contract 3 f)^3) := by
  apply le_order_iff.mpr
  intro i hi
  rw [coeff_sub,sub_eq_zero,← expand_cube,coeff_expand (by decide : 0 < 3)]
  split
  · rename_i he
    rw [coeff_contract (by decide : 3 ≠ 0),Nat.div_mul_cancel he]
  · rename_i he
    exact by_contra fun hc => he (h i hi hc)

theorem cubic_comparison (h : Van (3*n+1) (f-g^3)) :
    (Van (3*n) f ↔ Van n g) ∧ f.coeff (3*n) = g.coeff n := by
  have eq (i : ℕ) (hi : i ≤ 3*n) : f.coeff i = if 3 ∣ i then g.coeff (i/3) else 0 := by
    have ht := le_order_iff.mp h i (by omega)
    rwa [coeff_sub,sub_eq_zero,← expand_cube,coeff_expand (by decide : 0 < 3)] at ht
  have at_three (i : ℕ) (hi : i ≤ n) : f.coeff (3*i) = g.coeff i := by
    rw [eq _ (by omega),if_pos (dvd_mul_right _ _),Nat.mul_div_cancel_left _ (by decide)]
  refine ⟨⟨fun hf => le_order_iff.mpr fun i hi => ?_,fun hg => le_order_iff.mpr fun i hi => ?_⟩,
    at_three n le_rfl⟩
  · rw [← at_three i hi.le]
    exact le_order_iff.mp hf _ (by omega)
  · rw [eq i hi.le]
    split
    · exact le_order_iff.mp hg _ (by omega)
    · rfl

private theorem contract_product (hp : 0 < n) (vs : Van (6*n) s) (ve : Van (15*n) e)
    (hs : Van (10*n) (s-(contract 3 s)^3)) (he : Van (18*n+1) (e-(contract 3 e)^3))
    (y : P) :
    Van (30*n+1) ((s^2*e-y^27)-((contract 3 s)^2*contract 3 e-y^9)^3) := by
  have vt : Van (6*n) ((contract 3 s)^3) := by
    have hv := vs.sub (hs.lower (by omega))
    rwa [sub_sub_cancel] at hv
  have h := ((vs.powdiff vt hs 1).mul ve).lower (by omega : 30*n+1 ≤ _)
  have h := h.add (((vt.pow 2).mul he).lower (by omega))
  rw [sub_eq_add_neg ((contract 3 s)^2*contract 3 e),add_pow_char]
  convert h using 1
  ring

variable {w y : List 𝔽} {a b c : 𝔽}

def shortSupport (w : List 𝔽) :=
  2*delay w = 5*depth w ∧
  (∀ i, i < 3*depth w → (delayedChild w).coeff i ≠ 0 → 3 ∣ i) ∧
  (∀ i, 3*i < 5*depth w → (A w).coeff i ≠ 0 → 3 ∣ i)

def contractedTest (w y : List 𝔽) :=
  (contract 3 (A w))^2 * contract 3 (delayedChild w) - A y^9

theorem short_contract (hm : depth w = 6*depth y) (hu : shortSupport w) :
    let d := testPoly w (A y^27)
    let p := contractedTest w y
    (matched w (A y^27) ↔ Van (10*depth y) p) ∧
    d.coeff (5*depth w) = p.coeff (10*depth y) := by
  obtain ⟨hk,he,hs⟩ := hu
  have vs : Van (6*depth y) (A w) := by rw [← hm]; exact (d_eq_natTrailingDegree w).ge
  have ve : Van (15*depth y) (delayedChild w) := by
    have ho : HasOrder (delayedChild w) (delay w) := d_eq_natTrailingDegree _
    rw [show 15*depth y = delay w by omega]; exact ho.ge
  have vs' := supported_contract (n:=10*depth y) (f:=A w) (fun i hi => hs i (by omega))
  have ve' := supported_contract (n:=18*depth y+1) (f:=delayedChild w) (by
    intro i hi
    by_cases h : i < 3*depth w
    · exact he i h
    · exact fun _ => by omega)
  have h := contract_product (depth_pos y) vs ve vs' ve' (A y)
  rw [show 30*depth y = 3*(10*depth y) by omega] at h
  dsimp only
  rw [matched,show 5*depth w = 3*(10*depth y) by omega]
  exact cubic_comparison h

theorem contracted_high_iff (hs : Safe (y++[c]++[a]++[b])) (hn : ¬unitEnd y)
    (hc : c ≠ 0) (ha : a ≠ 0) (hb : b ≠ 0) (ht : tied (y++[c]++[a]++[b])) :
    let w := y++[c]++[a]++[b]
    let p := contractedTest w y
    highStem w ↔ shortSupport w ∧ Van (10*depth y) p ∧
      (p.coeff (10*depth y) = 0 ∨ p.coeff (10*depth y) = (A w).coeff (depth w)) := by
  have hm := (short_defect hs hn hc ha hb ht).1
  have h := (covered_safe hs ht).high_iff (short_represents hs hn hc ha hb ht)
  constructor
  · intro hh
    have hu : shortSupport (y++[c]++[a]++[b]) :=
      ⟨short_high hs hn hc ha hb ht hh,two_unit_support hs ha hb ht hh⟩
    obtain ⟨h1,h2⟩ := short_contract hm hu
    rw [h1,h2] at h
    exact ⟨hu,h.mp hh⟩
  · rintro ⟨hu,hp⟩
    obtain ⟨h1,h2⟩ := short_contract hm hu
    rw [h1,h2] at h
    exact h.mpr hp

end WittCarryAtlas.High16
