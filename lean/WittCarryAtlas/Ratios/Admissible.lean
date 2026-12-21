import WittCarryAtlas.Ternary.CollisionAux
import WittCarryAtlas.Examples.SmallWords

/-! # Input states for the rational blocks
Regularity supplies all infinite row bounds. Only the closed endpoint
needs extra comparisons and a sign. -/
noncomputable section
open Polynomial
namespace WittCarryAtlas.Ratios
open Witt Ternary
local notation "𝔽" => ZMod 3
local notation "𝒫" => Polynomial (ZMod 3)
variable {w : List 𝔽} {b a : 𝔽} {m n k r N : ℕ}
variable {x y z u v j h t : 𝒫}
set_option maxHeartbeats 1200000

def Interior (w : List 𝔽) :=
  unitEnd w ∧ 4*depth w < 3*secondDepth w ∧ secondDepth w < 2*depth w

def Admissible (w : List 𝔽) :=
  unitEnd w ∧ 4*depth w < 3*secondDepth w ∧ secondDepth w ≤ 2*depth w ∧
    (secondDepth w = 2*depth w →
      rowAgree w 0 (4*depth w) ∧ rowAgree w 2 (10*depth w) ∧ secondSign w = -1)

theorem Interior.admitBlock (hw : Interior w) : Admissible w :=
  ⟨hw.1,hw.2.1,hw.2.2.le,fun h => (hw.2.2.ne h).elim⟩

theorem Admissible.rows (hw : Admissible w) :
    aligned (oddRows w) 0 (secondDepth w) ∧
    above (evenRows w) 1 (min (3*depth w) (2*secondDepth w)-1) ∧
    windows w 2 (3*min (3*depth w) (2*secondDepth w)) (12*secondDepth w) := by
  obtain ⟨he,ho,hv⟩ := hw.1.regular.invariants
  rw [if_pos hw.2.2.1] at ho
  rw [min_eq_left hw.2.2.1] at hv
  refine ⟨ho,?_,hv⟩
  have := depth_pos w
  split at he
  · exact he.tail.low (by omega)
  · exact he.tail.cut (by omega)

theorem Admissible.precision (hw : Admissible w) (hh : 5*depth w ≤ 3*secondDepth w) :
    rowAgree w 0 (3*secondDepth w - 2*depth w) ∧
    rowAgree w 2 (4*depth w + 3*secondDepth w) := by
  have := depth_pos w
  rcases hw.2.2.1.eq_or_lt with he|he
  · obtain ⟨ha,hb,_⟩ := hw.2.2.2 he
    exact ⟨ha.mono (by omega),hb.mono (by omega)⟩
  have ht : trapped w := ⟨hw.1,by unfold inBand; omega⟩
  exact ⟨ht.rows.1,ht.rows.2.2.mono (by omega)⟩

theorem end_unit (w : List 𝔽) (hb : b ≠ 0) : unitEnd (w++[b]) := ⟨_,_,hb,rfl⟩

abbrev seed : List 𝔽 := [1,2,1]

theorem base12 : Interior [1,2] ∧ depth [1,2] = 4 ∧ secondDepth [1,2] = 6 ∧
    lowSign [1,2] = -1 := by
  obtain ⟨hd,he,hc,_⟩ := Examples.witness_12
  have hm : depth [1,2] = 4 := ENat.coe_inj.mp ((d_eq_natTrailingDegree _).symm.trans hd)
  have hn : secondDepth [1,2] = 6 := ENat.coe_inj.mp ((e_eq_natTrailingDegree _).symm.trans he)
  exact ⟨⟨end_unit [1] (b := 2) (by decide),by omega,by omega⟩,hm,hn,by rw [lowSign,hm,hc]⟩

theorem seed_orders : depth seed = 6 ∧ secondDepth seed = 12 ∧ secondSign seed = -1 := by
  obtain ⟨hi,hm,hn,hs⟩ := base12
  obtain ⟨hd,he,hb⟩ := hi.1.regular.three_halves (b := 1) one_ne_zero (by omega)
  change depth seed = _ at hd
  change secondDepth seed = 2*depth seed at he
  change trigger seed = _ at hb
  exact ⟨hd.trans hn,by omega,by rw [secondSign,he]; exact hb.trans hs⟩

theorem seed_admissible : Admissible seed := by
  obtain ⟨hm,hn,hs⟩ := seed_orders
  obtain ⟨hi,hd,he,_⟩ := base12
  have h1 : depth [1] = 2 := ENat.coe_inj.mp
    ((d_eq_natTrailingDegree _).symm.trans Examples.witness_1.1)
  have ht : rowAgree [] 3 24 := rowAgree.initial (by decide) (by decide)
  have ha : rowAgree [1] 2 24 := ht.shift (b := 1) (by rw [initial_depth]; decide)
  have hb : rowAgree [1,2] 1 24 := ha.shift (b := 2) (by rw [h1]; decide)
  have hc := hi.1.regular.invariants.2.2.2 1 le_rfl
  norm_num [hd,he] at hc
  refine ⟨end_unit [1,2] one_ne_zero,by omega,by omega,fun _ => ⟨?_,?_,hs⟩⟩
  · rw [hm]; exact hb.shift (b := 1) (by rw [hd]; decide)
  · rw [hm]; exact (hc.mono (by decide : 60 ≤ 72)).shift (b := 1) (by rw [hd]; decide)

end WittCarryAtlas.Ratios
