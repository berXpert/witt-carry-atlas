import WittCarryAtlas.Ternary.SeedWindows
import WittCarryAtlas.Ternary.Pivot17

/-! # The signed example and its opposite-sign control -/
noncomputable section
open Polynomial

namespace WittCarryAtlas.Ternary
open Witt
local notation "𝔽" => ZMod 3
local notation "𝒫" => Polynomial (ZMod 3)
variable {w : List 𝔽} {a b c u v i : 𝔽} {s n h : ℕ}
variable {j m k : ℕ}
variable {x y z t : 𝒫} {l : List 𝔽}

abbrev seed17 := entryTwo pivot17 (-1) 1
abbrev control17 := entryTwo pivot17 1 1

theorem seed17_data :
    At17 seed17 ∧ depth seed17 = 216 ∧ secondDepth seed17 = 408 ∧
    lowSign seed17 = 1 ∧ secondSign seed17 = 1 ∧ First (R seed17) 3699 1 ∧
    excess17 seed17 = 27 ∧ sign17 seed17 = 1 := by
  obtain ⟨hw,hd,he,_,hh,hf⟩ := pivot_data
  have hb : (-1:𝔽) ≠ 0 := by decide
  obtain ⟨ht,hx,hy,ha,hj⟩ := hw.enter17 (by omega) hb one_ne_zero
  have hv := hw.pivot_R (by omega) hb one_ne_zero
  rw [neg_neg,map_one,one_mul] at hv
  have hg := hf.pow 3
  rw [sub_pow_char,one_pow] at hg
  have hr : First (R seed17) 3699 1 := by
    apply hg.congr (m := 48*secondDepth pivot17+4*depth pivot17) _ (by omega)
    apply hv.rewrite_poly
    unfold seed17
    ring
  unfold seed17 at *
  refine ⟨ht,by omega,by omega,ha.trans hh,by rw [hj,neg_neg],hr,?_⟩
  apply First.read_R
  rwa [show 17*depth (entryTwo pivot17 (-1) 1)+27 = 3699 by omega]

theorem control17_data :
    At17 control17 ∧ depth control17 = 216 ∧ secondDepth control17 = 408 ∧
    lowSign control17 = 1 ∧ secondSign control17 = -1 ∧
    excess17 control17 = 0 ∧ sign17 control17 = 1 := by
  obtain ⟨hw,hd,he,_,hh,_⟩ := pivot_data
  obtain ⟨ht,hx,hy,ha,hj⟩ := hw.enter17 (by omega) one_ne_zero one_ne_zero
  unfold control17
  refine ⟨ht,by omega,by omega,ha.trans hh,hj,First.read_R ⟨ht.R_edge.1,?_,one_ne_zero⟩⟩
  rw [Nat.add_zero,ht.R_edge.2,hj,ha,hh]
  decide

theorem signed_witness (hb : b ≠ 0) :
    First (D (end17 seed17 b)) 63585 b ∧ J (end17 seed17 b) = 5265 := by
  obtain ⟨hw,hd,_,ha,_,_,hr,hf⟩ := seed17_data
  have ht := hw.survives hb (by omega)
  rw [hd,hr,ha,hf,mul_one,mul_one] at ht
  exact ht

theorem control_witness (hb : b ≠ 0) :
    First (D (end17 control17 b)) 63504 b ∧ J (end17 control17 b) = 5184 := by
  obtain ⟨hw,hd,_,ha,_,hr,hf⟩ := control17_data
  have ht := hw.survives hb (by omega)
  rw [hd,hr,ha,hf,mul_one,mul_one] at ht
  exact ht

theorem witness_digits :
    end17 seed17 (-1) = [1,0,2,0,2,1,1,1,0,2,1,0,0,1,2,2,2,0,2,2] ∧
    end17 control17 (-1) = [1,0,2,0,2,1,1,1,0,1,1,0,0,1,2,2,2,0,2,2] := by
  simp [end17,source17,mid17,start17,zz,twoZeros,repeatAt,entryTwo,entryOne,
    seed17,control17,pivot17,short17,show (-1:𝔽) = 2 by decide]
  decide

end WittCarryAtlas.Ternary
