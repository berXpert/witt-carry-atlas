import WittCarryAtlas.Ratios.Right

/-! # Rational realization blocks on genuine ternary Witt words -/
noncomputable section
open Polynomial
namespace WittCarryAtlas.Ratios
open Witt Ternary
local notation "𝔽" => ZMod 3
local notation "𝒫" => Polynomial (ZMod 3)
variable {w : List 𝔽} {b a : 𝔽} {m n k r N : ℕ}
variable {x y z u v j h t : 𝒫}
set_option maxHeartbeats 1200000

def headBlock (w : List 𝔽) (k : ℕ) :=
  w++[0]++(List.replicate k ([1,0] : List 𝔽)).flatten

def F (w : List 𝔽) (k : ℕ) := S (leftArm (stem w k))

theorem F_word (w : List 𝔽) (k : ℕ) : F w k = headBlock w k++[1,1,0,1,0,1,1] := by
  rw [headBlock,← prefix_word]
  simp [F,leftArm,Y,S,I,Z]

def G (w : List 𝔽) (k : ℕ) := I (leftArm (stem w k))

theorem G_word (w : List 𝔽) (k : ℕ) : G w k = headBlock w k++[1,1,0,1,0,1] := by
  rw [headBlock,← prefix_word]
  simp [G,leftArm,Y,S,I,Z]

def E (w : List 𝔽) (k : ℕ) := S (rightArm (stem w k))

theorem E_word (w : List 𝔽) (k : ℕ) : E w k = headBlock w k++[1,2,2,2,0,1,1] := by
  rw [headBlock,← prefix_word]
  simp [E,rightArm,turn,branch,S,I,Z]

def D (w : List 𝔽) (k : ℕ) := I (rightArm (stem w k))

theorem D_word (w : List 𝔽) (k : ℕ) : D w k = headBlock w k++[1,2,2,2,0,1] := by
  rw [headBlock,← prefix_word]
  simp [D,rightArm,turn,branch,I,Z]

theorem Admissible.wing (hw : Admissible w) (hk : 1 ≤ k) :
    Wing (stem w k) (tau w k) ∧ depth (stem w k) = M w k := by
  obtain ⟨hs,hd,hy,hl,hu⟩ := hw.prefix hk
  exact ⟨⟨hs,hy,by omega,by omega⟩,hd⟩

theorem finish_single (hw : unitEnd w) (hl : depth w < secondDepth w)
    (hu : 3*secondDepth w < 4*depth w) :
    depth (I w) = 2*depth w ∧ secondDepth (I w) = 3*secondDepth w :=
  (hw.regular.enter hl hu one_ne_zero).2

theorem Admissible.blockF (hw : Admissible w) (hk : 1 ≤ k) :
    depth (F w k) = 54*M w k ∧ secondDepth (F w k) = 12*tau w k ∧ Interior (F w k) := by
  obtain ⟨ha,hm⟩ := hw.wing hk
  obtain ⟨hd,he⟩ := ha.left
  obtain ⟨-,hl,hu⟩ := ha.2
  have hend : unitEnd (leftArm (stem w k)) := end_unit _ (by decide : (1 : 𝔽) ≠ 0)
  obtain ⟨hx,hy⟩ := finish_pair hend (by omega) (by omega)
  unfold F Interior
  exact ⟨by omega,by omega,end_unit _ one_ne_zero,by omega,by omega⟩

theorem Admissible.blockG (hw : Admissible w) (hk : 1 ≤ k)
    (hg : 27*M w k < 4*tau w k) :
    depth (G w k) = 4*tau w k ∧ secondDepth (G w k) = 54*M w k ∧ Interior (G w k) := by
  obtain ⟨ha,hm⟩ := hw.wing hk
  obtain ⟨hd,he⟩ := ha.left
  obtain ⟨-,hl,hu⟩ := ha.2
  have hend : unitEnd (leftArm (stem w k)) := end_unit _ (by decide : (1 : 𝔽) ≠ 0)
  obtain ⟨hx,hy⟩ := finish_single hend (by omega) (by omega)
  unfold G Interior
  exact ⟨by omega,by omega,end_unit _ one_ne_zero,by omega,by omega⟩

theorem Admissible.blockE (hw : Admissible w) (hk : 1 ≤ k) :
    depth (E w k) = 54*M w k ∧ secondDepth (E w k) = 6*lam w k ∧ Interior (E w k) := by
  obtain ⟨ha,hm⟩ := hw.wing hk
  obtain ⟨hd,he⟩ := ha.right
  obtain ⟨-,hl,hu⟩ := ha.2
  have hend : unitEnd (rightArm (stem w k)) := end_unit _ (by decide : (2 : 𝔽) ≠ 0)
  obtain ⟨hx,hy⟩ := finish_pair hend (by omega) (by omega)
  unfold E lam Interior
  exact ⟨by omega,by omega,end_unit _ one_ne_zero,by omega,by omega⟩

theorem Admissible.blockD (hw : Admissible w) (hk : 1 ≤ k) :
    depth (D w k) = 2*lam w k ∧ secondDepth (D w k) = 54*M w k ∧ Interior (D w k) := by
  obtain ⟨ha,hm⟩ := hw.wing hk
  obtain ⟨hd,he⟩ := ha.right
  obtain ⟨-,hl,hu⟩ := ha.2
  have hend : unitEnd (rightArm (stem w k)) := end_unit _ (by decide : (2 : 𝔽) ≠ 0)
  obtain ⟨hx,hy⟩ := finish_single hend (by omega) (by omega)
  unfold D lam Interior
  exact ⟨by omega,by omega,end_unit _ one_ne_zero,by omega,by omega⟩

theorem Admissible.FG (hw : Admissible w) (hk : 1 ≤ k) :
    (27*M w k < 4*tau w k ↔ 3*depth (F w k) < 2*secondDepth (F w k)) ∧
    (27*M w k < 4*tau w k →
      secondDepth (F w k)*secondDepth (G w k) = 3*depth (F w k)*depth (G w k)) := by
  obtain ⟨hd,he,_⟩ := hw.blockF hk
  rw [hd,he]
  refine ⟨by omega,fun hg => ?_⟩
  obtain ⟨hx,hy,_⟩ := hw.blockG hk hg
  rw [hx,hy]; ring

theorem Admissible.ED (hw : Admissible w) (hk : 1 ≤ k) :
    secondDepth (E w k)*secondDepth (D w k) = 3*depth (E w k)*depth (D w k) := by
  obtain ⟨hd,he,_⟩ := hw.blockE hk
  obtain ⟨hx,hy,_⟩ := hw.blockD hk
  rw [hd,he,hx,hy]; ring

end WittCarryAtlas.Ratios
