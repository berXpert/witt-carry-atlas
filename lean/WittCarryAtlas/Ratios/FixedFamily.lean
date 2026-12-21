import WittCarryAtlas.Ratios.FixedRatios

/-! # Distinct genuine representatives of the fixed ratios -/
noncomputable section
namespace WittCarryAtlas.Ratios
open Witt Ternary
local notation "𝔽" => ZMod 3
variable {w u v : List 𝔽} {k h n g : ℕ} {x y r s : ℚ}
set_option maxHeartbeats 1200000

def Scales (f : List 𝔽 → List 𝔽) (r : ℚ) (m : ℕ) :=
  ∀ w, Interior w → ratio w = r →
    Interior (f w) ∧ ratio (f w) = r ∧ depth (f w) = m * depth w

variable {f : List 𝔽 → List 𝔽} {m : ℕ}

theorem Scales.iterate (hf : Scales f r m) (hw : Interior w) (hr : ratio w = r) (n : ℕ) :
    Interior (f^[n] w) ∧ ratio (f^[n] w) = r ∧
    depth (f^[n] w) = m^n * depth w ∧ secondDepth (f^[n] w) = m^n * secondDepth w := by
  have aux : Interior (f^[n] w) ∧ ratio (f^[n] w) = r ∧ depth (f^[n] w) = m^n * depth w := by
    induction n with
    | zero => simpa using And.intro hw hr
    | succ n ih =>
      obtain ⟨hi,he,hd⟩ := hf _ ih.1 ih.2.1
      rw [Function.iterate_succ_apply',hd,ih.2.2,pow_succ',mul_assoc]
      exact ⟨hi,he,rfl⟩
  obtain ⟨hi,he,hd⟩ := aux
  refine ⟨hi,he,hd,?_⟩
  have hs := ratio_eq_iff.mp he
  have ht := ratio_eq_iff.mp hr
  rw [hd] at hs
  apply Nat.cast_injective (R := ℚ)
  rw [Nat.cast_mul,hs,ht,Nat.cast_mul]
  ring

theorem Scales.injective (hf : Scales f r m) (hm : 2 ≤ m) (hw : Interior w)
    (hr : ratio w = r) : Function.Injective (fun n : ℕ => f^[n] w) := by
  intro i j hij
  have he : depth (f^[i] w) = depth (f^[j] w) := congrArg depth hij
  rw [(hf.iterate hw hr i).2.2.1,(hf.iterate hw hr j).2.2.1] at he
  exact Nat.pow_right_injective hm (Nat.eq_of_mul_eq_mul_right (depth_pos w) he)

theorem Scales.infinite (hf : Scales f r m) (hm : 2 ≤ m) (hl : 4/3 < r) (hu : r < 2) :
    Set.Infinite {w : List 𝔽 | Interior w ∧ ratio w = r} := by
  obtain ⟨w,hw,hr⟩ := interior_realization hl hu
  exact Set.infinite_of_injective_forall_mem (hf.injective hm hw hr)
    (fun n => ⟨(hf.iterate hw hr n).1,(hf.iterate hw hr n).2.1⟩)

theorem F_scales (hk : 1 ≤ k) :
    Scales (fun w => F w k) (fixedF k) (54*2^k) := by
  intro w hi hr
  have hw := hi.admitBlock
  obtain ⟨hd,_,hs⟩ := hw.blockF hk
  exact ⟨hs,((hw.F_fixed_iff hk).mpr hr).trans hr,by rw [hd,M,mul_assoc]⟩

theorem E_scales (hk : 1 ≤ k) :
    Scales (fun w => E w k) (fixedE k) (54*2^k) := by
  intro w hi hr
  have hw := hi.admitBlock
  obtain ⟨hd,_,hs⟩ := hw.blockE hk
  exact ⟨hs,((hw.E_fixed_iff hk).mpr hr).trans hr,by rw [hd,M,mul_assoc]⟩

theorem infinite_F (hk : 2 ≤ k) :
    Set.Infinite {w : List 𝔽 | Interior w ∧ ratio w = fixedF k} :=
  (F_scales (k := k) (by omega)).infinite (by have hp : 0 < 2^k := Nat.two_pow_pos k; omega)
    (fixedF_interior hk).1 (fixedF_interior hk).2

theorem infinite_E (hk : 1 ≤ k) :
    Set.Infinite {w : List 𝔽 | Interior w ∧ ratio w = fixedE k} :=
  (E_scales hk).infinite (by have hp : 0 < 2^k := Nat.two_pow_pos k; omega)
    (fixedE_interior hk).1 (fixedE_interior hk).2

theorem E_one_scales : Scales (fun w => E w 1) (28/15) 108 := by
  rw [show (28:ℚ)/15 = fixedE 1 by norm_num [fixedE]]
  exact E_scales le_rfl

theorem fixed_family :
    ∃ w : List 𝔽, Interior w ∧ ratio w = 28/15 ∧
      Function.Injective (fun n : ℕ => (fun v => E v 1)^[n] w) ∧
      ∀ n : ℕ, let u := (fun v => E v 1)^[n] w
               Interior u ∧ ratio u = 28/15 ∧ depth u = 108^n * depth w ∧
                 secondDepth u = 108^n * secondDepth w := by
  obtain ⟨w,hw,hr⟩ := interior_realization (r := 28/15) (by norm_num) (by norm_num)
  exact ⟨w,hw,hr,E_one_scales.injective (by decide) hw hr,E_one_scales.iterate hw hr⟩

theorem infinite_28_15 : Set.Infinite {w : List 𝔽 | Interior w ∧ ratio w = 28/15} :=
  E_one_scales.infinite (by decide) (by norm_num) (by norm_num)

end WittCarryAtlas.Ratios
