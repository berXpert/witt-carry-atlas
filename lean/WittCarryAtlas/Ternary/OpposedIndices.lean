import WittCarryAtlas.Ternary.OpposedBases
import WittCarryAtlas.Ternary.OpposedRatio

/-! # Every positive index occurs for genuine Witt words in both families -/
noncomputable section
open Polynomial

namespace WittCarryAtlas.Ternary
open Witt
local notation "𝔽" => ZMod 3
local notation "𝒫" => Polynomial (ZMod 3)
local notation "Steps" => List (𝔽 × 𝔽)
local notation "Mat" => Matrix (Fin 2) (Fin 2) 𝒫

variable {j r : ℕ} {l : Steps} {L : Mat}

theorem returning_readout (hc : balance 1 1 l = 0)
    (h : near (j+1) (transfer 1 1 l) (1+(X : 𝒫)^j • L)) (i : ℕ) (hi : i ≤ j) :
    (transferState 1 1 1 0 l).1.coeff i = (if i = j then -(L 0 1).coeff 0 else 0) ∧
    (transferState 1 1 0 1 l).1.coeff i = (if i = j then (L 0 0).coeff 0 else 0) := by
  obtain ⟨R,hR⟩ := h
  have hg := (transfer_linear (a := 1) one_ne_zero 1 1 0 l).1
  have hf := (transfer_linear (a := 1) one_ne_zero 1 0 1 l).1
  simp [hc,hR,smul_eq_mul] at hg hf
  rw [hg,eq_sub_of_add_eq hf]
  rw [show 1 + X^j*L 0 0 + X^(j+1)*R 0 0 - 1 =
    X^j*L 0 0 + X^(j+1)*R 0 0 by abel]
  by_cases he : i = j
  · subst i
    simp [coeff_X_pow_mul']
  · simp [coeff_X_pow_mul',he,show ¬j ≤ i by omega,show ¬j+1 ≤ i by omega]

theorem all_survivors (hj : 0 < j) (hr : r = 1 ∨ r = 2) :
    ∃ l : Steps, validSteps l ∧ balance 1 1 l = 0 ∧ endDigit 1 l = 1 ∧
      l ≠ [] ∧ survivor 1 1 l r j 1 := by
  obtain ⟨hh,hk,_⟩ := returning_all j hj
  have h : realizes j (if r = 1 then loopK else loopH) := by split <;> assumption
  obtain ⟨P,⟨l,hl,hc,he,rfl⟩,hP⟩ := h
  have hsel : selected (transferState 1 1 1 0 l).1 (transferState 1 1 0 1 l).1 j r 1 := by
    refine ⟨one_ne_zero,?_,?_⟩
    · intro i hi
      simpa only [if_neg hi.ne] using returning_readout hc hP i hi.le
    · obtain ⟨hg,hf⟩ := returning_readout hc hP j le_rfl
      rcases hr with rfl|rfl
      · exact .inl ⟨rfl,by simpa [loopK] using hg⟩
      · exact .inr ⟨rfl,by simpa [loopH] using hg,by simpa [loopH] using hf⟩
  have hn : l ≠ [] := by
    intro he'
    subst l
    simp [selected,transferState] at hsel
  obtain ⟨k,s,x,_,hb,hk'⟩ := selected_exists one_ne_zero one_ne_zero hl hn
  have he' := (selected_unique hsel hk').1
  exact ⟨l,hl,hc,he,hn,by rw [survivor,if_neg hn]; exact ⟨hj,by omega,hsel⟩⟩

theorem all_ratios (hj : 0 < j) (hr : r = 1 ∨ r = 2) :
    ∃ w, narrow w ∧ familyRatio w r j ∧
      (A w).coeff (A w).natTrailingDegree = (if r = 1 then -1 else 1) := by
  obtain ⟨l,hl,hc,_,hn,h⟩ := all_survivors hj hr
  have hw := flanked l hl hc h
  obtain ⟨_,_,_,he,hm⟩ := long_ratio hn h hw
  refine ⟨_,hm,he,?_⟩
  obtain ⟨k,_,_,_,hf⟩ := hw
  rw [hf.index,hf.2.1]
  split <;> simp

end WittCarryAtlas.Ternary
