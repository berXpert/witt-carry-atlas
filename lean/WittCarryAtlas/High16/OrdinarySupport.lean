import WittCarryAtlas.High16.OrdinaryDerivative
import WittCarryAtlas.High16.OrdinaryAux

/-! Support tests at the ordinary prefix and at a two-unit predecessor. -/
noncomputable section
namespace WittCarryAtlas.High16.Ordinary
open Polynomial Witt
open Ternary hiding Van P
open Transport (Van P)
local notation "𝔽" => ZMod 3
variable {z v : List 𝔽} {a b i q : 𝔽}

def cutoff (z : List 𝔽) (a b : 𝔽) :=
  if b = a then 4*depth z-secondDepth z else 2*depth z

theorem derivative_prefix (h : Ordinary z a b) (hh : highStem (z++[a]++[b]))
    (he : 2*depth z < secondDepth z) (hl : secondDepth z < 3*depth z) :
    Van (cutoff z a b-1) (derivative (A z)) := by
  have hlow : 9*depth z ≤ 4*secondDepth z := by
    have ht := h.split hh
    rw [excessDepth,if_pos he] at ht
    omega
  obtain ⟨v,i,q,rfl,hi,hq⟩ := h.peel
  have hs : Safe v := h.safe.prefix.prefix
  have hu : unitEnd (v++[i]) := ⟨_,i,hi,rfl⟩
  have hd := derivative_cube (cube_before (hs.unit hi) hu hq hlow hl)
  obtain ⟨r,hr,hv⟩ := correction hs hi hq he.le
  have hx := derivative_bound hv
  rw [map_sub,hr,sub_zero,map_sub,derivative_pow,show (↑(3:ℕ):𝔽) = 0 by decide,
    map_zero,zero_mul,zero_mul,sub_zero] at hx
  have ht := h.product hh (hx.lower (by omega)) hd
  apply cancel_order (h.factor_order he)
  apply ht.lower
  unfold cutoff
  split <;> omega

theorem support (h : Ordinary z a b) (hh : highStem (z++[a]++[b]))
    (he : 2*depth z < secondDepth z) (hl : secondDepth z < 3*depth z) :
    Entry.supported (A z) 3 (cutoff z a b) :=
  fun _ hi => cube_support (h.derivative_prefix hh he hl) hi

theorem descent (h : Ordinary (v++[i]++[q]) a b)
    (hh : highStem (v++[i]++[q]++[a]++[b])) (hu : unitEnd v) (hi : i ≠ 0) (hq : q ≠ 0)
    (he : 2*depth (v++[i]++[q]) < secondDepth (v++[i]++[q]))
    (hle : 2*secondDepth (v++[i]++[q]) ≤ 5*depth (v++[i]++[q])) :
    tied v ∧ i = trigger v ∧ depth (v++[i]++[q]) = 3*depth v ∧
    secondDepth (v++[i]++[q]) = 3*delay v ∧ Entry.supported (A v) 3 ((3*depth v+1)/2) := by
  have hl : secondDepth (v++[i]++[q]) < 3*depth (v++[i]++[q]) := by omega
  have hs : Safe v := h.safe.prefix.prefix
  obtain ⟨ht,ht',hm,hj⟩ := precursor hs hu hi hq he hl
  refine ⟨ht,ht',hm,hj,?_⟩
  have hn := h.split hh
  rw [excessDepth,if_pos he] at hn
  have hv := h.derivative_prefix hh he hl
  have ho := (before_three (hs.unit hi) ⟨v,i,hi,rfl⟩ hq he.le hl).1
  let n := (9*depth v+1)/2
  have h0 := depth_pos v
  have hd : Van (n-1) (derivative (A (v++[i]++[q]))) := by
    apply hv.lower
    unfold cutoff n
    split <;> omega
  have hf := fourth_cube hs hu hi ht.ge (n:=n) (by unfold n; omega)
  have va : Van (depth (v++[i])) (A (v++[i])) := (depth_first _).1
  have hstep : Van n (A (v++[i]++[q])-(A v^3+C i*A v^4)) := by
    rw [show A (v++[i]++[q]) = _ from U_append_sign _ (sq_eq_one_iff.mp (unit_sq hq)),sub_right_comm]
    exact hf.sub (((va.pow 2).scale _).lower (by unfold n; omega))
  have hk := derivative_bound hstep
  rw [map_sub,map_add,derivative_pow,show (↑(3:ℕ):𝔽) = 0 by decide,map_zero,
    zero_mul,zero_mul,zero_add,derivative_C_mul,derivative_pow,
    show (↑(4:ℕ):𝔽) = 1 by decide,map_one,one_mul,show 4-1 = (3:ℕ) by decide,
    ← mul_assoc] at hk
  have hm' := hd.sub hk
  rw [sub_sub_cancel] at hm'
  have hd' := cancel_order (n:=(3*depth v+1)/2-1) (((depth_first v).pow 3).scale hi).order
    (hm'.lower (by unfold n; omega))
  exact fun _ hlt => cube_support hd' hlt

end WittCarryAtlas.High16.Ordinary
