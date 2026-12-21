import WittCarryAtlas.Examples.ZeroContinuations
import WittCarryAtlas.Ratios.Ending
import WittCarryAtlas.Ratios.LowRows
import WittCarryAtlas.Ternary.ZeroCrossing

/-! # Zero tails and the two integer families -/
noncomputable section
open Polynomial
namespace WittCarryAtlas.Ratios
open Witt Ternary
local notation "𝔽" => ZMod 3
local notation "𝒫" => Polynomial (ZMod 3)
variable {w : List 𝔽} {b a : 𝔽} {m n k r N : ℕ}
variable {x y z u v j h t : 𝒫}
set_option maxHeartbeats 1200000

theorem zero_law (hw : unitEnd w) (hl : depth w < secondDepth w)
    (hc : 3*secondDepth w = 5*depth w → secondSign w ≠ lowSign w) (g : ℕ) :
    depth (gap w (2+g)) = depth w ∧ lowSign (gap w (2+g)) = lowSign w ∧
    secondDepth (gap w (2+g)) = min (3*secondDepth w) (5*depth w)+2*g*depth w ∧
    secondSign (gap w (2+g)) = (-1)^g * secondSign (twoZeros w) := by
  by_cases hy : 3*depth w ≤ 2*secondDepth w
  · have he : secondDepth (twoZeros w) = min (3*secondDepth w) (5*depth w) := by
      rcases lt_trichotomy (3*secondDepth w) (5*depth w) with h|h|h
      · rw [min_eq_left h.le]; exact (hw.regular.two_below hy h).1
      · rw [h,min_self]; exact ((hw.regular.two_equal h).1 (hc h)).1
      · rw [min_eq_right h.le]; exact (hw.regular.two_above h).1
    have hp := depth_pos w
    rw [← he]
    exact hw.regular.after_two hy (by omega) g
  obtain ⟨hd,ha,he,_,ht⟩ := low_tail hw hl (by omega)
  obtain ⟨hx,hb,hy',hz,_⟩ := ht.iterate g
  rw [gap_add,show gap w 2 = twoZeros w from rfl,hx,hb,hy',hz,hd,ha,he,min_eq_left (by omega)]
  exact ⟨rfl,rfl,rfl,rfl⟩

theorem zero_law_iff (hw : unitEnd w) (hl : depth w < secondDepth w) :
    (∀ g : ℕ, secondDepth (gap w (2+g)) = min (3*secondDepth w) (5*depth w)+2*g*depth w) ↔
    (3*secondDepth w = 5*depth w → secondSign w ≠ lowSign w) := by
  refine ⟨fun h he hs => ?_,fun hc g => (zero_law hw hl hc g).2.2.1⟩
  have hh := h 0
  rw [Nat.add_zero,show gap w 2 = twoZeros w from rfl] at hh
  have := (hw.regular.two_equal he).2 hs
  omega

theorem odd_family (g : ℕ) :
    depth (gap [1] (g+1)) = 2 ∧ secondDepth (gap [1] (g+1)) = (2*(g+1)+1)*2 := by
  have hd : depth [1] = 2 := ENat.coe_inj.mp
    ((d_eq_natTrailingDegree _).symm.trans Examples.witness_1.1)
  have he : secondDepth [1] = 4 := ENat.coe_inj.mp
    ((e_eq_natTrailingDegree _).symm.trans Examples.witness_1.2.1)
  have ht : tied [1] := by unfold tied; omega
  obtain ⟨ha,hb,_⟩ := ht.zero_family (end_unit [] one_ne_zero) g
  rw [ha,hb,hd]
  exact ⟨rfl,rfl⟩

theorem even_family (g : ℕ) :
    depth (gap [1,2,0,1,1] (2+g)) = 18 ∧
    secondDepth (gap [1,2,0,1,1] (2+g)) = 2*(2+g)*18 := by
  obtain ⟨hi,hd,he,_⟩ := base12
  obtain ⟨ha,hb⟩ := finish_pair hi.1 (by omega) (by omega)
  have hw : unitEnd (S [1,2]) := end_unit _ one_ne_zero
  obtain ⟨hx,_,hy,_⟩ := zero_law hw (by omega) (by omega) g
  change depth (gap (S [1,2]) (2+g)) = _ ∧ secondDepth (gap (S [1,2]) (2+g)) = _
  rw [show depth (S [1,2]) = 18 by omega] at hy
  exact ⟨by omega,by omega⟩


/-- Ratio two alone does not imply the initial 0110 order needed in the induction. -/
theorem endpoint_obstruction : tied [1] ∧ unitEnd [1] ∧
    3*secondDepth [1] < depth (Y [1]) ∧ ¬Admissible [1] := by
  have hd : depth [1] = 2 := ENat.coe_inj.mp
    ((d_eq_natTrailingDegree _).symm.trans Examples.witness_1.1)
  have he : secondDepth [1] = 4 := ENat.coe_inj.mp
    ((e_eq_natTrailingDegree _).symm.trans Examples.witness_1.2.1)
  have hy : depth (Y [1]) = 13 := ENat.coe_inj.mp
    ((d_eq_natTrailingDegree _).symm.trans Examples.witness_10110.1)
  refine ⟨by unfold tied; omega,end_unit [] one_ne_zero,by omega,fun h => ?_⟩
  have hh : depth (Y [1]) = 3*secondDepth [1] := h.initial_Y
  omega


/-- Both long blocks detect the extra degree at the unqualified endpoint. -/
theorem endpoint_blocks :
    depth (Y (I [1])) = 29 ∧ tau [1] 1 = 28 ∧
    depth (F [1] 1) = 216 ∧ secondDepth (F [1] 1) = 348 ∧
    depth (E [1] 1) = 216 ∧ secondDepth (E [1] 1) = 414 := by
  have hd : depth [1] = 2 := ENat.coe_inj.mp
    ((d_eq_natTrailingDegree _).symm.trans Examples.witness_1.1)
  have he : secondDepth [1] = 4 := ENat.coe_inj.mp
    ((e_eq_natTrailingDegree _).symm.trans Examples.witness_1.2.1)
  have hy : depth (Y [1]) = 13 := ENat.coe_inj.mp
    ((d_eq_natTrailingDegree _).symm.trans Examples.witness_10110.1)
  have hw : Range [1] := ⟨end_unit [] one_ne_zero,by omega,by omega⟩
  have hr : rowAgree [1] 0 7 :=
    (rowAgree.initial (j := 1) (N := 7) (by decide) (by decide)).shift
      (b := 1) (by rw [initial_depth]; decide)
  have hs : rowAgree [1] 2 21 :=
    (rowAgree.initial (j := 3) (N := 21) (by decide) (by decide)).shift
      (b := 1) (by rw [initial_depth]; decide)
  have hk : Van (K (Z [1])) (4*depth [1]) := by
    have hc := hr.aux_cube (by omega) (by omega)
    have hx := (depth_first [1]).1
    have hb := (second_first [1]).1
    rw [K,zero_A,Z,B_append_zero,add_pow_char]
    apply (((hc.cut (by omega)).sub (((hx.mul hb).mul (hx.add (hb.cut (by omega)))).cut
      (by omega))).sub ((hb.pow 3).cut (by omega))).rewrite_poly
    ring
  have hh : Drift [1] (4*depth [1]+13+1) := by
    rw [hd]
    exact hw.drift (N := 21) (by omega) (fourth_cube hw hs (by omega))
  have ht := hh.transport_depth hw hy (by omega) (by omega) (fun _ => hk)
  have hm := hw.start.2.2.1
  have hz : Wing (I [1]) 29 :=
    ⟨hh.stable hw (by omega),by omega,by omega,by omega⟩
  obtain ⟨ha,hb⟩ := hz.left
  obtain ⟨hc,hg⟩ := hz.right
  have hl : unitEnd (leftArm (I [1])) := end_unit _ one_ne_zero
  have hu : unitEnd (rightArm (I [1])) := end_unit _ (by decide : (2 : 𝔽) ≠ 0)
  obtain ⟨hf,hf'⟩ := finish_pair hl (by omega) (by omega)
  obtain ⟨he₁,he₂⟩ := finish_pair hu (by omega) (by omega)
  simp only [F,E,stem,tau,M,pow_one,hd,he]
  exact ⟨by omega,by decide,by omega,by omega,by omega,by omega⟩

end WittCarryAtlas.Ratios
