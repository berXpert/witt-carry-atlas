import WittCarryAtlas.High16.EntryGrid

/-! A permanent obstruction along pairs of arbitrary units. -/
noncomputable section
namespace WittCarryAtlas.High16.Entry
open Polynomial Witt
open Ternary hiding P Van
open Transport (P Van exact_add)
local notation "𝔽" => ZMod 3
variable {w v : List 𝔽} {a b : 𝔽} {n m x : ℕ}

def band (w : List 𝔽) : Prop :=
  Safe w ∧ unitEnd w ∧ 14*depth w ≤ 9*secondDepth w ∧ 3*secondDepth w ≤ 5*depth w

def obstructed (w : List 𝔽) : Prop :=
  ∃ n, HasOrder (derivative (A w)) n ∧ n+secondDepth w+1 < 3*depth w ∧
    Van (depth w+n+1) (derivative (B w))

theorem band.trap (h : band w) : trapped w := by
  obtain ⟨_,hu,hh,hl⟩ := h
  have := depth_pos w
  exact ⟨hu,by constructor <;> omega⟩

theorem band.pair (h : band w) (ha : a ≠ 0) (hb : b ≠ 0) :
    band (w++[a]++[b]) ∧ depth (w++[a]++[b]) = 3*depth w ∧
    secondDepth (w++[a]++[b]) = 3*secondDepth w := by
  obtain ⟨hu,hx,hy,_⟩ := h.2.1.regular.band_step h.trap.2 ha
  obtain ⟨hv,hd,he,_⟩ := hu.1.regular.band_step hu.2 hb
  obtain ⟨hs,_,hh,hl⟩ := h
  exact ⟨⟨(hs.unit ha).unit hb,hv.1,by omega,by omega⟩,by omega,by omega⟩

private theorem square_step {t u : P} (ht : HasOrder t m) (hd : HasOrder (derivative t) n)
    (hu : Van (m+n+1) (derivative u)) (ha : a ≠ 0) :
    HasOrder (derivative (u-C a*t^2)) (m+n) := by
  have hc : HasOrder (C a : P) 0 := by rw [HasOrder,trailingDegree_C ha]; rfl
  have h := exact_add (hc.mul (ht.mul hd)) (by simpa only [zero_add] using hu)
  rw [zero_add] at h
  rw [map_sub,derivative_C_mul,derivative_pow,show (↑(2:ℕ):𝔽) = -1 by decide,
    show 2-1 = (1:ℕ) by decide,pow_one,map_neg,map_one,neg_one_mul,neg_mul,mul_neg,
    sub_neg_eq_add,add_comm]
  exact h

theorem obstructed.next (ho : obstructed w) (ha : a ≠ 0) :
    ∃ n, HasOrder (derivative (A (w++[a]))) n ∧ n+secondDepth w+1 < 4*depth w := by
  obtain ⟨n,hd,hb,hv⟩ := ho
  rw [show A (w++[a]) = _ from U_append_sign _ (sq_eq_one_iff.mp (unit_sq ha))]
  exact ⟨depth w+n,square_step (d_eq_natTrailingDegree w) hd hv ha,by omega⟩

private theorem fourth_window (hs : Safe v) (hu : unitEnd v)
    (he : secondDepth v = 3*x) (hl : 14*x ≤ 9*depth v) (hb : b ≠ 0) :
    Van (7*x) (B (v++[b])-(A v^3+C b*A v^4)) := by
  have hp := hu.scales.1
  have hc : Van (7*x) (auxC v - A v^3) := hs.aux_window hu (by omega) (by omega)
  have va : Van (depth v) (A v) := (depth_first v).1
  have vb : Van (secondDepth v) (B v) := (second_first v).1
  have h := hc.add ((va.pow 5).lower (by omega))
  have h := h.sub ((va.pow 7).lower (by omega))
  have h := h.sub (((va.pow 8).scale (C b)).lower (by omega))
  have h := h.add ((((va.pow 2).mul (vb.pow 2)).scale (C b)).lower (by omega))
  have h := h.sub (((va.pow 4).mul vb).lower (by omega))
  rw [B_append_sign v (sq_eq_one_iff.mp (unit_sq hb))]
  convert h using 1
  ring

theorem band.force (h : band w) (ha : a ≠ 0) (hb : b ≠ 0)
    (hd : HasOrder (derivative (A (w++[a]))) n)
    (hn : n+secondDepth w+1 < 4*depth w) : obstructed (w++[a]++[b]) := by
  obtain ⟨hu,hx,hy,_⟩ := h.2.1.regular.band_step h.trap.2 ha
  obtain ⟨_,h1,h2⟩ := h.pair ha hb
  obtain ⟨hs,hw,hh,hl⟩ := h
  have hp := hw.scales.1
  have hv := hs.unit_cube (n:=4*depth w) hw ha le_rfl (by omega) (by omega)
  have hd' := derivative_bound hv
  rw [map_sub,derivative_pow,show (↑(3:ℕ):𝔽) = 0 by decide,
    map_zero,zero_mul,zero_mul,sub_zero] at hd'
  refine ⟨depth (w++[a])+n,?_,by omega,?_⟩
  · rw [show A (w++[a]++[b]) = _ from U_append_sign _ (sq_eq_one_iff.mp (unit_sq hb))]
    exact square_step (d_eq_natTrailingDegree _) hd (hd'.lower (by omega)) hb
  · have hi := derivative_bound (fourth_window (hs.unit ha) hu.1 hy (by omega) hb)
    rw [map_sub,map_add,derivative_pow,show (↑(3:ℕ):𝔽) = 0 by decide,
      map_zero,zero_mul,zero_mul,zero_add,derivative_C_mul,derivative_pow,
      show (↑(4:ℕ):𝔽) = 1 by decide,map_one,one_mul,show 4-1 = (3:ℕ) by decide] at hi
    have va : Van (depth (w++[a])) (A (w++[a])) := (depth_first _).1
    have vd : Van n (derivative (A (w++[a]))) := hd.ge
    have ht := (hi.lower (by omega : depth (w++[a]++[b])+(depth (w++[a])+n)+1 ≤ _)).add
      ((((va.pow 3).mul vd).scale (C b)).lower (by omega))
    rwa [sub_add_cancel] at ht

end WittCarryAtlas.High16.Entry
