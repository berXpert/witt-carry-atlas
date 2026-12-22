import WittCarryAtlas.Binomial.Block
import WittCarryAtlas.Binomial.Examples

/-! # Two blocks and their independent relative windows -/
noncomputable section
open Polynomial

namespace WittCarryAtlas.Binomial
open Witt Ternary
local notation "𝔽" => ZMod 3
local notation "𝒫" => Polynomial (ZMod 3)
variable {w : List 𝔽} {i c : 𝔽} {a b n h : ℕ}

def turn (w : List 𝔽) (i c : 𝔽) := block (block w i) c

def margin (w : List 𝔽) : ℕ :=
  min (9*(secondDepth w-depth w)) (6*(2*depth w-secondDepth w))

def unitA (w : List 𝔽) := unitPart (A w) (depth w) (lowSign w)
def unitB (w : List 𝔽) := unitPart (B w) (secondDepth w) (secondSign w)

theorem Band.margin_pos (hw : Band w) : 0 < margin w := by
  obtain ⟨_,_,hl,he⟩ := hw
  unfold margin
  omega

theorem Band.turn_data (hw : Band w) (hi : i ≠ 0) (hc : c ≠ 0) :
    Band (turn w i c) ∧ depth (turn w i c) = 18*depth w ∧
    secondDepth (turn w i c) = 18*secondDepth w ∧
    lowSign (turn w i c) = -i ∧ secondSign (turn w i c) = -c ∧
    margin (turn w i c) = 18*margin w := by
  obtain ⟨hu,hd,he,_,hy⟩ := hw.block_data hi
  obtain ⟨hv,hd',he',hx',hy'⟩ := hu.block_data hc
  unfold turn margin
  rw [hd] at he'
  rw [he] at hd'
  exact ⟨hv,by omega,by omega,hx'.trans hy,hy',by omega⟩

theorem Band.turn_windows (hw : Band w) (hi : i ≠ 0) (hc : c ≠ 0) :
    Van (A (turn w i c) - C (-i)*A w^18) (18*depth w+margin w) ∧
    Van (B (turn w i c) - C (-c)*B w^18) (18*secondDepth w+margin w) := by
  obtain ⟨hu,hd,he,_⟩ := hw.block_data hi
  obtain ⟨ha,hb⟩ := hw.block_windows hi
  obtain ⟨hx,hy⟩ := hu.block_windows hc
  rw [hd,he] at hx hy
  obtain ⟨_,_,hl,hh⟩ := hw
  unfold margin turn
  constructor
  · have hv := hb.cube
    rw [mul_pow,cube_const,← pow_mul] at hv
    exact (hx.cut (by omega)).trans (hv.cut (by omega))
  · have hm := (depth_first (block w i)).1
    rw [hd] at hm
    have hv := sixth_window hm ((second_first w).1.pow 3) ha
    rw [← pow_mul] at hv
    refine (hy.cut (by omega)).trans ?_
    rw [← mul_sub]
    exact (hv.left _).cut (by omega)

private theorem strip_turn {x y : 𝒫} {α β : 𝔽}
    (hx : First x n α) (hy : First y (18*n) β)
    (hxy : Van (y-C β*x^18) (18*n+h)) :
    Van (unitPart y (18*n) β - unitPart x n α ^ 18) h := by
  apply (strip_iff (d := 18*n) hy.2.2).mp
  have he : x^18 = X^(18*n)*unitPart x n α^18 := by
    conv_lhs =>
      rw [(normalize hx).1,mul_pow,mul_pow,← map_pow,← pow_mul,Nat.mul_comm n]
    rw [show α^18 = 1 by rw [show 18 = 2*9 by rfl,pow_mul,unit_sq hx.2.2,one_pow],
      map_one,one_mul]
  rw [← (normalize hy).1,mul_assoc,← he]
  exact hxy

theorem Band.turn_units (hw : Band w) (hi : i ≠ 0) (hc : c ≠ 0) :
    Van (unitA (turn w i c) - unitA w^18) (margin w) ∧
    Van (unitB (turn w i c) - unitB w^18) (margin w) := by
  obtain ⟨_,hd,he,hx,hy,_⟩ := hw.turn_data hi hc
  obtain ⟨ha,hb⟩ := hw.turn_windows hi hc
  have hx' : First (A (turn w i c)) (depth (turn w i c)) (lowSign (turn w i c)) :=
    depth_first _
  have hy' : First (B (turn w i c)) (secondDepth (turn w i c)) (secondSign (turn w i c)) :=
    second_first _
  unfold unitA unitB
  rw [hd,hx] at hx' ⊢
  rw [he,hy] at hy' ⊢
  exact ⟨strip_turn (depth_first w) hx' ha,strip_turn (second_first w) hy' hb⟩

end WittCarryAtlas.Binomial
