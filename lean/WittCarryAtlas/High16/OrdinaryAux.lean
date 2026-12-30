import WittCarryAtlas.High16.OrdinaryParent

/-! Through 6m the auxiliary error at an ordinary prefix is a cube,
also when the prefix itself is strictly above a tie. -/
noncomputable section
namespace WittCarryAtlas.High16.Ordinary
open Polynomial Witt
open Ternary hiding Van P
open Transport (Van P win win_append window_agreement defect defect_append)
local notation "𝔽" => ZMod 3
variable {z v f : List 𝔽} {a b i q : 𝔽} {n j : ℕ}

/-- Shift through a unit while the scalar term is still invisible. -/
private theorem push (hi : i ≠ 0) (h : n < triplingLimit j * depth v) :
    AgreeThrough 3 n (defect (v++[i]) j) (defect v (j+1)) := by
  have hp : 0 < triplingLimit j := by
    by_contra! hh
    rw [Nat.eq_zero_of_le_zero hh,zero_mul] at h
    omega
  have hz : AgreeThrough 3 (triplingLimit j-1) (triplingDelta j (digitLift i)) 0 := by
    intro k hk
    rw [triplingDelta,coeff_sub,coeff_zero,sub_zero]
    exact scalar_tripling (digitLift_sign hi) (j:=j) (N:=k) (by omega) k le_rfl
  have hx := hz.comp_zeroLift (m:=depth v) (u:=A v) (depth_first v).1 (M:=n)
    (by rw [Nat.sub_add_cancel hp]; exact h)
  rw [zero_comp] at hx
  have he := (defect_append v i j n).trans ((AgreeThrough.refl 3 n _).sub hx)
  rwa [sub_zero] at he

private theorem two_shift (hi : i ≠ 0) (hq : q ≠ 0)
    (h1 : n < 21*depth v) (h0 : n < 9*depth (v++[i])) :
    AgreeThrough 3 n (defect (v++[i]++[q]) 0) (defect v 2) :=
  (push (j:=0) hq h0).trans (push (j:=1) hi h1)

private theorem third_row (hi : i ≠ 0) (h3 : n < win v 3) (hv : n < 36*depth v) :
    Through n (defect (v++[i]) 2) (A v^27) := by
  have hd := (row_two (digitLift_sign hi)).comp_zeroLift
    (u:=A v) (m:=depth v) (depth_first v).1 (M:=n) hv
  have hz : AgreeThrough 3 n (defect v 3) 0 := by
    intro k hk
    rw [defect,coeff_sub,coeff_zero,sub_zero]
    exact window_agreement v 3 n h3 k hk
  have hh := (defect_append v i 2 n).trans (hz.sub hd)
  rw [zero_sub,mul_comp,C_comp,pow_comp,X_comp,map_neg,map_one,neg_one_mul,neg_neg] at hh
  have ht := through_int ((zeroLift (A v))^27) n
  rw [map_pow,map_pow,reduce_zeroLift] at ht
  exact ht.transfer hh

theorem correction (hs : Safe v) (hi : i ≠ 0) (hq : q ≠ 0)
    (he : 2*depth (v++[i]++[q]) ≤ secondDepth (v++[i]++[q])) :
    let z := v++[i]++[q]
    ∃ r : P, derivative r = 0 ∧ Van (6*depth z) (auxC z-A z^3-r) := by
  let z := v++[i]++[q]
  let n := 6*depth z-1
  have hp := depth_pos z
  obtain ⟨hf,hg⟩ := upstream ⟨v,i,hi,rfl⟩ hq he
  change secondDepth (v++[i]) = depth z at hf
  change 2*depth z ≤ 3*depth (v++[i]) at hg
  change 2*depth z ≤ secondDepth z at he
  have hc := clear_of_safe (hs.unit hi)
  obtain ⟨p,t,mode,_⟩ := scales (clear_prefix hc)
  have hbound := (mode.unit_step hi (hc v i [] (by simp))).2
  have hm : depth z ≤ p := by omega
  have hb := mode.bounds.1
  have h1 : n < 21*depth v := by
    by_cases hu : unitEnd v
    · have hd : depth z = 3*depth v := (preceding hu hi hq he).1
      unfold n; omega
    · have hd := (depth_high (hs.high hu) hi).1
      unfold n; omega
  have hx := two_shift hi hq h1 (by unfold n; omega)
  have hy := ghost_two_C_of_van z (N:=n) (depth_first z).1 (second_first z).1
    (by unfold n; omega) (by unfold n; omega)
  have hz : ∃ r : P, derivative r = 0 ∧ Through n (defect v 2) r := by
    by_cases hw : n < win v 2
    · refine ⟨0,map_zero _,?_⟩
      have hw' : AgreeThrough 3 n (defect v 2) 0 := by
        intro k hk
        rw [defect,coeff_sub,coeff_zero,sub_zero]
        exact window_agreement v 2 n hw k hk
      exact (show Through n 0 0 from fun _ _ => ⟨0,by simp,by simp⟩).transfer hw'
    rcases v.eq_nil_or_concat with rfl|⟨y,c,hyc⟩
    · rw [initial_depth] at hb
      change ¬ n < 27 at hw
      unfold n at hw
      omega
    rw [List.concat_eq_append] at hyc
    subst v
    have hv := clear_prefix hc
    obtain ⟨p',t',prev,_,_,_,h3,_⟩ := scales (clear_prefix hv)
    rw [win_append] at hw
    by_cases hu : c = 0
    · subst c
      obtain ⟨p'',t'',next,hp'',_,hcap,_⟩ := prev.zero_step
      have ht := (next.unit_step hi (hc _ i [] (by simp))).2
      change ¬ n < min (win y 3) (27*depth y) at hw
      unfold n at hw
      omega
    · have ht := (prev.unit_step hu (hv y c [] (by simp))).1
      have hu' : unitEnd (y++[c]) := ⟨y,c,hu,rfl⟩
      have hd : depth z = 3*depth (y++[c]) := (preceding hu' hi hq he).1
      have he' := (preceding hu' hi hq he).2
      have ht' := prev.bounds.2
      refine ⟨A y^27,?_,third_row hu (by unfold n; omega) (by unfold n; omega)⟩
      rw [derivative_pow,show (↑(27:ℕ):𝔽) = 0 by decide,map_zero,zero_mul,zero_mul]
  obtain ⟨r,hr,hr'⟩ := hz
  have hv := (hy.sub (Through.expand_low (Through.start z _))).unique (hr'.transfer hx)
  rw [show n+1 = 6*depth z by unfold n; omega] at hv
  exact ⟨r,hr,hv⟩

/-- Sibling prefixes above a tie have the same correction on the required window. -/
theorem common_aux {q' : 𝔽} {m : ℕ} (hu : unitEnd f) (hq : q ≠ 0) (hq' : q' ≠ 0)
    (h1 : depth (f++[q]) = m) (h2 : depth (f++[q']) = m)
    (he : 2*m ≤ secondDepth (f++[q])) (he' : 2*m ≤ secondDepth (f++[q'])) :
    Van (5*m) ((auxC (f++[q])-A (f++[q])^3)-(auxC (f++[q'])-A (f++[q'])^3)) := by
  have := (upstream hu hq (by omega)).2
  have := depth_pos (f++[q])
  have hv (b : 𝔽) (hb : b ≠ 0) (hd : depth (f++[b]) = m) (hy : 2*m ≤ secondDepth (f++[b])) :
      Through (5*m-1) (defect f 1) (auxC (f++[b])-A (f++[b])^3) := by
    have hc := ghost_two_C_of_van (f++[b]) (N:=5*m-1) (depth_first _).1 (second_first _).1
      (by omega) (by omega)
    have hz := hc.sub (Through.expand_low (Through.start (f++[b]) _))
    exact hz.transfer (push (j:=0) hb (by change _ < 9*depth f; omega)).symm
  have h := (hv q hq h1 he).unique (hv q' hq' h2 he')
  rwa [Nat.sub_add_cancel (by omega : 1 ≤ 5*m)] at h

end WittCarryAtlas.High16.Ordinary
