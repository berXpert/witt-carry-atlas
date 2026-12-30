import WittCarryAtlas.High16.EntryPrefix

/-! Both signs involved in cancellation are forced by the prefix. -/
noncomputable section
namespace WittCarryAtlas.High16.Entry
open Polynomial Witt
open Ternary hiding P Van
open Transport (P Van)
local notation "𝔽" => ZMod 3
variable {v : List 𝔽} {p a b : 𝔽}

theorem residual_low (e : Entry v p) :
    Van (min (3*secondDepth v) (6*depth v)) (residual v p) := by
  have va : Van (depth v) (A v) := (depth_first v).1
  have vb : Van (secondDepth v) (B v) := (second_first v).1
  have h := (e.residual_bound.lower (by omega :
    min (3*secondDepth v) (6*depth v) ≤ _)).add
    (((vb.pow 3).lower (by omega)).add (((va.pow 4).mul vb).lower (by omega)))
  rwa [sub_add_cancel] at h

theorem residual_order (e : Entry v p) (hh : secondDepth v < 2*depth v) :
    HasOrder (residual v p) (3*secondDepth v) := by
  have va : Van (depth v) (A v) := (depth_first v).1
  have vb : Van (secondDepth v) (B v) := (second_first v).1
  have h := (e.residual_bound.lower (by omega : 3*secondDepth v+1 ≤ _)).add
    (((va.pow 4).mul vb).lower (by omega))
  rw [← sub_sub,sub_add_cancel] at h
  exact (((second_first v).pow 3).congr h (by omega)).order

theorem open_sign (e : Entry v p) : tied (opened v p) ∧ trigger (opened v p) = p := by
  have h := ((depth_first (opened v p)).pow 2).scale e.ne
  rw [unit_sq (depth_first _).2.2,mul_one] at h
  have hp := depth_pos v
  have hh := e.above
  have hd := e.depth_open
  have hv := h.congr (y:=B (opened v p)) e.residual_low (by omega)
  exact ⟨hv.second_sign.1,hv.2.1⟩

theorem stem_depths (e : Entry v p) (ha : a ≠ 0) (hb : b ≠ 0) (ht : tied (stem v p a b)) :
    depth (stem v p a b) = 6*depth v ∧ depth (opened v p++[a]) = 4*depth v ∧
    secondDepth (opened v p++[a]) = 6*depth v := by
  have h := (two_before ⟨_,p,e.ne,rfl⟩ ha hb (z:=opened v p) ht).1
  obtain ⟨h1,h2⟩ := before_tie ⟨opened v p,a,ha,rfl⟩ hb ht
  have := e.depth_open
  unfold stem
  omega

theorem forced_signs (e : Entry v p) (ha : a ≠ 0) (hb : b ≠ 0) (ht : tied (stem v p a b)) :
    a = -p ∧ trigger (stem v p a b) = -p := by
  obtain ⟨hm,hn,hq⟩ := e.stem_depths ha hb ht
  obtain ⟨hz,hs⟩ := e.open_sign
  have hne : a ≠ trigger (opened v p) := by
    intro h
    have := (cancelsAt_iff.mpr ⟨hz,h⟩).2
    have := e.depth_open
    omega
  have hc := (depth_decline hz ha hne).2
  rw [hs] at hc hne
  have hu : unitEnd (opened v p++[a]) := ⟨_,a,ha,rfl⟩
  have h := (hu.regular.reset hb (by omega)).2
  rw [show 3*depth (opened v p++[a]) = 2*depth (stem v p a b) by omega,hc] at h
  exact ⟨(show ∀ a b : 𝔽, a ≠ 0 → b ≠ 0 → a ≠ b → a = -b by decide) a p ha e.ne hne,h⟩

end WittCarryAtlas.High16.Entry
